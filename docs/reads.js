/* Per-token norms and cosines from the recorded validation batch, without inference.
 * Keyboard operation follows https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range
 */
"use strict";

function showReads(){
  const profiles=data.readouts||{}, section=byId("reads"), menu=byId("readRun");
  const runs=data.runs.filter(row=>profiles[row.id]);
  section.hidden=!runs.length;
  if(!runs.length)return;
  const previous=menu.value, slider=byId("readStep"), image=byId("readImage");
  menu.replaceChildren(...runs.map(r=>new Option(r.id+" · "+label[r.family]+" · Seed "+r.seed,r.id)));
  if(profiles[previous])menu.value=previous;
  function inspect(){
    const trace=profiles[menu.value], index=Number(slider.value)-1;
    const [stream,depth,cosine]=trace[index];
    const head=index===trace.length-1;
    const at=head?"Output head":(index%2?"Feed-forward":"Attention")+" "+(1+Math.floor(index/2));
    slider.setAttribute("aria-valuetext",head?at:"Sublayer "+(index+1)+", "+at);
    byId("readPlot").lastElementChild.style.left=(15+80*index/(trace.length-1))+"%";
    const cells=[[head?"Final read":"Sublayer "+(index+1),at],["Stream length",num(stream,4)],
      ["Depth length",num(depth,4)],["Mean cosine",num(cosine,4)]];
    byId("readSummary").replaceChildren(...cells.map(([k,v])=>{
      const cell=node("div");cell.append(node("span",k),node("b",v));return cell;
    }));
  }
  function select(){
    const id=menu.value, row=runs.find(r=>r.id===id);
    slider.max=profiles[id].length;
    byId("readSource").href=data.repo+"/blob/main/results/"+id+"/diagnostics.json";
    byId("readFull").href=image.src="figures/readouts-"+id+".svg";
    image.alt=id+" · "+label[row.family]+" · Mean stream and depth lengths and cosine similarity. Select a sublayer for exact values.";
    byId("readSample").textContent={
      ar:"This model receives shifted clean text with a beginning token.",
      masked:"Half of each story’s tokens are hidden. The chart pools visible and masked positions.",
      block:"The chart pools the half-masked and clean copies of each story. Both copies contribute equally."
    }[row.family]+" The input differs across objectives. All charts share the same length scale.";
    inspect();
  }
  byId("readControls").onclick=()=>{byId("choose").value=menu.value;manual=true;render()};
  byId("readPlot").onclick=event=>{
    const box=image.getBoundingClientRect(), fraction=(event.clientX-box.left)/box.width;
    slider.value=1+Math.round((fraction-.15)/.8*(Number(slider.max)-1));
    inspect();
  };
  slider.oninput=inspect;menu.onchange=select;select();
}
