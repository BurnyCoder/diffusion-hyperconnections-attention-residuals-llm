// The interactive sampler reuses the inference layouts of src/residual_lab/model.py and
// the position policies of src/residual_lab/score.py. Never read a test reference here.
const BOS = 4094, MASK = 4095, BLOCK = 16;

export function contextText(history, input, mode, extend = false) {
  // Dialogue is a story about two speakers. A blank history in story mode keeps every byte.
  const prompt = (text, format) => format === "dialogue" ? 'Lily said, "' + text + '"\nTom replied, "' : text;
  const turns = history.map(turn => prompt(turn.input, turn.mode || mode) + turn.output);
  if (!extend) turns.push(prompt(input, mode));
  return turns.join("\n");
}

export function allowedPairs(family, length) {
  // Recomputing the whole sequence avoids cache mutation when a denoising step is provisional.
  const mask = new Uint8Array(length * length);
  for (let q = 0; q < length; q++) {
    const end = family === "masked" ? length : family === "ar" ? q + 1 : (Math.floor(q / BLOCK) + 1) * BLOCK;
    mask.fill(1, q * length, q * length + Math.min(end, length));
  }
  return mask;
}

function confidence(row) {
  // Largest softmax probability, evaluated stably before applying the optional temperature.
  let peak = -Infinity, total = 0;
  for (const x of row) if (x > peak) peak = x;
  for (const x of row) total += Math.exp(x - peak);
  if (!Number.isFinite(total) || !total) throw Error("The model produced invalid probabilities.");
  return 1 / total;
}

export function choose(rows, missing, rule) {
  if (rule === "left") return [missing[0]];
  const scores = new Map(missing.map(i => [i, confidence(rows[i])]));
  return [...missing].sort((a, b) => scores.get(b) - scores.get(a) || a - b)
    .slice(0, rule === "confidence4" ? 4 : 1);
}

export function draw(row, temperature) {
  // Gumbel-max in JS double precision. Random draws differ from PyTorch.
  // https://arxiv.org/abs/2409.02908 and https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random
  let best = -Infinity, id = -1;
  for (let i = 0; i < row.length; i++) {
    if (!Number.isFinite(row[i])) throw Error("The model produced invalid logits.");
    const u = temperature ? Math.max(Number.MIN_VALUE, Math.random()) : 0;
    const value = temperature ? row[i] - temperature * Math.log(-Math.log(u)) : row[i];
    if (value > best) { best = value; id = i; }
  }
  if (id < 0) throw Error("No next token was available.");
  return id;
}

export async function generate({family, prefix, length, rule, temperature}, forward, emit) {
  if (!["ar","masked","block"].includes(family) || !["left","confidence1","confidence4"].includes(rule)
      || !Number.isInteger(length) || length < 1 || length > 32 || !prefix.length || prefix.length > 96
      || prefix.some(id => !Number.isInteger(id) || id < 0 || id >= BOS)
      || !Number.isFinite(temperature) || temperature < 0 || temperature > 2) throw Error("Invalid request.");
  const output = new Array(length).fill(null);
  if (family === "ar") {
    const ids = [BOS, ...prefix];
    for (let i = 0; i < length; i++) {
      const [row] = await forward(ids, [ids.length - 1]);
      output[i] = draw(row, temperature);
      ids.push(output[i]);
      emit([...output], [i], length);
    }
    return output;
  }
  // An unaligned block prompt fixes the visible part of its last block. Its rest is noisy.
  // A partial final block keeps masks beyond the requested output. No future block is visible.
  const ids = [...prefix];
  for (let first = 0; first < length;) {
    const count = family === "block" ? BLOCK - ids.length % BLOCK : length;
    const start = ids.length, limit = Math.min(count, length - first);
    ids.push(...new Array(count).fill(MASK));
    let missing = Array.from({length: limit}, (_, i) => i);
    while (missing.length) {
      const active = rule === "left" ? missing.slice(0, 1) : missing;
      const logits = await forward(ids, active.map(i => start + i));
      const rows = [];
      active.forEach((position, j) => { rows[position] = logits[j]; });
      const positions = choose(rows, active, rule);
      for (const i of positions) {
        ids[start + i] = output[first + i] = draw(rows[i], temperature);
      }
      missing = missing.filter(i => !positions.includes(i));
      emit([...output], positions.map(i => i + first), first + limit);
    }
    first += limit;
  }
  return output;
}
