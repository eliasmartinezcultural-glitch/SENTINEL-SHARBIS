import json, os, statistics, time, urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/"data/inteligencia-local-config.json").read_text(encoding="utf-8"))
NOW=datetime.now(timezone.utc)
TOKEN=os.environ.get("MELI_ACCESS_TOKEN","").strip()
UA="OcarinaLocalIntelligence/2.0"

def fetch_json(url,headers=None):
    h={"User-Agent":UA,"Accept":"application/json"}
    if headers: h.update(headers)
    req=urllib.request.Request(url,headers=h)
    with urllib.request.urlopen(req,timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

def num(v):
    try:
        n=float(v)
        return n if n>0 else None
    except (ValueError,TypeError):
        return None


def territory_reference(title):
    points=CFG.get("territory",{}).get("locality_reference_points",[])
    low=(title or "").casefold()
    for point in points:
        name=point.get("name","")
        if name and name.casefold() in low:
            distance=point.get("approx_distance_from_center_km")
            inside=isinstance(distance,(int,float)) and distance <= CFG.get("territory",{}).get("radius_km",30)
            return {
                "territory_hint":name,
                "territory_distance_km":distance,
                "territory_status":"localidad_referencial_dentro_radio_ubicacion_puntual_pendiente" if inside else "fuera_o_sin_distancia_verificada"
            }
    return {
        "territory_hint":"territorio pendiente de verificación",
        "territory_distance_km":None,
        "territory_status":"ubicacion_no_verificada"
    }

def mercado():
    c=CFG["mercadolibre"]
    out={"source":"Mercado Libre API","observed_at":NOW.isoformat(),"status":"ok","queries":[],"limitations":["Precio publicado, no transacción.","Búsqueda textual no prueba ubicación local.","Comparar solo productos equivalentes y misma condición."]}
    headers={"Authorization":"Bearer "+TOKEN} if TOKEN else {}
    for q in c["queries"]:
        url="https://api.mercadolibre.com/sites/"+c["site_id"]+"/search?"+urllib.parse.urlencode({"q":q["query"],"limit":c["limit"],"sort":"relevance"})
        row={"id":q["id"],"query":q["query"],"purpose":q["purpose"],"count":0,"prices":{},"items":[],"status":"pending"}
        try:
            data=fetch_json(url,headers)
            items=data.get("results",[])
            prices=[x for x in (num(i.get("price")) for i in items) if x]
            row["count"]=len(items)
            if prices:
                row["prices"]={"currency":"ARS","min":min(prices),"median":statistics.median(prices),"max":max(prices),"sample_size":len(prices)}
            for i in items[:c["max_items_per_query"]]:
                a=i.get("seller_address") or {}
                city=a.get("city") or {}
                state=a.get("state") or {}
                row["items"].append({"id":i.get("id"),"title":i.get("title"),"price":num(i.get("price")),"currency":i.get("currency_id"),"condition":i.get("condition"),"city":city.get("name") if isinstance(city,dict) else None,"state":state.get("name") if isinstance(state,dict) else None,"url":i.get("permalink")})
            row["status"]="ok"
        except urllib.error.HTTPError as e:
            row.update({"status":"http_error","http_status":e.code,"message":"Revisar autorización, cuota o disponibilidad"})
        except Exception as e:
            row.update({"status":"error","message":type(e).__name__})
        out["queries"].append(row)
        time.sleep(.5)
    if not any(x["status"]=="ok" for x in out["queries"]):
        out["status"]="sin_datos"
    return out

def noticias():
    days=int(CFG.get("public_web",{}).get("lookback_days",120))
    cutoff=NOW-timedelta(days=days)
    excluded=("candidato","candidata","elecciones","elección","partido político","campaña electoral","concejal","bloque político","policía","policial","robo","delito","crimen","accidente","asesinato","homicidio","fiscalía","denuncia penal")
    event_terms=("evento","festival","feria","aniversario","encuentro","muestra","concierto","cine","audiovisual","exposición","jornada","fiesta")
    story_terms=("historia","memoria","productor","productora","emprendimiento","bodega","viñedo","chacra","oficio","artesano","artesana","turismo","patrimonio","comunidad","rural","innovación")
    buyer_terms=("servicio audiovisual","servicio de fotografía","servicio de filmación","servicio de video","contratar fotógrafo","contratar videógrafo","productora audiovisual","realizador audiovisual","contenido audiovisual","producción de video","producción audiovisual","comunicación institucional","marketing de contenidos")
    out={"source":"Google News RSS","observed_at":NOW.isoformat(),"status":"ok","lookback_days":days,"excluded_by_editorial_policy":0,"items":[],"limitations":["Solo páginas y noticias indexadas; no es acceso exhaustivo a redes sociales.","Verificar cada resultado antes de tratarlo como hecho.","Un evento publicado no confirma que Ocarina pueda venderle un servicio."]}
    for q in CFG["public_web"]["queries"]:
        url="https://news.google.com/rss/search?"+urllib.parse.urlencode({"q":q+" after:"+cutoff.strftime("%Y-%m-%d"),"hl":"es-419","gl":"AR","ceid":"AR:es-419"})
        try:
            req=urllib.request.Request(url,headers={"User-Agent":UA})
            with urllib.request.urlopen(req,timeout=25) as r:
                root=ET.fromstring(r.read())
            for n in root.findall("./channel/item")[:20]:
                title=n.findtext("title") or ""
                low=title.casefold()
                if any(term in low for term in excluded):
                    out["excluded_by_editorial_policy"]+=1
                    continue
                published=n.findtext("pubDate") or ""
                parsed=None
                try:
                    parsed=parsedate_to_datetime(published)
                    if parsed.tzinfo is None: parsed=parsed.replace(tzinfo=timezone.utc)
                    if parsed<cutoff: continue
                except Exception:
                    pass
                categories=[]
                if any(t in low for t in event_terms): categories.append("evento")
                if any(t in low for t in story_terms): categories.append("historia")
                if any(t in low for t in buyer_terms): categories.append("comercial")
                s=n.find("source")
                territory=territory_reference(title)
                out["items"].append({"query":q,"title":title,"url":n.findtext("link"),"published":published,"publisher":s.text if s is not None else None,"categories":categories or ["revisar"],"status":"indicio_no_verificado",**territory})
        except Exception as e:
            out.setdefault("errors",[]).append({"query":q,"error":type(e).__name__})
        time.sleep(.35)
    seen=set()
    unique=[]
    for item in out["items"]:
        if item.get("url") and item["url"] not in seen:
            seen.add(item["url"])
            unique.append(item)
    out["items"]=unique
    if not unique: out["status"]="sin_datos"
    return out

def is_recent(item,days):
    try:
        published=parsedate_to_datetime(item.get("published",""))
        if published.tzinfo is None: published=published.replace(tzinfo=timezone.utc)
        return published >= NOW-timedelta(days=days)
    except Exception:
        return False

def decision_engine(market,web):
    queries=market.get("queries",[])
    usable=[q for q in queries if q.get("status")=="ok" and str(q.get("purpose","")).startswith("benchmark") and q.get("prices",{}).get("sample_size",0)>=5]
    prices_available=bool(usable)
    commercial_signals=[x for x in web.get("items",[]) if "comercial" in x.get("categories",[]) and x.get("territory_status")=="ubicacion_verificada" and is_recent(x,45)]
    event_mentions=[x for x in web.get("items",[]) if "evento" in x.get("categories",[]) and is_recent(x,21)]
    event_signals=[]
    story_signals=[x for x in web.get("items",[]) if "historia" in x.get("categories",[]) and x.get("territory_status")=="ubicacion_verificada" and is_recent(x,60)]
    if not prices_available:
        investment={"verdict":"NO INVERTIR TODAVÍA","confidence":"baja","reason":"No hay una muestra de precios suficientemente sólida y verificable. Además, el radar todavía no acredita demanda pagadora ni recuperación de la inversión.","next_step":"No comprar equipo por impulso. Conseguir 2-3 pedidos o compromisos comerciales concretos, cotizar el alquiler/tercerización y calcular cuántos trabajos pagan el equipo."}
    else:
        investment={"verdict":"EVALUAR, NO AUTORIZAR COMPRA","confidence":"media-baja","reason":"Hay referencias de precios publicados, pero no prueban ventas, demanda local ni retorno. Se necesita validar equivalencia técnica y comprador.","next_step":"Comparar tres alternativas equivalentes, pedir cotización local y estimar recuperación con trabajos confirmados antes de comprar."}
    return {
        "investment":investment,
        "events":{"count":len(event_signals),"signals":event_signals,"mentions_requiring_review":len(event_mentions),"rule":"Los resultados RSS son indicios. Solo publicar como evento futuro si una fuente organizadora confirma fecha posterior a la fecha de ejecución, localidad, horario y canal de contacto. Las convocatorias requieren fuente oficial, bases y fecha límite futura; si falta un dato, estado pendiente_de_verificacion."},
        "commercial_needs":{"count":len(commercial_signals),"signals":commercial_signals[:10],"rule":"No inferir presupuesto ni intención de compra a partir de una noticia. Solo calificar como local si la ubicación se verifica dentro del radio de 30 km; los demás resultados quedan pendientes o se excluyen."},
        "stories":{"count":len(story_signals),"signals":story_signals[:10],"rule":"Priorizar historias con valor territorial, protagonista accesible, permiso y posibilidad de producir una pieza reutilizable."},
        "operating_rule":"Máximo cinco prioridades activas. La recomendación debe incluir evidencia, fecha, costo/tiempo, ingreso potencial verificable y siguiente paso. No incluir convocatorias vencidas ni oportunidades fuera del radio local sin etiqueta explícita de contexto externo."
    }

def main():
    market=mercado()
    web=noticias()
    report={"schema_version":"1.3.0","generated_at":NOW.isoformat(),"reference_date":NOW.date().isoformat(),"territory":CFG["base_territory"],"territory_rings":CFG.get("curation",{}).get("filters",{}).get("territory",{}).get("rings",[]),"territory_definition":CFG.get("territory",{}),"expansion_territories":CFG["expansion_territories"],"marketplace":market,"public_web":web,"social_networks":{"status":"descubrimiento_publico_indexado_parcial","platforms":["Facebook","Instagram","TikTok","YouTube","LinkedIn"],"message":"Las consultas site: permiten descubrir solo contenido público indexado. No se scrapean perfiles, historias, grupos privados ni contenido tras login. Para publicaciones no indexadas se necesita URL aportada y revisión humana."}, "curation_policy":CFG.get("curation",{}), "source_registry":"data/fuentes.json","decisions":decision_engine(market,web),"interpretation":"Señales exploratorias; no equivalen a ventas, demanda confirmada, clientes ni presupuestos."}
    (ROOT/"data/mercado-observado.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Inteligencia local Ocarina","", "- Consultas Mercado Libre con datos: "+str(sum(x["status"]=="ok" for x in market["queries"]))+"/"+str(len(market["queries"])),"- Señales web indexadas: "+str(len(web["items"])),"- Eventos/ferias detectados como indicios: "+str(report["decisions"]["events"]["count"]),"- Necesidades comerciales detectadas como indicios: "+str(report["decisions"]["commercial_needs"]["count"]),"- Historias posibles detectadas: "+str(report["decisions"]["stories"]["count"]),"","## Decisión de inversión","", "**"+report["decisions"]["investment"]["verdict"]+"** — "+report["decisions"]["investment"]["reason"],"",report["decisions"]["investment"]["next_step"],"","| Búsqueda | Avisos | Mediana publicada | Estado |","|---|---:|---:|---|"]
    for q in market["queries"]:
        lines.append("| "+q["query"]+" | "+str(q["count"])+" | "+str(q.get("prices",{}).get("median","—"))+" | "+q["status"]+" |")
    summary="\n".join(lines)+"\n"
    (ROOT/"market-summary.md").write_text(summary,encoding="utf-8")
    step_summary=os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        with Path(step_summary).open("a",encoding="utf-8") as f: f.write(summary)
    print("Informe local y evaluación de inversión generados")

if __name__=="__main__":
    main()
