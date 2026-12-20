// The page handles interaction only. Prompts never form URLs or HTML.
// https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent
const $ = id => document.getElementById(id);
const families = {masked:"Masked diffusion", block:"Block diffusion", ar:"Autoregressive"};
const designs = {standard:"Standard", mhc:"mHC", attnres:"Block AttnRes", hybrid:"mHC + AttnRes", msar:"MSAR"};
const methods = {
  masked: "The model can fill gaps anywhere in the reply. Earlier choices stay fixed.",
  block: "The model fills the current 16-token block first. A partial prompt block keeps its known words.",
  ar: "The model adds one token at a time, reading only the words it has already seen.",
};
const examples = {
  dialogue:["Where is my red ball?", "Can we be friends?", "What is that sound?"],
  story:["Once upon a time, a tiny dragon", "Lily opened the box and saw", "It started to rain, so"],
};
const element = (tag, text, cls) => {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (cls) node.className = cls;
  return node;
};
let catalogue, model, worker, pending, turns = [], events = [], lastRule = "confidence1";
const stamp = () => new Date().toISOString();
function log(message, time = stamp()) {
  const line = time + "  " + message;
  events.push(line);
  console.info(line);
  $("log").append(document.createTextNode(line + "\n"));
  $("log").scrollTop = $("log").scrollHeight;
}
function status(text, percent) {
  $("state").textContent = text;
  $("progress").hidden = percent === undefined;
  if (percent !== undefined) $("progress").value = percent;
}
function controls() {
  const busy = Boolean(pending), last = turns.at(-1);
  document.body.classList.toggle("busy", busy);
  for (const id of ["model","mode","length","temperature"]) $(id).disabled = busy || !model;
  $("rule").disabled = busy || model?.family === "ar";
  $("send").hidden = busy;
  $("send").disabled = !model || !$("input").value.trim();
  $("stop").hidden = !busy;
  $("input").readOnly = busy;
  $("retry").hidden = busy || !last;
  $("retry").textContent = last && last.id !== model?.id ? "Retry with " + model.id : "Regenerate";
  $("continue").hidden = busy || !last || last.id !== model?.id || last.mode !== $("mode").value;
  $("empty").hidden = busy || Boolean(last);
}
function format() {
  const mode = $("mode").value;
  $("hint").textContent = mode === "story" ? "Start a story or choose an opening." : "Write a message for Tom or try a starter.";
  $("input").placeholder = mode === "story" ? "Write the beginning of a story…" : "Write a message…";
  $("suggestions").replaceChildren(...examples[mode].map(text => {
    const button = element("button", text);
    button.onclick = () => { $("input").value = text; controls(); $("input").focus(); };
    return button;
  }));
  controls();
}
function selectModel() {
  model = catalogue.models.find(item => item.id === $("model").value);
  if (!model) return;
  const family = model.family;
  $("modelInfo").textContent = model.parameters.toLocaleString("en-US") + " parameters · " +
    (model.bytes / 1048576).toFixed(1) + " MiB";
  $("weights").href = "https://huggingface.co/" + catalogue.repo + "/tree/" + model.revision + "/checkpoints/" + model.id;
  $("weights").hidden = false;
  $("family").textContent = families[family];
  $("seed").textContent = "Seed " + model.seed;
  $("method").textContent = methods[family];
  $("rule").value = family === "ar" ? "left" : lastRule;
  const bars = {ar:"aaaaax______", block:"aaaa_axa....", masked:"aa_a___ax__a"}[family];
  $("scheme").replaceChildren(...Array.from(bars, symbol => element("i", "", {x:"next",_:"blank",".":"future"}[symbol])));
  status(model.id + " selected · " + catalogue.models.length + " available");
  log("Selected " + model.id + " · " + families[family] + " · " + designs[model.residual] + " · seed " + model.seed);
  $("problem").hidden = true;
  $("trace").hidden = true;
  $("contextCount").textContent = "Latest 96 input tokens";
  history.replaceState(null, "", "?run=" + model.id);
  controls();
}
async function initialize() {
  try {
    const response = await fetch("inference/catalogue.json", {cache:"no-cache"});
    if (!response.ok) throw Error("The model list could not be loaded.");
    catalogue = await response.json();
    if (!catalogue.models.length) throw Error("No verified checkpoints are available.");
    $("model").replaceChildren();
    for (const [family, label] of Object.entries(families)) {
      const group = element("optgroup");
      group.label = label;
      for (const r of catalogue.models.filter(r => r.family === family)) {
        group.append(new Option(r.id + " · " + designs[r.residual] + " · seed " + r.seed, r.id));
      }
      $("model").append(group);
    }
    const requested = new URLSearchParams(location.search).get("run");
    const available = catalogue.models.some(r => r.id === requested);
    $("model").value = available ? requested : catalogue.models[0].id;
    selectModel();
    format();
    if (requested && !available) problem("That run has no verified checkpoint. Choose a trained model from the list.");
  } catch (e) {
    status("Model list unavailable");
    problem(e.message + " Reload this page to retry.");
  }
}

