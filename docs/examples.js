/* Final-checkpoint validation only. Keep the two types of output visually and logically separate.
   See https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent for safe text insertion. */
"use strict";
let cases, position = 0;

// The headline table uses only the last point of a completed schedule.
function updateEvidence() {
  for (const cell of document.querySelectorAll("[data-score]")) {
    const row = data.runs.find(r => r.id === cell.dataset.score);
    if (row?.stage === "postponed") {
      cell.textContent = "Postponed";
      cell.title = "Outside the current evaluation through T24";
      continue;
    }
    const final = row?.validation.at(-1);
    const available = ["trained", "evaluated"].includes(row?.stage) && final?.step === data.updates;
    cell.textContent = available ? num(final.nll, 3) : "—";
    cell.title = available ? "Final validation loss · " + num(final.nll, 5) : "Awaiting final checkpoint";
  }
}

// Never silently compare a partially trained model to a final one.
async function loadExamples() {
  try {
    const response = await fetch("examples.json", {cache: "no-store"});
    if (!response.ok) throw Error("The examples could not be loaded.");
    cases = await response.json();
    const available = data.runs.filter(r => cases.outputs[r.id] && ["trained", "evaluated"].includes(r.stage));
    if (!available.length) throw Error("The first checkpoint has not finished yet.");
    const story = byId("storyIndex");
    const previous = story.value;
    story.replaceChildren();
    cases.prompts.forEach((_, i) => story.add(new Option((i + 1) + " of " + cases.prompts.length, String(i))));
    story.value = previous || "0";
    story.disabled = false;
    story.onchange = () => {position = 0; readStory()};
    const a = byId("modelA"), b = byId("modelB");
    for (const select of [a, b]) {
      const current = select.value;
      select.replaceChildren();
      for (const row of available) {
        const description = [row.id, label[row.family], label[row.residual], "seed " + row.seed];
        select.add(new Option(description.join(" · "), row.id));
      }
      if (current && cases.outputs[current]) select.value = current;
      if (select === b && a.value === b.value) {
        if (available.length === 1) select.add(new Option("Awaiting a second checkpoint", ""));
        b.value = available.find(row => row.id !== a.value)?.id || "";
      }
      select.disabled = available.length === 1;
      select.onchange = readStory;
    }
    byId("reader").hidden = false;
    readStory();
    render();
  } catch (error) {
    byId("storyIndex").disabled = byId("reader").hidden = true;
    byId("readerStatus").textContent = error.message;
  }
}

// Truth and each model's top predictions share the same 32 positions.
function readStory() {
  const index = Number(byId("storyIndex").value);
  const source = cases.prompts[index];
  byId("samePrefix").textContent = source.prompt;
  byId("trueEnding").textContent = source.reference;
  const models = ["A", "B"].map(key => {
    const id = byId("model" + key).value;
    const run = data.runs.find(r => r.id === id);
    const response = cases.outputs[id]?.[index];
    const answer = byId("answer" + key);
    answer.replaceChildren();
    if (!response) {
      answer.append(node("p", "The next completed model will appear here.", "note"));
      return null;
    }
    answer.append(node("p", sizeOf(run.residual)+" parameters", "note"),
      node("p", response.generated, "continuation"));
    const link = node("a", "Read the recorded samples ↗");
    link.href = data.repo + "/blob/main/results/" + id + "/validation/" + data.updates + ".json";
    answer.append(link);
    return {key, id, run, response};
  }).filter(Boolean);
  const [a, b] = models;
  let notice = "Only final checkpoints appear here. All stories follow the original validation order.";
  if (b && a.id === b.id) notice += " You selected the same model twice.";
  if (b && a.run.seed !== b.run.seed) notice += " The training seeds differ.";
  if (b && a.run.family !== b.run.family) notice += " The training objectives differ.";
  byId("readerStatus").textContent = notice;
  const strips = byId("strips");
  strips.replaceChildren();
  const actual = source.reference_ids;
  const summary = [];
  for (const {id, key, response} of models) {
    const grid = node("div", null, "strip");
    let hits = 0;
    for (const [j, target] of actual.entries()) {
      const correct = response.predicted[j] === target;
      if (correct) hits++;
      const button = node("button", correct ? "✓" : "×", correct ? "hit" : "miss");
      const desc = "Model " + key + ", token " + (j + 1) + ", " + (correct ? "correct" : "other prediction");
      button.title = desc;
      button.setAttribute("aria-label", desc);
      button.dataset.offset = String(j);
      button.onclick = () => {position = j; inspectToken(actual, models)};
      grid.append(button);
    }
    const row = node("div", null, "positionRow");
    row.append(node("strong", key), grid);
    strips.append(row);
    const nll = -response.logp.reduce((x, y) => x + y, 0) / actual.length;
    summary.push(id + " · " + hits + "/" + actual.length + " correct · " + num(nll, 3) + " nats/token");
  }
  byId("storyScore").textContent = "This story only. " + summary.join("   /   ");
  inspectToken(actual, models);
}

function inspectToken(actual, models) {
  const here = byId("inspection");
  const piece = id => JSON.stringify(cases.vocabulary[id]);
  here.replaceChildren(node("b", "Position " + (position + 1) + " · Original " + piece(actual[position])));
  for (const {id, response} of models) {
    const top = piece(response.predicted[position]);
    const probability = Math.exp(response.logp[position]);
    const display = probability < 0.00005 ? "<0.005%" : num(100 * probability, 3) + "%";
    here.append(node("span", id + " chose " + top + " · " + display + " on the original"));
  }
  for (const item of byId("strips").querySelectorAll("button")) {
    item.setAttribute("aria-pressed", String(Number(item.dataset.offset) === position));
  }
}
