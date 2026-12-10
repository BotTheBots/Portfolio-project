/* Project page extras: poster slideshow and a full-screen button for the trailer. */
(function () {
  "use strict";

  // ----- Poster slideshow: shows one poster at a time and slowly cycles through them.
  const carousel = document.querySelector(".poster-carousel");
  if (carousel) {
    const slides = Array.from(carousel.querySelectorAll(".poster-slide"));
    const dots = Array.from(carousel.querySelectorAll(".poster-dot"));
    const caption = carousel.querySelector(".poster-caption");
    const interval = parseInt(carousel.dataset.interval, 10) || 5000;
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let current = 0;
    let timer = null;

    function show(i) {
      current = (i + slides.length) % slides.length;
      slides.forEach((s, n) => {
        s.classList.toggle("is-active", n === current);
        s.setAttribute("aria-hidden", n === current ? "false" : "true");
      });
      dots.forEach((d, n) => d.classList.toggle("is-active", n === current));
      if (caption && dots[current]) caption.textContent = dots[current].dataset.caption;
    }
    function start() { if (!reduceMotion && slides.length > 1) { stop(); timer = setInterval(() => show(current + 1), interval); } }
    function stop() { if (timer) { clearInterval(timer); timer = null; } }

    const prev = carousel.querySelector(".poster-nav.prev");
    const next = carousel.querySelector(".poster-nav.next");
    if (prev) prev.addEventListener("click", () => { show(current - 1); start(); });
    if (next) next.addEventListener("click", () => { show(current + 1); start(); });
    dots.forEach((d, n) => d.addEventListener("click", () => { show(n); start(); }));
    carousel.addEventListener("mouseenter", stop);
    carousel.addEventListener("mouseleave", start);
    // Pause the slideshow while the trailer is playing.
    const video = document.getElementById("project-video");
    if (video) { video.addEventListener("play", stop); video.addEventListener("pause", start); }
    start();
  }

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