function message(type, label, text) {
  const item = element("article", undefined, type);
  const body = element("p", text);
  item.append(element("span", label, "who"), body);
  $("messages").append(item);
  return body;
}
function scrollThread() { $("thread").scrollTop = $("thread").scrollHeight; }
function transcript() {
  $("messages").replaceChildren();
  for (const turn of turns) {
    message("you", turn.mode === "story" ? "Your story" : "You", turn.input);
    message("reply", turn.label, turn.output);
  }
  scrollThread();
}
function step(frame) {
  const {values, changed, visible, pieces, rendered} = frame;
  const count = values.filter(x => x !== null).length;
  const label = count + " / " + values.length + " tokens";
  status(model.id + " · " + label, count / values.length * 100);
  $("step").textContent = label;
  $("trace").hidden = false;
  $("future").hidden = model.family !== "block";
  changed.forEach((i,j) => { pending.pieces[i] = pieces[j]; });
  $("tokens").replaceChildren(...values.map((id,i) => {
    const cls = i >= visible ? "future" : id === null ? "hidden" : changed.includes(i) ? "chosen" : "";
    const text = i >= visible ? "·" : id === null ? "" : pending.pieces[i].replaceAll(" ", "·").replaceAll("\n","↵");
    const token = element("span", text, cls);
    token.title = "Position " + (i + 1) + (id === null ? " · waiting" : " · ID " + id + " · " + pending.pieces[i]);
    return token;
  }));
  pending.body.textContent = pending.head + rendered;
  pending.body.classList.remove("progressText");
  scrollThread();
}
function problem(text) {
  $("problem").textContent = text;
  $("problem").hidden = false;
  log(text);
}
function cancel(error) {
  worker?.terminate();
  worker = null;
  pending = null;
  transcript();
  controls();
  $("trace").hidden = true;
  $("contextCount").textContent = "Latest 96 input tokens";
  status(error ? "Model unavailable" : "Stopped");
  if (error) problem(error + " Check your connection and try again.");
  else log("Cancelled before completing the reply.");
}
function eventsFromWorker({data}) {
  if (!pending) return;
  const {type, time} = data;
  if (type === "error") { cancel(data.message); return; }
  if (type === "log") {
    if (data.message) {
      log(data.message, time);
      status(data.message);
      pending.body.textContent = data.message;
    }
    if (data.percent !== undefined) status("Loading " + model.id + " · " + data.percent + "%", data.percent);
  }
  if (type === "context") {
    $("contextCount").textContent = data.ids.length + " input tokens" + (data.removed ? " · " + data.removed + " older tokens dropped" : "");
    log("Prompt " + JSON.stringify({text:data.text, ids:data.ids, dropped:data.removed}), time);
  }
  if (type === "step") {
    pending.order.push(data.changed.map(i => i + 1));
    step(data);
  }
  if (type !== "done") return;
  const {input, mode, label, head, order, base, action} = pending;
  log("Reply " + JSON.stringify({text:data.output, ids:data.tokens, positions:order, ms:data.ms}), time);
  turns = [...base, {id:model.id, input, mode, label, output:head + data.output}];
  if (action === "send") $("input").value = "";
  pending = null;
  transcript();
  controls();
  status(model.id + " · " + data.tokens.length + " tokens in " + (data.ms / 1000).toFixed(2) + " s");
  $("input").focus({preventScroll:true});
}
function reply(action) {
  if (!model || pending) return;
  const extend = action === "continue", fresh = action === "send", last = turns.at(-1);
  if (!fresh && !last) return;
  const input = fresh ? $("input").value : last.input;
  if (!input.trim()) return;
  const base = fresh ? [...turns] : turns.slice(0,-1);
  const mode = $("mode").value, rule = $("rule").value;
  const settings = {id:model.id, rule, mode, length:Number($("length").value), temperature:Number($("temperature").value)};
  const label = model.id + " · " + families[model.family] + " · " + designs[model.residual] + " · seed " + model.seed;
  $("problem").hidden = $("trace").hidden = true;
  $("direction").textContent = $("rule").selectedOptions[0].textContent;
  transcript();
  if (fresh) message("you", mode === "story" ? "Your story" : "You", input);
  else $("messages").lastChild.remove();
  const body = message("reply", label, "Preparing reply…");
  body.classList.add("progressText");
  pending = {base, action, input, mode, label, body, head:extend ? last.output : "", pieces:[], order:[]};
  controls();
  status("Preparing " + model.id);
  scrollThread();
  log("Request " + JSON.stringify({...settings, revision:model.revision, input, action}));
  try {
    if (!worker) {
      worker = new Worker("chat-worker.js", {type:"module"});
      worker.onmessage = eventsFromWorker;
      worker.onerror = event => cancel(event.message || "The browser worker could not start.");
    }
    worker.postMessage({...settings, catalogue, input, extend, history:extend ? turns : base});
  } catch (e) { cancel(e.message); }
}

$("model").onchange = selectModel;
$("mode").onchange = format;
$("rule").onchange = () => { lastRule = $("rule").value; };
$("temperature").oninput = () => { $("temp").value = Number($("temperature").value).toFixed(1); };
$("input").oninput = controls;
$("composer").onsubmit = event => { event.preventDefault(); reply("send"); };
$("input").onkeydown = event => {
  if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
    event.preventDefault(); reply("send");
  }
};
$("retry").onclick = () => reply("retry");
$("continue").onclick = () => reply("continue");
$("stop").onclick = () => cancel();
$("new").onclick = () => {
  if (pending) cancel();
  turns = []; events = []; $("log").replaceChildren(); $("input").value = "";
  transcript();
  if (model) selectModel();
  $("input").focus({preventScroll:true});
};
$("save").onclick = () => {
  const url = URL.createObjectURL(new Blob([events.join("\n") + "\n"],{type:"text/plain;charset=utf-8"}));
  const link = element("a");
  link.download = "story-chat-" + stamp().replaceAll(":", "-") + ".txt";
  link.href = url; link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1500);
};
initialize();
