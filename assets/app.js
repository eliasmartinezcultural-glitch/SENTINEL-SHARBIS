async function loadData(){
 const files=["oportunidades","decisiones","prospectos","proyectos","agenda","fuentes","mercado-observado"];
 const data={};
 try{
  await Promise.all(files.map(async name=>{
   const response=await fetch("data/"+name+".json",{cache:"no-store"});
   if(!response.ok){if(name==="mercado-observado"){data[name]={marketplace:{queries:[]},public_web:{items:[]}};return;}throw new Error("No se pudo leer data/"+name+".json");}
   data[name]=await response.json();
  }));
  const list=(object,key)=>Array.isArray(object?.[key])?object[key]:[];
  const safe=value=>String(value??"—").replace(/[&<>"']/g,char=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
  const set=(id,value)=>{const el=document.getElementById(id);if(el)el.textContent=value;};
  const render=(id,rows,columns,empty)=>{
   const el=document.getElementById(id);if(!el)return;
   if(!rows.length){el.innerHTML='<tr><td colspan="'+columns+'" class="empty">'+empty+'</td></tr>';return;}
   el.innerHTML=rows.map(row=>'<tr>'+row.map(cell=>'<td>'+safe(cell)+'</td>').join("")+'</tr>').join("");
  };
  const opportunities=list(data.oportunidades,"opportunities");
  const decisions=list(data.decisiones,"decisions");
  const prospects=list(data.prospectos,"prospects");
  const projects=list(data.proyectos,"projects");
  const agenda=list(data.agenda,"items");
  const sources=list(data.fuentes,"sources");
  set("op-count",opportunities.length);set("decision-count",decisions.length);
  const activePriorities=opportunities.filter(x=>["P1","P2"].includes(String(x.priority||"").toUpperCase())&&!["ganada","perdida","descartada","vencida"].includes(String(x.status||"").toLowerCase())).length;
  set("priority-count",Math.min(activePriorities,5)+" / 5");
  set("prospect-count",prospects.length);set("project-count",projects.length);
  set("agenda-count",agenda.filter(x=>x.status!=="completed"&&x.status!=="closed").length);
  set("source-count",sources.length);
  render("opportunities",opportunities.map(x=>[x.title,x.territory,x.status,x.priority,x.deadline]),5,"Todavía no hay oportunidades verificadas registradas.");
  render("prospects",prospects.map(x=>[x.organization,x.sector,x.territory,x.relationship_stage,x.next_action]),5,"La cartera comienza vacía: no se inventan clientes ni contactos.");
  render("projects",projects.map(x=>[x.name,x.beneficiary_or_client,x.funding_or_revenue_model,x.status,x.next_decision]),5,"No hay proyectos cargados en la cartera ejecutiva.");
  const market=data["mercado-observado"]||{};
  const queries=list(market.marketplace,"queries");
  const money=value=>value==null?"—":"$ "+Math.round(Number(value)).toLocaleString("es-AR");
  render("market-prices",queries.filter(x=>x.status==="ok").map(x=>[x.query,x.count,money(x.prices?.median),x.prices?.sample_size||0]),4,"Todavía no hay precios consultados. Ejecutar el radar local.");
  const publicItems=list(market.public_web,"items");
  const newsEl=document.getElementById("public-signals");
  if(newsEl)newsEl.innerHTML=publicItems.slice(0,12).map(x=>'<article class="signal-card"><span>'+safe(x.publisher||"Fuente web pública")+'</span><h3>'+safe(x.title)+'</h3><small>'+safe([x.published||x.due_date,x.event_time,x.location].filter(Boolean).join(" · ")||"Fecha no informada")+'</small><a href="'+safe(x.url||x.source_url)+'" target="_blank" rel="noopener noreferrer">Abrir fuente ↗</a></article>').join("")||'<p class="empty">No hay señales web registradas. Ejecutar el primer barrido.</p>';
  const marketDecisions=market.decisions||{};
  const investment=marketDecisions.investment||{};
  const verdict=document.getElementById("investment-verdict");
  if(verdict)verdict.innerHTML='<strong>'+safe(investment.verdict||"SIN EVALUACIÓN")+'</strong><p>'+safe(investment.reason||"Esperando datos.")+'</p><small>'+safe(investment.next_step||"")+'</small>';
  const renderSignals=(id,items,empty)=>{
   const el=document.getElementById(id);if(!el)return;
   el.innerHTML=items.slice(0,8).map(x=>'<article class="signal-card"><span>'+safe(x.publisher||x.territory_hint||x.type||"Señal pública")+'</span><h3>'+safe(x.title)+'</h3><small>'+safe(x.published||x.due_date||"Fecha no informada")+'</small><a href="'+safe(x.url||x.source_url)+'" target="_blank" rel="noopener noreferrer">Ver publicación ↗</a></article>').join("")||'<p class="empty">'+empty+'</p>';
  };
  const localNow=new Date();const localToday=new Date(localNow.getTime()-localNow.getTimezoneOffset()*60000).toISOString().slice(0,10);
  const upcomingAgenda=agenda.filter(x=>(x.type?.includes("evento")||x.type?.includes("ciclo"))&&x.due_date&&x.due_date>=localToday).map(x=>({...x,publisher:"Agenda registrada · "+x.status}));
  renderSignals("event-signals",[...upcomingAgenda,...(marketDecisions.events?.signals||[])],"No hay indicios de eventos en esta muestra. Revisar agendas oficiales y repetir el radar.");
  renderSignals("commercial-signals",marketDecisions.commercial_needs?.signals||[],"No hay necesidades comerciales detectadas en esta muestra.");
  renderSignals("story-signals",marketDecisions.stories?.signals||[],"No hay historias sugeridas en esta muestra.");
  const sourceEl=document.getElementById("sources");
  sourceEl.innerHTML=sources.map(s=>'<article class="source-card"><div class="source-type">'+safe(s.category)+'</div><h3>'+safe(s.name)+'</h3><p>'+safe(s.territory)+' · '+safe(s.frequency)+'</p><a href="'+safe(s.url)+'" target="_blank" rel="noopener noreferrer">Consultar fuente ↗</a></article>').join("");
 }catch(error){
  ["op-count","decision-count","prospect-count","project-count","agenda-count","source-count"].forEach(id=>setError(id));
  console.error(error);
  ["opportunities","prospects","projects"].forEach(id=>{const el=document.getElementById(id);if(el)el.innerHTML='<tr><td colspan="5" class="empty">Error al cargar registros. Revisar archivos JSON y publicación.</td></tr>';});
  const sourceEl=document.getElementById("sources");if(sourceEl)sourceEl.textContent="No fue posible cargar el registro de fuentes.";
 }
}
function setError(id){const el=document.getElementById(id);if(el)el.textContent="!";}

function setupInvestmentCalculator(){
 const ids=["cost","capital","expenses","margin","jobs","rent"];
 const get=id=>Number(document.getElementById("calc-"+id)?.value||0);
 const button=document.getElementById("calc-run");
 const result=document.getElementById("calc-result");
 if(!button||!result)return;
 const fmt=n=>new Intl.NumberFormat("es-AR",{maximumFractionDigits:0}).format(n);
 button.addEventListener("click",()=>{
  const v=Object.fromEntries(ids.map(id=>[id,get(id)]));
  const missing=ids.filter(id=>document.getElementById("calc-"+id)?.value==="");
  if(missing.length){result.innerHTML="<strong>Faltan datos.</strong><p>Completá los seis campos con cifras reales. Si no conocés un valor, primero cotizalo.</p>";return;}
  if(v.cost<=0||v.margin<=0){result.innerHTML="<strong>NO COMPRAR.</strong><p>El costo y el margen neto por trabajo deben ser mayores que cero para evaluar recuperación.</p>";return;}
  const reserve=v.expenses*3;
  const after=v.capital-v.cost;
  const jobsToBreakEven=Math.ceil(v.cost/v.margin);
  const months=v.jobs>0?v.cost/(v.margin*v.jobs):Infinity;
  const rentTotal=v.rent*v.jobs*12;
  const affordable=after>=reserve;
  const demand=v.jobs>=2;
  const payback=months<=12;
  let verdict="NO INVERTIR TODAVÍA";
  let explanation="No hay evidencia suficiente para comprar. Alquilá o tercerizá mientras validás demanda y margen.";
  if(!demand)explanation="Hay menos de dos trabajos pagos confirmados por mes. La demanda recurrente todavía no justifica inmovilizar capital.";
  else if(!affordable)explanation="La compra dejaría menos de tres meses de gastos operativos disponibles. Protegé la caja.";
  else if(!payback)explanation="La recuperación supera doce meses con el volumen confirmado. Conviene alquilar, tercerizar o esperar.";
  else if(v.rent>0&&v.cost<=rentTotal){verdict="COMPRA PARA EVALUAR";explanation="Los datos ingresados muestran recuperación dentro de doce meses, dos o más trabajos confirmados al mes y caja de reserva. Aún necesitás tres cotizaciones y revisar garantía, mantenimiento e impuestos.";}
  else {verdict="COMPARAR ANTES DE COMPRAR";explanation="La compra no demuestra ventaja económica frente al alquiler estimado a doce meses. Negociá alquiler por jornada o tercerizá.";}
  result.innerHTML="<strong>"+verdict+"</strong><p>"+explanation+"</p><ul><li>Trabajos necesarios para recuperar la compra: "+fmt(jobsToBreakEven)+"</li><li>Tiempo estimado de recuperación: "+(Number.isFinite(months)?months.toFixed(1)+" meses":"no calculable sin trabajos confirmados")+"</li><li>Capital restante después de comprar: $ "+fmt(after)+"</li><li>Reserva mínima de tres meses: $ "+fmt(reserve)+"</li><li>Alquiler estimado en 12 meses con el volumen declarado: $ "+fmt(rentTotal)+"</li></ul><small>Resultado matemático basado en tus datos; no confirma que los trabajos se mantengan ni incluye reventa, financiación, impuestos o mantenimiento.</small>";
 });
}
document.addEventListener("DOMContentLoaded",()=>{loadData();setupInvestmentCalculator();});

