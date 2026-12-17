import json, os, statistics, time, urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/"data/inteligencia-local-config.json").read_text(encoding="utf-8"))
NOW=datetime.now(timezone.utc).isoformat()
TOKEN=os.environ.get("MELI_ACCESS_TOKEN","").strip()
UA="OcarinaLocalIntelligence/1.0"
def fetch(url,headers=None):
 h={"User-Agent":UA,"Accept":"application/json"}
 if headers:h.update(headers)
 req=urllib.request.Request(url,headers=h)
 with urllib.request.urlopen(req,timeout=25) as r:return json.loads(r.read().decode("utf-8"))
def num(v):
 try:
  n=float(v);return n if n>0 else None
 except (ValueError,TypeError):return None
def mercado():
 c=CFG["mercadolibre"];out={"source":"Mercado Libre API","observed_at":NOW,"status":"ok","queries":[],"limitations":["Precio publicado, no transacción.","Búsqueda textual no prueba ubicación local.","Comparar solo productos equivalentes y misma condición."]}
 headers={"Authorization":"Bearer "+TOKEN} if TOKEN else {}
 for q in c["queries"]:
  url="https://api.mercadolibre.com/sites/"+c["site_id"]+"/search?"+urllib.parse.urlencode({"q":q["query"],"limit":c["limit"],"sort":"relevance"})
  row={"id":q["id"],"query":q["query"],"purpose":q["purpose"],"count":0,"prices":{},"items":[],"status":"pending"}
  try:
   data=fetch(url,headers);items=data.get("results",[]);prices=[x for x in (num(i.get("price")) for i in items) if x]
   row["count"]=len(items)
   if prices:row["prices"]={"currency":"ARS","min":min(prices),"median":statistics.median(prices),"max":max(prices),"sample_size":len(prices)}
   for i in items[:c["max_items_per_query"]]:
    a=i.get("seller_address") or {};city=a.get("city") or {};state=a.get("state") or {}
    row["items"].append({"id":i.get("id"),"title":i.get("title"),"price":num(i.get("price")),"currency":i.get("currency_id"),"condition":i.get("condition"),"city":city.get("name") if isinstance(city,dict) else None,"state":state.get("name") if isinstance(state,dict) else None,"url":i.get("permalink")})
   row["status"]="ok"
  except urllib.error.HTTPError as e:row.update({"status":"http_error","http_status":e.code,"message":"Revisar autorización, cuota o disponibilidad"})
  except Exception as e:row.update({"status":"error","message":type(e).__name__})
  out["queries"].append(row);time.sleep(.5)
 if not any(x["status"]=="ok" for x in out["queries"]):out["status"]="sin_datos"
 return out
def noticias():
 cutoff=datetime.now(timezone.utc)-timedelta(days=120)
 excluded=("candidato","candidata","elecciones","elección","partido político","campaña electoral","concejal","bloque político","policía","policial","robo","delito","crimen","accidente","asesinato","homicidio","fiscalía","denuncia penal")
 out={"source":"Google News RSS","observed_at":NOW,"status":"ok","lookback_days":120,"excluded_by_editorial_policy":0,"items":[],"limitations":["Solo páginas y noticias indexadas; no es acceso exhaustivo a redes sociales.","Verificar cada resultado antes de tratarlo como hecho."]}
 for q in CFG["public_web"]["queries"]:
  url="https://news.google.com/rss/search?"+urllib.parse.urlencode({"q":q+" after:"+cutoff.strftime("%Y-%m-%d"),"hl":"es-419","gl":"AR","ceid":"AR:es-419"})
  try:
   req=urllib.request.Request(url,headers={"User-Agent":UA})
   with urllib.request.urlopen(req,timeout=25) as r:root=ET.fromstring(r.read())
   for n in root.findall("./channel/item")[:15]:
    title=n.findtext("title") or ""
    if any(term in title.casefold() for term in excluded):
     out["excluded_by_editorial_policy"]+=1
     continue
    published=n.findtext("pubDate") or ""
    try:
     dt=parsedate_to_datetime(published)
     if dt.tzinfo is None:dt=dt.replace(tzinfo=timezone.utc)
     if dt<cutoff:continue
    except Exception:pass
    s=n.find("source")
    out["items"].append({"query":q,"title":title,"url":n.findtext("link"),"published":published,"publisher":s.text if s is not None else None,"status":"indicio_no_verificado"})
  except Exception as e:out.setdefault("errors",[]).append({"query":q,"error":type(e).__name__})
  time.sleep(.4)
 seen=set();unique=[]
 for i in out["items"]:
  if i.get("url") and i["url"] not in seen:seen.add(i["url"]);unique.append(i)
 out["items"]=unique
 if not unique:out["status"]="sin_datos"
 return out
def main():
 report={"schema_version":"1.0.0","generated_at":NOW,"territory":CFG["base_territory"],"expansion_territories":CFG["expansion_territories"],"marketplace":mercado(),"public_web":noticias(),"social_networks":{"status":"requiere_captura_de_URLs_publicas","message":"No se automatiza el acceso a Facebook/Instagram; registrar enlaces públicos para revisión."},"interpretation":"Señales exploratorias; no equivalen a ventas, demanda confirmada, clientes ni presupuestos."}
 (ROOT/"data/mercado-observado.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 lines=[]
 lines.append("# Inteligencia local Ocarina\n")
 lines.append("- Consultas ML con datos: "+str(sum(x["status"]=="ok" for x in report["marketplace"]["queries"]))+"/"+str(len(report["marketplace"]["queries"])))
 lines.append("- Señales web indexadas: "+str(len(report["public_web"]["items"])))
 lines.append("- Redes sociales: requieren enlaces públicos y revisión.\n")
 lines.append("| Búsqueda | Avisos | Mediana publicada | Estado |")
 lines.append("|---|---:|---:|---|")
 for q in report["marketplace"]["queries"]:lines.append("| "+q["query"]+" | "+str(q["count"])+" | "+str(q.get("prices",{}).get("median","—"))+" | "+q["status"]+" |")
 summary_text="\n".join(lines)+"\n"
 (ROOT/"market-summary.md").write_text(summary_text,encoding="utf-8")
 step_summary=os.environ.get("GITHUB_STEP_SUMMARY")
 if step_summary:
  with Path(step_summary).open("a",encoding="utf-8") as f:f.write(summary_text)
 print("Informe local generado")
if __name__=="__main__":main()
