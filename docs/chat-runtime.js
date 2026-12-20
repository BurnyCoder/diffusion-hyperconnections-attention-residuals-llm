// Run an unpacked FP32 forward pass using the same model for all three attention layouts.
// https://onnxruntime.ai/docs/tutorials/web/large-models.html
// https://huggingface.co/docs/tokenizers/guides/wasm
import {allowedPairs} from "./chat-sampling.js";

const dist = "https://cdn.jsdelivr.net/npm/onnxruntime-web@1.31.1/dist/";
const base = new URL("inference/", import.meta.url);

async function checked(bytes, expected) {
  const digest = new Uint8Array(await crypto.subtle.digest("SHA-256", bytes));
  if (Array.from(digest, n => n.toString(16).padStart(2, "0")).join("") !== expected) {
    throw Error("The file differs from its published SHA-256. Reload before trying again.");
  }
  return bytes;
}

async function download(url, hash, report, size) {
  const response = await fetch(url, {credentials: "omit", referrerPolicy: "no-referrer"});
  if (!response.ok) throw Error("Download failed (HTTP " + response.status + "). Please retry.");
  if (!size) return checked(new Uint8Array(await response.arrayBuffer()), hash);
  const buffer = new Uint8Array(size);
  const reader = response.body.getReader();
  let offset = 0, last = -1;
  for (;;) {
    const {value, done} = await reader.read();
    if (done) break;
    if (offset + value.length > size) throw Error("Oversized checkpoint.");
    buffer.set(value, offset);
    offset += value.length;
    const percent = Math.floor(offset / size * 100);
    if (percent > last) { report(percent); last = percent; }
  }
  if (offset !== size) throw Error("The checkpoint download was interrupted. Retry to load it again.");
  return checked(buffer, hash);
}

async function weights(catalogue, model, report) {
  // Cache only immutable model files. A cached model must pass the same checksum on every load.
  const path = "https://huggingface.co/" + catalogue.repo + "/resolve/" + model.revision +
    "/checkpoints/" + model.id + "/model.safetensors";
  let cache;
  try {
    cache = await caches.open("residual-lab-weights-v1");
    const hit = await cache.match(path);
    if (hit) {
      const file = await checked(new Uint8Array(await hit.arrayBuffer()), model.sha256);
      report("Verified cached weights · " + model.id, 100);
      return file;
    }
  } catch { report("Checking the published copy"); }
  report("Downloading " + model.id + " · " + (model.bytes / 1048576).toFixed(1) + " MiB", 0);
  const bytes = await download(path, model.sha256, percent => report(null, percent), model.bytes);
  report("Verified SHA-256 · " + model.sha256.slice(0, 12));
  if (cache) {
    try { await cache.put(path, new Response(bytes)); }
    catch { report("Running without persistent model storage"); }
  }
  return bytes;
}

export async function loadModel(catalogue, model, report) {
  report("Loading the WebAssembly runtime and story tokenizer");
  const [ort, {Tokenizer}, json, graph] = await Promise.all([
    import(dist + "ort.wasm.bundle.min.mjs"),
    import("https://cdn.jsdelivr.net/npm/tokenizers-wasm@1.0.0/index.js"),
    download(new URL("tokenizer.json", base), catalogue.tokenizer),
    download(new URL(model.residual + ".onnx", base), catalogue.graphs[model.residual]),
  ]);
  ort.env.wasm.numThreads = 1;
  ort.env.wasm.wasmPaths = dist;
  const decoder = new TextDecoder();
  const tokenizer = Tokenizer.fromJson(decoder.decode(json));
  const file = await weights(catalogue, model, report);
  // Safetensors offsets start after an unsigned little-endian header length and the JSON.
  // https://github.com/huggingface/safetensors#format
  const offset = 8 + Number(new DataView(file.buffer).getBigUint64(0, true));
  const metadata = JSON.parse(decoder.decode(file.subarray(8, offset))).__metadata__;
  if (metadata.residual !== model.residual || metadata.family !== model.family ||
      metadata.seed !== model.seed || Number(metadata.step) !== model.steps ||
      file.length - offset !== model.parameters * 4) throw Error("Wrong checkpoint configuration.");
  report("Preparing " + model.parameters.toLocaleString("en-US") + " parameters · CPU FP32");
  const session = await ort.InferenceSession.create(graph, {
    executionProviders: ["wasm"], externalData: [{path: "weights.bin", data: file.subarray(offset)}],
  });
  const tensor = values => new ort.Tensor("int64", BigInt64Array.from(values, BigInt), [1, values.length]);
  async function forward(ids, selected) {
    const n = ids.length;
    const allowed = new ort.Tensor("bool", allowedPairs(model.family, n), [n, n]);
    const {logits} = await session.run({tokens: tensor(ids), allowed, selected: tensor(selected)});
    if (logits.data.length !== 4094 * selected.length) throw Error("Unexpected vocabulary width.");
    return selected.map((_, i) => logits.data.subarray(4094 * i, 4094 * (i + 1)));
  }
  report("Ready · " + model.id + " · " + model.revision.slice(0, 10));
  return {tokenizer, forward, close: async () => { tokenizer.free(); await session.release(); }};
}
