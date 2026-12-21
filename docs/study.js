/* Static snapshots on Pages, optional loopback-only process telemetry during a run. */
"use strict";
const byId=id=>document.getElementById(id);
const label={standard:"Standard",mhc:"mHC",attnres:"Block AttnRes",hybrid:"Direct hybrid",msar:"MSAR",
  ar:"AR",masked:"Masked",block:"Block"};
const designs={
  hybrid:"A sublayer reads a sum of two vectors. One comes from four persistent streams and the other from earlier depth groups. Both paths receive the same new output.",
  standard:"The model adds the output of each sublayer to a single running representation of the token.",
  mhc:"A learned matrix mixes four streams. Alternating column and row normalization aims for sums of one. After the fixed number of rounds, some columns still miss that target.",
  attnres:"Each sublayer has a learned query. It assigns different weights to the embedding and earlier groups of four sublayer outputs, independently at every token.",
  msar:"Each earlier source supplies four views. Three use causal filters of width 4, 8 and 12. The model retrieves a vector within each view, then combines them with sigmoid gates."
};
const accessText={
  ar:"The input starts with a beginning token and is shifted one position. Each query can see itself and earlier inputs. Its target is the following token.",
  masked:"The denoiser sees visible words and mask symbols on either side of a gap. It never sees the original token inside the gap.",
  block:"The top row is the noisy view. The bottom row is clean. A noisy query can read its own noisy block and strictly earlier clean blocks. A clean query reads only clean blocks through its own."
};
let data,live,query=6,manual=false;
function node(tag,str,style) {
  const x=document.createElement(tag); if(str!=null) x.textContent=str; if(style) x.className=style; return x;
}
function num(v,d=3){return v==null?"—":Number(v).toFixed(d)}
function pct(v){return v==null?"—":num(100*v,1)+"%"}
// A design has one size across objectives and seeds, including runs still in the queue.
function sizeOf(name){return data.sizes?.[name]?.toLocaleString("en-US")||"—"}
function design(){
  const name=byId("style").value;
  byId("route").src="figures/"+name+".svg";
  byId("route").alt=label[name]+" data flow";
  const counts=node("a",sizeOf(name)+" parameters");
  counts.href=data.repo+"/blob/main/reports/parameters.md";
  byId("explain").replaceChildren(counts," · "+designs[name]);
}
function access(){
  const type=byId("family").value,grid=byId("tokens");
  byId("access").textContent=accessText[type];
  if(type!=="block")query%=16;
  const block=i=>Math.floor(i%16/4);
  grid.replaceChildren();
  for(let i=0;i<(type==="block"?32:16);i++){
    const allowed=type==="masked"|| (type==="ar"?i<=query:
      ((query>=16)===(i>=16)&&block(i)===block(query)) || (i>=16&&block(i)<block(query)));
    const b=node("button",i===query?"◆":String(block(i)+1),i===query?"query":allowed?"allow":"");
    b.setAttribute("aria-label","Position "+i+", "+(allowed?"allowed":"hidden"));
    b.setAttribute("aria-pressed",i===query);
    b.onclick=()=>{query=i;access();grid.children[i].focus({preventScroll:true})};
    grid.append(b);
  }
}
function chart(points,metric) {
  const area=byId("plot");area.replaceChildren();
  area.setAttribute("aria-label",metric+" at "+points.length+" recorded updates");
  if(!points.length) {
    area.append(node("div",metric==="objective"||metric==="speed"?"Per-step telemetry is available during local training. The published record includes validation checkpoints.":"Waiting for the first validation panel. No measurements are plotted until the run starts.","empty"));
    return;
  }
  const ns="http://www.w3.org/2000/svg";
  function add(tag,attrs,value,owner=svg){
    const n=document.createElementNS(ns,tag);
    for(const [key,val] of Object.entries(attrs))n.setAttribute(key,val);
    if(value!=null)n.textContent=value;owner.append(n);return n;
  }
  const svg=document.createElementNS(ns,"svg"),width=Math.max(300,area.clientWidth-30),height=244;
  svg.setAttribute("viewBox","0 0 "+width+" "+height);area.append(svg);
  const x0=points[0][0],x1=Math.max(x0+1,points.at(-1)[0]),ys=points.map(p=>p[1]);
  const bottom=Math.min(...ys),top=Math.max(...ys);
  const span=Math.max(.02,top-bottom),lo=Math.max(0,bottom-.1*span),hi=top+.1*span;
  const x=v=>66+(v-x0)/(x1-x0)*(width-96),y=v=>207-(v-lo)/(hi-lo)*182;
  const fmt=v=>metric==="accuracy"?pct(v):num(v,metric==="speed"?0:hi-lo<.05?4:2);
  for(let i=0;i<5;i++){
    const tick=lo+(hi-lo)*i/4;
    add("line",{x1:66,x2:width-30,y1:y(tick),y2:y(tick),stroke:"#dce6e1"});
    add("text",{x:58,y:y(tick)+4,"text-anchor":"end",fill:"#506764"},fmt(tick));
  }
  const ticks=points.length===1?[x0]:[x0,Math.round((x0+x1)/2),x1];
  for(const t of new Set(ticks))add("text",{x:x(t),y:232,"text-anchor":"middle",fill:"#506764"},t);
  add("polyline",{points:points.map(p=>x(p[0])+","+y(p[1])).join(" "),stroke:"#007b73",fill:"none","stroke-width":2.5,"stroke-linejoin":"round"});
  for(const [s,v] of points){
    const c=add("circle",{cx:x(s),cy:y(v),r:points.length>60?1.5:4,fill:"#007b73"});
    add("title",{},"Update "+s+" · "+fmt(v),c);
  }
}
function openRun(id){
  const button=node("button",id);
  button.onclick=()=>{manual=true;byId("choose").value=id;render();byId("monitor").scrollIntoView()};
  return button;
}
function showWorkload(){
  const budget=data.budget;
  byId("workload").hidden=!budget?.total;
  if(!budget?.total)return;
  // The train row can advance faster than the public snapshot and the user may be inspecting a different run.
  const active=data.runs.find(r=>r.id===live?.run);
  const newer=active&&live.phase==="training"?Math.max(0,live.step-(active.step||0)):0;
  const done=budget.updates+newer;
  const activeTotal=budget.active_total ?? budget.total;
  byId("overall").textContent=num(100*done/activeTotal,2)+"% of training updates · "+
    done.toLocaleString("en-US")+" of "+activeTotal.toLocaleString("en-US")+
    (activeTotal===budget.total?"":" · "+num(100*done/budget.total,2)+"% of original plan");
  byId("hours").replaceChildren(...Object.entries(budget.seed_hours).map(([seed,hours])=>{
    const jobs=data.runs.filter(r=>String(r.seed)===seed);
    const trained=jobs.filter(r=>["trained","evaluated"].includes(r.stage)).length;
    const card=node("div");
    const tested=jobs.filter(r=>r.stage==="evaluated").length;
    card.append(node("b","Seed "+seed),node("span",trained+" trained · "+tested+" tested"),
      node("strong",num(hours,2)+" training h left"));
    return card;
  }));
  const published=Object.fromEntries(data.highlights||[]);
  byId("estimates").textContent="Published snapshot · "+([published["Time remaining"],published["Held-out timing"]].filter(Boolean).join(" ")||
    (budget.evaluation?num(budget.evaluation,1)+" h evaluation allowance.":"All evaluations complete."));
  byId("powerUse").textContent=(published["Time and cost"]||"")+
    " GPU measurements include other activity on this device and exclude the rest of the computer.";
  byId("compute").href=data.repo+"/blob/main/reports/compute.md";
}
function showActivity(local,current,step){
  showWorkload();
  const total=local?.total||data.updates;
  byId("follow").hidden=!live||!manual;
  byId("coverage").hidden=!total||step==null;
  if(total&&step!=null){
    byId("steps").max=total;byId("steps").value=step;
    const remaining=local?.phase==="training"&&step>0?local.elapsed*(total-step)/step/60:null;
    byId("schedule").textContent=num(100*step/total,1)+"% of training"+
      (remaining!=null?" · about "+num(remaining,0)+" min left at the average pace":"");
  }
  const events=local?.events||local?.curve?.slice(-6).map(([k,loss,speed])=>
    "Update "+k+"   training loss "+num(loss,5)+"   "+num(speed,0)+" source tokens/s")||[];
  byId("events").hidden=!events.length;
  byId("terminal").textContent=events.join("\n");
  const controls=Object.entries(current.controls||{});
  if(current.swap!=null)controls.push(["swap",current.swap]);
  byId("controls").hidden=!controls.length;
  byId("comparisons").replaceChildren();
  const names={no_stream:"Remove stream read",no_depth:"Remove depth read",uniform:"Uniform depth weights",
    identity:"Identity transport",copies:"Copy raw view",average:"Average views",swap:"Gate swap"};
  for(const [op,value] of controls){
    const entry=node("span",names[op]);
    entry.append(node("b",(value>0?"+":"")+num(value,5)));
    const interval=cases?.intervals?.[current.id]?.[op];
    if(interval)entry.append(node("small","95% interval "+interval.ci.map(x=>num(x,5)).join(" to ")+" · "+interval.n+" stories"));
    byId("comparisons").append(entry);
  }
}
async function showCombinations(){
  const response=await fetch("combinations.json",{cache:"no-store"});
  if(!response.ok)throw Error("Comparison unavailable");
  const matrix=await response.json();
  byId("combinationTitle").textContent=matrix.title;
  byId("prior").textContent=matrix.lead;
  byId("key").textContent=matrix.key;
  byId("limits").textContent=matrix.limit+" Under each run, the final validation loss is in nats per token. A dash means pending. Select a run to inspect its training record.";
  byId("notes").href=data.repo+"/blob/main/reports/combinations.md";
  for(const row of matrix.rows){
    const r=node("tr",null,row.flags.every(Boolean)?"active":"");
    for(const present of row.flags)r.append(node("td",present?"Yes":"No",present?"yes":"no"));
    const ref=node("a",row.credit+" ↗"),claim=node("td",row.claim+" "),runs=node("td");
    ref.href=row.url;claim.append(ref);
    for(const id of row.ids){
      const box=node("span",null,"runEvidence"),score=node("small");
      score.dataset.score=id;
      box.append(openRun(id),score);
      runs.append(box);
    }
    r.append(node("td",row.name),claim,runs);
    byId("evidence").append(r);
  }
  updateEvidence();
}
function render(){
  const current=data.runs.find(r=>r.id===byId("choose").value)||data.runs[0];
  const chat=byId("chatRun");
  chat.hidden=!current.replay_exact;
  chat.href="chat.html?run="+current.id;
  chat.textContent="Chat with "+current.id+" →";
  const local=live?.run===current.id?live:null;
  updateEvidence();
  const panels=local?.panels||current.validation,latest=panels.at(-1),metric=byId("metric").value;
  const step=local?.step??current.step,stage=local?.phase||current.stage;
  const sensor=local?.latest?.sensors;
  byId("metrics").replaceChildren();
  const eligible=data.runs.filter(r=>r.stage!=="postponed").length;
  for(const [k,v,hint] of [["Checkpoints",data.trained+" / "+eligible,(eligible-data.trained)+" left to train"],
    ["Study design","3 × 5","Objectives × residuals"],
    ["Shared schedule",data.updates?data.updates.toLocaleString("en-US"):"Pending",data.updates?"Updates per model":"Awaiting pilot"],
    ["Held-out panels",data.evaluated+" / "+eligible,"Completed evaluations"]]){
    const cell=node("div",null,"metric");cell.append(node("small",k),node("strong",v),node("p",hint));byId("metrics").append(cell);
  }
  showActivity(local,current,step);
  byId("phase").textContent=[current.id,label[current.family],label[current.residual],sizeOf(current.residual)+" parameters","seed "+current.seed,stage,local?.progress,
    step!=null?"update "+step+" / "+(local?.total||data.updates||"—"):""].filter(Boolean).join("  ·  ");
  byId("resources").replaceChildren();
  // Never substitute a training peak for a missing sensor reading during generation.
  const savedOrLive=(key,saved)=>sensor?sensor[key]:saved;
  const memory=sensor?" GiB":" GiB peak";
  byId("resourceScope").textContent=sensor?"Sensor readings for the latest local activity":"Recorded training resources";
  for(const [k,v,unit] of [["GPU",savedOrLive("gpu_pct",current.gpu)," %"],["Tensor VRAM",savedOrLive("allocated_gib",current.vram)," GiB peak"],
    ["Device VRAM",savedOrLive("device_gib",current.device),memory],["GPU power",savedOrLive("power_w",current.power)," W"],
    ["CPU",savedOrLive("cpu_cores",current.cpu)," cores"],["Process RAM",savedOrLive("ram_gib",current.ram),memory],
    ["System RAM",savedOrLive("host_ram_gib",current.host_ram),memory],["Training",sensor?local.latest.source_tps:current.tps," tok/s"],
    ["Val. loss",latest?.nll," nats"],["Val. accuracy",latest?.accuracy!=null?latest.accuracy*100:null," %"],
    ["Story test",current.test," nats"],["Web test",current.web," nats"]]){
    if(v!=null)byId("resources").append(node("span",k+" "+num(v,k==="Training"?0:unit===" nats"?5:2)+unit));
  }
  for(const [k,v] of Object.entries(local?.phase==="Evaluation complete"&&current.stage==="evaluated"?{}:local?.scores||{}))
    byId("resources").append(node("span",k.replaceAll("_"," ")+" "+num(v,5)));
  const recent=metric==="objective"||metric==="speed";
  chart(recent?(local?.curve||[]).map(p=>[p[0],p[metric==="speed"?2:1]]):panels.map(p=>[p.step,p[metric]]),metric);
  byId("axisnote").textContent=recent?"Recent optimizer updates. Native losses differ by objective.":"Optimizer update · fixed validation stories · 32 teacher-forced target tokens per story.";
  byId("clock").textContent=(local?"Local reading ":"Snapshot ")+(local?.utc||data.utc).slice(0,19).replace("T"," ")+" UTC";
  const sample=local?.sample||latest?.example;
  byId("example").replaceChildren();
  if(sample){
    const input=node("article"),output=node("article");
    input.append(node("b",local?.sample?"Evaluation prompt":"Validation prefix"),document.createTextNode(sample.prompt));
    output.append(node("b",local?.sample?.kind||"Generated continuation"),document.createTextNode(sample.output),node("br"),node("br"),node("b",sample.kind==="Forced choice"?"Answer":"Reference continuation"),document.createTextNode(sample.reference));
    byId("example").append(input,output);
  }
  byId("finding").textContent=data.conclusion;
  byId("rows").replaceChildren();
  for(const row of data.runs){
    if(byId("seed").value&&row.seed!==byId("seed").value)continue;
    if(byId("filter").value&&row.family!==byId("filter").value)continue;
    const r=node("tr",null,current.id===row.id?"active":"");
    const cell=node("td");
    cell.append(openRun(row.id));
    if(row.replay_exact){
      const link=node("a","Chat ↗");
      link.href="chat.html?run="+row.id;
      link.setAttribute("aria-label","Chat with "+row.id);
      cell.append(link);
    }
    r.append(node("td",row.order),cell);
    const count=node("td",sizeOf(row.residual));count.dataset.size=row.residual;
    r.append(node("td",row.seed),node("td",label[row.family]),node("td",label[row.residual]),count);
    for(const field of [live?.run===row.id?live.phase:row.stage,
      num(row.hours,2),num(row.validation.at(-1)?.nll),num(row.test),num(row.web),pct(row.recall),pct(row.deduction)])r.append(node("td",field));
    byId("rows").append(r);
  }
}
// The same formatted measurements appear on the model card and in the PDF.
function showTable(id, table){
  if(!table)return;
  const head=node("thead"),body=node("tbody"),labels=node("tr");
  labels.append(...table.columns.map(k=>{
    const column=node("th",k);column.scope="col";return column;
  }));
  head.append(labels);
  for(const values of table.rows){
    const row=node("tr");
    row.append(...values.map((v,i)=>{
      const cell=node("td",v);
      // Reuse the published headings on narrow screens. https://designsystem.digital.gov/components/table/
      if(["completedRows","pairRows","probeRows","interventionRows"].includes(id))cell.dataset.label=table.columns[i];
      return cell;
    }));
    body.append(row);
  }
  byId(id).replaceChildren(head,body);
}
// The published comparisons include only finished runs. Live partial updates stay in the monitor.
function showHighlights(){
  showComparison();
  const pairs=data.pairwise;
  byId("pairs").hidden=!pairs?.rows?.length;
  if(pairs?.rows?.length){
    for(const field of ["Title","Answer","Key","Docs","Seeds","Transfer","Primary"]){
      byId("pair"+field).textContent=pairs[field.toLowerCase()];
    }
    showTable("pairRows",pairs);
    byId("seedReading").textContent=pairs.pattern;
    byId("pairReport").href=data.repo+"/blob/main/reports/pairwise.md";
  }
  const completed=data.completed_models;
  byId("completedModels").hidden=!completed?.rows?.length;
  byId("completionStatus").textContent=completed?.status||"";
  if(completed?.rows?.length){
    byId("completedTitle").textContent=completed.title;
    byId("completedNote").textContent=completed.note;
    byId("completedElapsed").textContent=completed.elapsed;
    showTable("completedRows",completed);
  }
  byId("heldGains").hidden=!data.heldOut?.rows?.length;
  showTable("heldRows",data.heldOut);
  byId("heldNote").textContent=data.heldOut?.note||"";
  byId("probePanel").hidden=!data.secondary?.length;
  if(data.secondary?.length){
    byId("probeChart").src="figures/paired-controls.svg?at="+encodeURIComponent(data.utc);
    byId("probeReport").href=data.repo+"/blob/main/reports/endpoints.md";
  }
  showTable("seedProgress",data.coverage);
  byId("waveCosts").hidden=!data.wave_costs?.rows?.length;
  if(data.wave_costs?.rows?.length){
    showTable("waveRows",data.wave_costs);
    byId("waveNote").textContent=data.wave_costs.note;
  }
  byId("matchedCosts").hidden=!data.matched_costs?.rows?.length;
  showTable("costRows",data.matched_costs);
  byId("costNote").textContent=data.matched_costs?.note||"";
  showTable("hardwareRows",data.hardware);
  byId("hardwareNote").textContent=data.hardware?.note||"";
  byId("generationHardware").hidden=!data.inference?.rows?.length;
  showTable("generationRows",data.inference);
  byId("generationNote").textContent=data.inference?.note||"";
  byId("computeReport").href=data.repo+"/blob/main/reports/compute.md";
  const rows=data.highlights||[];
  byId("highlights").hidden=!rows.length;
  byId("seedPanel").hidden=!data.seed_note;
  if(data.seed_note){
    byId("seedChart").src="figures/seed-gains.svg";
    byId("seedNote").textContent=data.seed_note;
    byId("seedReview").href=data.repo+"/blob/main/reports/reviews/38-completed-matrix.md";
    if(byId("auditReview"))byId("auditReview").href=data.repo+"/blob/main/reports/reviews/42-independent-audit.md";
  }
  byId("ledger").href=data.repo+"/blob/main/reports/progress.md";
  byId("edition").replaceChildren(...rows.flatMap(([label,statement])=>[
    node("dt",label),node("dd",statement)
  ]));
}
// Read the same-origin SVG so the interactive view cannot drift from the README.
// https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/contentDocument
function storyPlayer(paired=false){
  const control=id=>byId((paired?"pair-":"")+id);
  const image=control("sequence"), play=control("playStep"), slider=control("scrub");
  control("rawTrace").href=data.repo+"/blob/main/"+(paired?"reports/token-replay.md":"results/examples/T01-confidence4.json");
  function describe(frame,index){
    const text=panel=>[...panel.querySelectorAll(".reading text")].map(t=>t.textContent).join(" ");
    if(paired){
      for(const panel of frame.querySelectorAll("[data-run]")){
        const {run,probability}=panel.dataset;
        const step=panel.querySelector(".decision text").textContent;
        byId(run+"-choice").textContent=step+(probability?"  ·  "+probability:"");
        byId(run+"-text").textContent=text(panel);
      }
    }else{
      const added=[...frame.querySelectorAll(".new text:first-of-type")].map(t=>Number(t.textContent));
      byId("revealed").textContent=index===0?"Original ending for comparison":index===1?
        "The model starts with a blank ending.":"New positions  ·  "+added.join(", ");
      byId("reading").textContent=text(frame);
    }
  }
  function connect(){
    const frames=[...(image.contentDocument?.querySelectorAll(".phase")||[])];
    if(!frames.length||!control("playback").hidden)return;
    control("playback").hidden=false;
    frames.forEach(frame=>frame.style.animation="none");
    const last=frames.length-1, motion=matchMedia("(prefers-reduced-motion: reduce)");
    let active=!motion.matches, timer, index=0;
    slider.max=last;
    function show(i,animate=false){
      clearTimeout(timer);
      index=i;active=animate;
      frames.forEach((frame,k)=>frame.style.opacity=k===index?"1":"0");
      const current=frames[index], title=current.querySelector("text").textContent;
      control("frameName").textContent=title;
      describe(current,index);
      slider.value=index;slider.setAttribute("aria-valuetext",title);
      control("backStep").disabled=index===0;control("nextStep").disabled=index===last;
      play.textContent=active?"Pause":index===last?"Replay":"Play";
      if(active)timer=setTimeout(()=>show((index+1)%frames.length,true),Number(current.dataset.seconds)*1000);
    }
    play.onclick=()=>show(!active&&index===last?0:index,!active);
    slider.oninput=()=>show(Number(slider.value));
    control("backStep").onclick=()=>show(Math.max(0,index-1));
    control("nextStep").onclick=()=>show(Math.min(last,index+1));
    motion.onchange=()=>show(index);
    show(0,active);
  }
  image.addEventListener("load",connect,{once:true});
  connect();
}
async function load(){
  const snapshot=await fetch("study.json",{cache:"no-store"});
  if(!snapshot.ok)throw Error("Snapshot unavailable");
  data=await snapshot.json();
  showHighlights();
  storyPlayer(true);
  storyPlayer();
  connectMedia();
  byId("source").href=data.repo;byId("protocol").href=data.repo+"/blob/main/reports/preregistration.md";
  byId("paper").href=data.repo+"/blob/main/reports/paper.pdf";byId("hub").href=data.collection;
  byId("timeTarget").href=data.repo+"/blob/main/reports/trajectories.md";
  for(const r of data.runs)byId("choose").add(new Option(r.id+" · "+label[r.family]+" · "+label[r.residual],r.id));
  byId("choose").value=data.current||data.runs[0].id;
  for(const id of ["choose","seed","filter","metric"])byId(id).onchange=()=>{if(id==="choose")manual=true;render()};
  byId("style").onchange=design;byId("family").onchange=access;
  for(const id of ["effectPanel","effectGroup"])byId(id).onchange=showEffects;
  if(Object.keys(data.analysis?.test||{}).length)byId("effectPanel").value="test";
  showEffects();showReads();
  byId("follow").onclick=()=>{manual=false;if(live)byId("choose").value=live.run;render()};
  design();access();render();
  showCombinations().catch(error=>{byId("prior").textContent=error.message});
  await loadExamples();
  window.addEventListener("resize",render);
  if(["localhost","127.0.0.1"].includes(location.hostname)&&location.search!=="?snapshot"){
    async function poll(){
      try {
        const resp=await fetch("live.json",{cache:"no-store"});
        if(resp.ok){
          const update=await resp.json();
          if(update?.run){live=update;if(!manual)byId("choose").value=live.run}
          const previous=data.utc;
          data=await (await fetch("study.json",{cache:"no-store"})).json();
          if(previous!==data.utc){showEffects();showReads();showHighlights()}
          if(previous!==data.utc||Object.keys(cases?.outputs||{}).length!==data.trained)await loadExamples();
          render();
        }
      }catch{byId("clock").textContent="Connection interrupted · showing last reading"}
    }
    await poll();setInterval(poll,4000);
  }
}
load().catch(error=>{byId("phase").textContent="Could not load the research record. "+error.message});
