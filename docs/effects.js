/* Visualize the saved estimates. All resampling happens in src/residual_lab/analysis.py.
   The browser never infers precision from example stories or imputes unfinished runs. */
"use strict";

const effectNames = {
  G: ["Standard − hybrid", "Does the direct combination improve on ordinary residuals?"],
  "B-M": ["Standard − mHC", "What changes if we add only persistent streams?"],
  "B-A": ["Standard − AttnRes", "What changes if we add only attention over depth?"],
  "B-MSAR": ["Standard − MSAR", "What changes if we use temporary convolution views?"],
  "M-J": ["mHC − hybrid", "Does adding depth attention help a model with mHC?"],
  "A-J": ["AttnRes − hybrid", "Does adding mHC help a model with depth attention?"],
  S: ["Gain beyond addition", "Joint gain minus the sum of both individual gains."],
  "J-MSAR": ["Hybrid − MSAR", "Does MSAR improve on the direct combination?"],
  "A-MSAR": ["AttnRes − MSAR", "Does MSAR improve on depth attention alone?"],
  D: ["Hybrid gain", "Standard loss minus hybrid loss, compared across objectives."],
  three_way: ["Gain beyond addition", "Compare the departure from additive gains across objectives."],
  msar_difference: ["MSAR gain", "Hybrid loss minus MSAR loss, compared across objectives."]
};

function signedEffect(value) {
  return (value < 0 ? "−" : value > 0 ? "+" : "") + Math.abs(value).toFixed(5);
}

// A shared linear scale, symmetric around zero, keeps negative and positive effects comparable.
function effectRow(key, entry, extent) {
  const within = key.includes(".");
  const term = within ? key.split(".")[1] : key.replace(/^block_/, "");
  const [title, explain] = effectNames[term];
  const comparison = key.startsWith("block_") ? "Block − AR" : "Masked − AR";
  const row = node("div", null, "pairedRow");
  row.dataset.effect = key;
  const detail = node("div");
  detail.append(node("strong", within ? title : comparison + " · " + title), node("p", explain));
  const graph = node("div", null, "intervalPlot");
  graph.setAttribute("aria-hidden", "true");
  const [low, high] = entry.ci;
  const position = value => 50 + 50 * value / extent;
  const interval = node("div", null, "pairedRange");
  interval.style.left = position(low) + "%";
  interval.style.width = (position(high) - position(low)) + "%";
  const point = node("span", null, "pairedMean");
  point.style.left = position(entry.mean) + "%";
  graph.append(interval, point);
  const values = node("div", null, "estimate");
  values.append(node("strong", signedEffect(entry.mean)),
    node("span", "95% CI  [" + signedEffect(low) + ", " + signedEffect(high) + "]"));
  const bySeed = Object.entries(entry.by_seed).map(([seed, value]) => seed + "  " + signedEffect(value));
  values.append(node("small", (bySeed.length === 1 ? "Seed " : "Seeds ") + bySeed.join("  ·  ")));
  row.append(detail, graph, values);
  return row;
}

function showEffects() {
  const panel = byId("effectPanel").value, group = byId("effectGroup").value;
  const validation = panel === "validation";
  const estimates = validation ? data.validation_effects : data.analysis[panel];
  const rows = group === "across" ?
    Object.entries(estimates || {}).filter(([key]) => !key.includes(".")) :
    Object.keys(effectNames).map(term => group + "." + term)
      .filter(key => estimates?.[key]).map(key => [key, estimates[key]]);
  byId("effectSource").href = data.repo + "/blob/main/reports/" +
    (validation ? "validation-effects.md" : "endpoints.md");
  byId("effectGuide").textContent = group === "across" ?
    "Positive values mean the gain was larger in the indicated diffusion model than in autoregression (AR). Check the individual gains as well. Both can be negative." :
    "For a pair, a positive difference favors the second design. The gain beyond addition compares the hybrid’s gain with the sum of the individual gains. Either can be negative.";
  const container = byId("effectRows");
  container.replaceChildren();
  const scope = validation ?
    "These monitored validation scores are exploratory. Extra comparisons with standard residuals were added after the first AttnRes run. Only the story test decides the primary comparison." :
    panel === "test" ? "The primary comparison is the masked minus AR hybrid gain across all three seeds." :
    "Transfer is a separate check on educational web pages.";
  byId("effectCaption").textContent = scope;
  if (!rows.length) {
    container.append(node("p", "Pending. No matched checkpoints have scores for this selection."));
    return;
  }
  const maximum = Math.max(...rows.flatMap(([, e]) => [e.mean, ...e.ci].map(Math.abs)));
  const extent = Math.max(0.00001, Math.ceil(maximum * 110000) / 100000);
  const axis = node("div", null, "pairedRow pairedAxis");
  const ticks = node("div", null, "pairedTicks");
  for (const tick of [-extent, 0, extent]) ticks.append(node("span", tick === 0 ? "0" : signedEffect(tick)));
  axis.append(node("span", "Comparison"), ticks, node("span", "Mean · nats per token"));
  container.append(axis);
  for (const [key, entry] of rows) container.append(effectRow(key, entry, extent));
  const count = rows[0][1].documents;
  byId("effectCaption").textContent = "Dots show means over matched seeds. Lines show 95% intervals from resampling " +
    count.toLocaleString("en-US") + " paired documents. They exclude uncertainty from retraining. " +
    "Only available comparisons are shown. " + scope;
}
