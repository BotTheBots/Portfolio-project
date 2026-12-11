/* Project page extras: a full-screen button for the trailer, and the live digit-recognition demo. */
(function () {
  "use strict";

  // ----- Full-screen button for the trailer (works even if a browser hides its own button).
  const fsButton = document.getElementById("video-fullscreen");
  const vid = document.getElementById("project-video");
  if (fsButton && vid) {
    fsButton.addEventListener("click", () => {
      if (vid.requestFullscreen) vid.requestFullscreen();
      else if (vid.webkitEnterFullscreen) vid.webkitEnterFullscreen();   // iPhone / older Safari
      else if (vid.webkitRequestFullscreen) vid.webkitRequestFullscreen();
      vid.play().catch(() => {});
    });
  }

  // ----- Live digit-recognition demo (machine learning project).
  const demo = document.getElementById("digits-demo");
  if (demo) {
    const grid = demo.querySelector(".digits-grid");
    const summary = demo.querySelector(".digits-summary");
    const buttons = demo.querySelectorAll("button[data-action]");

    function drawDigit(canvas, pixels) {
      const ctx = canvas.getContext("2d");
      const size = canvas.width / 8;
      pixels.forEach((value, i) => {
        const shade = Math.round(255 - (value / 16) * 255);    // 0 = white, 16 = black (as in ml1.py)
        ctx.fillStyle = `rgb(${shade},${shade},${shade})`;
        ctx.fillRect((i % 8) * size, Math.floor(i / 8) * size, size, size);
      });
    }

    function render(data, mistakes) {
      grid.innerHTML = "";
      let right = 0;
      data.digits.forEach(d => {
        if (d.correct) right += 1;
        const tile = document.createElement("div");
        tile.className = "digit-tile " + (d.correct ? "is-right" : "is-wrong");
        const canvas = document.createElement("canvas");
        canvas.width = canvas.height = 96;
        canvas.setAttribute("role", "img");
        canvas.setAttribute("aria-label", `Handwritten ${d.expected}`);
        drawDigit(canvas, d.pixels);
        const label = document.createElement("div");
        label.className = "digit-label";
        label.innerHTML = `<span class="guess">Model: <strong>${d.predicted}</strong></span>` +
          `<span class="actual">Actual: ${d.expected}</span>` +
          `<i class="bi ${d.correct ? "bi-check-circle-fill" : "bi-x-circle-fill"}"></i>`;
        tile.append(canvas, label);
        grid.append(tile);
      });
      if (mistakes) {
        const d = data.digits[0];
        summary.innerHTML = `This handwritten <strong>${d.expected}</strong> fooled the model, which read it as a <strong>${d.predicted}</strong>. ` +
          `It's one of only ${data.test_size - data.correct_total} mistakes out of ${data.test_size} test digits.`;
      } else {
        summary.innerHTML = `<strong>${right} of ${data.digits.length}</strong> correct this round. On all ${data.test_size} test digits the model scores ` +
          `<strong>${data.accuracy}%</strong> (${data.correct_total} correct), after learning from ${data.train_size.toLocaleString()} examples.`;
      }
    }

    async function load(mistakes) {
      buttons.forEach(b => b.disabled = true);
      summary.textContent = "Running the model…";
      try {
        const response = await fetch(demo.dataset.url + (mistakes ? "?mistakes=1" : ""));
        if (!response.ok) throw new Error(response.status);
        render(await response.json(), mistakes);
      } catch (e) {
        summary.textContent = "The demo couldn't load just now. Please try again in a moment.";
      } finally {
        buttons.forEach(b => b.disabled = false);
      }
    }

    demo.querySelector('[data-action="run"]').addEventListener("click", () => load(false));
    demo.querySelector('[data-action="mistake"]').addEventListener("click", () => load(true));
    load(false);
  }
})();
