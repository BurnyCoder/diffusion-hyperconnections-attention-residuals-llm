// The PDF uses a recorded still. In a browser the reader controls the GIF explicitly.
// https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html
const button = document.getElementById("movie-switch");
if (button) {
  const img = document.getElementById("token-gif");
  const still = img.getAttribute("src");
  function showPrediction(play) {
    img.src = play ? img.dataset.motion : still;
    img.alt = play
      ? "Five masked models score the same story, one original token at a time."
      : "Only the standard masked model chose the original word great. The hybrid chose loud.";
    button.textContent = play ? "Stop animation" : "Play animation";
  }
  button.addEventListener("click", () => showPrediction(img.getAttribute("src") === still));
  window.addEventListener("beforeprint", () => showPrediction(false));
}

// The appendix keeps the complete transcripts available while either replay is running.
for (const replay of document.querySelectorAll("button[data-replay]")) {
  const image = new Image();
  image.alt = replay.previousElementSibling.textContent + ". The table below lists each step.";
  replay.addEventListener("click", () => {
    if (image.isConnected) {
      image.remove();
      replay.textContent = "Play animation";
    } else {
      image.src = replay.dataset.replay;
      replay.after(image);
      replay.textContent = "Stop animation";
    }
  });
}

// A table can be wider than a phone. Keep its header cells and allow local keyboard scrolling.
for (const table of document.querySelectorAll("table")) {
  const wrap = document.createElement("div");
  wrap.className = "table-wrap";
  table.before(wrap);
  wrap.appendChild(table);
}
