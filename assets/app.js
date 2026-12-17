async function loadData(){
  const count=(data)=>Array.isArray(data)?data.length:0;
  try{
    const [opRes,decisionRes]=await Promise.all([
      fetch("data/oportunidades.json",{cache:"no-store"}),
      fetch("data/decisiones.json",{cache:"no-store"})
    ]);
    if(!opRes.ok||!decisionRes.ok) throw new Error("No se pudieron leer los registros");
    const opData=await opRes.json();
    const decisionData=await decisionRes.json();
    const opportunities=opData.opportunities||[];
    document.getElementById("op-count").textContent=count(opportunities);
    document.getElementById("decision-count").textContent=count(decisionData.decisions||[]);
    const tbody=document.getElementById("opportunities");
    if(!opportunities.length){
      tbody.innerHTML='<tr><td colspan="5" class="empty">Todavía no hay oportunidades verificadas registradas. El radar está preparado para recibir datos.</td></tr>';
      return;
    }
    tbody.innerHTML=opportunities.map(item=>{
      const safe=(value)=>String(value??"—").replace(/[&<>"']/g,char=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
      return '<tr><td><strong>'+safe(item.title)+'</strong></td><td>'+safe(item.territory)+'</td><td><span class="status">'+safe(item.status)+'</span></td><td>'+safe(item.priority)+'</td><td>'+safe(item.deadline)+'</td></tr>';
    }).join("");
  }catch(error){
    document.getElementById("op-count").textContent="—";
    document.getElementById("decision-count").textContent="—";
    document.getElementById("opportunities").innerHTML='<tr><td colspan="5" class="empty">No fue posible cargar los registros. Revisar publicación y rutas de datos.</td></tr>';
    console.error(error);
  }
}
document.addEventListener("DOMContentLoaded",loadData);