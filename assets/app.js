const ROOT="data/";
const today=()=>{const d=new Date();return new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,10)};
const esc=v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const read=async name=>{const r=await fetch(ROOT+name+".json",{cache:"no-store"});if(!r.ok)throw Error("No se pudo leer "+name);return r.json()};
const card=(tag,title,body,meta,link,label="Consultar fuente")=>'<article class="op-card"><span class="op-tag">'+esc(tag)+'</span><h3>'+esc(title)+'</h3><p>'+esc(body)+'</p><div class="op-meta">'+esc(meta)+'</div>'+(link?'<a href="'+esc(link)+'" target="_blank" rel="noopener noreferrer">'+esc(label)+' ↗</a>':"")+'</article>';
const show=(id,html,empty)=>{const el=document.getElementById(id);if(el)el.innerHTML=html||'<p class="empty">'+empty+'</p>'};
async function main(){
 const [agenda,prospects,opps,market]=await Promise.all(["agenda","prospectos","oportunidades","mercado-observado"].map(read));
 const date=today();document.getElementById("updated-at").textContent="Consulta del "+new Date(date+"T12:00:00").toLocaleDateString("es-AR",{day:"numeric",month:"long",year:"numeric"});
 const localWords=["san patricio del chañar","campo grande","barda del medio","contralmirante cordero","zona rural","chacra"];
 const local=x=>{const s=(x.location||x.territory||x.territory_hint||"").toLowerCase();return localWords.some(w=>s.includes(w));};
 const events=(agenda.items||[]).filter(x=>x.due_date&&x.due_date>date&&local(x)).sort((a,b)=>a.due_date.localeCompare(b.due_date));
 show("events-list",events.map(x=>card("Evento confirmado",x.title,(x.type||"Actividad local")+". "+(x.decision_required||"Consultar condiciones de cobertura."),[x.due_date,x.event_time,x.location].filter(Boolean).join(" · "),x.source_url)).join(""),"No hay eventos futuros confirmados dentro del radio en los registros actuales.");
 const leads=(prospects.prospects||[]).filter(x=>local({territory:x.territory}));
 show("commercial-list",leads.map(x=>card("Prospecto · sin contratación",x.organization,x.potential_need,[x.territory,x.relationship_stage].filter(Boolean).join(" · "),x.official_website||x.public_contact_source,"Ver información pública")).join(""),"No hay prospectos locales calificados en este momento. El radar no inventa necesidades ni compradores.");
 const inv=market.decisions?.investment||{};
 const queries=market.marketplace?.queries||[];
 const priceCount=queries.filter(x=>x.status==="ok"&&Number(x.count)>0).length;
 const investmentBody=inv.reason||"No hay precios comparables ni demanda pagadora confirmada.";
 const investmentMeta=priceCount?priceCount+" búsquedas con resultados válidos":"Sin referencias de precios verificables";
 show("investment-card",card(inv.verdict||"Pendiente de evaluación","Recomendación actual",investmentBody,investmentMeta,null)+card("Próximo paso","Proteger el capital",inv.next_step||"Conseguir pedidos concretos, cotizar alquiler y comparar tres presupuestos antes de comprar.","No comprometer dinero sin demanda confirmada.",null),"No hay evaluación de inversión disponible.");
 const calls=(opps.opportunities||[]).filter(x=>x.deadline&&x.deadline>=date&&x.type!=="desarrollo comercial audiovisual").filter(x=>/convocatoria|financiamiento|fomento|subsidio|apoyo/i.test(x.type+" "+x.title));
 show("calls-list",calls.map(x=>card("Fecha límite "+x.deadline,x.title,x.risk||x.next_action,[x.territory,x.status].filter(Boolean).join(" · "),x.source_url)).join(""),"No hay convocatorias con fecha futura y vigencia verificable cargadas. Las que no tienen bases o elegibilidad confirmadas quedan fuera.");
}
document.addEventListener("DOMContentLoaded",()=>main().catch(err=>{console.error(err);["events-list","commercial-list","investment-card","calls-list"].forEach(id=>show(id,"","No se pudo cargar la información. Reintentar más tarde."));document.getElementById("updated-at").textContent="No se pudo actualizar la información";}));
