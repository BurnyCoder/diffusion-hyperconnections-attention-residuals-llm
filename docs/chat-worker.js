// The worker owns one checkpoint at a time. Stopping a reply terminates it, including its WASM heap.
// https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers
import {loadModel} from "./chat-runtime.js";
import {contextText, generate} from "./chat-sampling.js";

const send = (type, payload) => self.postMessage({type, time: new Date().toISOString(), ...payload});
const report = (message, percent) => send("log", {message, percent});
let selected, runtime;

self.onmessage = async ({data}) => {
  try {
    const {catalogue, id, history, input, mode, length, temperature, rule} = data;
    const model = catalogue.models.find(item => item.id === id);
    if (!model) throw Error("That checkpoint is unavailable.");
    if (selected !== id) {
      if (runtime) await runtime.close();
      selected = runtime = null;
      runtime = await loadModel(catalogue, model, report);
      selected = id;
    } else report("Reusing " + id + " in this tab");
    const {tokenizer, forward} = runtime;
    const text = contextText(history, input, mode, data.extend);
    const encoding = tokenizer.encode(text);
    const ids = Array.from(encoding.ids);
    encoding.free();
    if (!ids.length) throw Error("Enter a story or message.");
    const prefix = ids.slice(-96);
    const decode = tokens => tokenizer.decode(Uint32Array.from(tokens));
    send("context", {text: decode(prefix), ids: prefix, removed: ids.length - prefix.length});
    report("Generating " + length + " tokens · " + (model.family === "ar" ? "left" : rule));
    const begin = performance.now();
    const tokens = await generate({family: model.family, prefix, length, rule, temperature},
      forward, (values, changed, visible) => {
        // Decode adjacent tokens together so the final text also handles byte-level BPE boundaries.
        let rendered = "", group = [];
        for (const id of values.slice(0, visible)) {
          if (id === null) {
            if (group.length) rendered += decode(group);
            group = [];
            rendered += " ▢";
          } else group.push(id);
        }
        if (group.length) rendered += decode(group);
        const pieces = changed.map(i => decode([values[i]]));
        send("step", {rendered, values, changed, visible, pieces});
      });
    send("done", {output: decode(tokens), tokens, ms: performance.now() - begin});
  } catch (error) {
    send("error", {message: String(error.message || error)});
  }
};
