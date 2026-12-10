/* Project page extras: a full-screen button for the trailer. */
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
})();
