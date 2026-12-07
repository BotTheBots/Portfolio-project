/* Interactive "My journey" globe on the About page.
 *
 * Draws an orthographic (3D-looking) globe with D3, marks every place in PLACES (from
 * portfolio/content.py), connects them in order with a route, and highlights the countries.
 * Drag to rotate; click a marker or a list item to fly there; "Play my journey" tours them all.
 */
(function () {
  "use strict";

  const container = document.getElementById("globe");
  const dataEl = document.getElementById("places-data");
  if (!container || !dataEl || !window.d3 || !window.topojson) return;

  const places = JSON.parse(dataEl.textContent);
  const items = Array.from(document.querySelectorAll(".journey-item"));
  const playBtn = document.getElementById("journey-play");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const livedIds = new Set(places.map(p => p.country_id));

  const SIZE = 500;            // internal drawing size; the SVG scales to the container
  const R = SIZE / 2 - 14;     // globe radius
  let active = places.length - 1;   // start on the most recent place
  let userTookOver = false;
  let tourTimer = null;

  const projection = d3.geoOrthographic()
    .scale(R).translate([SIZE / 2, SIZE / 2]).clipAngle(90).precision(0.5);
  const path = d3.geoPath(projection);

  const svg = d3.select(container).append("svg")
    .attr("viewBox", `0 0 ${SIZE} ${SIZE}`)
    .attr("aria-hidden", "true");

  // Ocean gradient gives the sphere some depth.
  const defs = svg.append("defs");
  const grad = defs.append("radialGradient").attr("id", "ocean").attr("cx", "38%").attr("cy", "32%");
  grad.append("stop").attr("offset", "0%").attr("stop-color", "#1e3a64");
  grad.append("stop").attr("offset", "100%").attr("stop-color", "#0b1f3a");

  svg.append("circle").attr("class", "globe-halo").attr("cx", SIZE / 2).attr("cy", SIZE / 2).attr("r", R + 4);
  svg.append("path").datum({ type: "Sphere" }).attr("class", "globe-sphere");
  svg.append("path").datum(d3.geoGraticule10()).attr("class", "globe-graticule");
  const landLayer = svg.append("g");
  const route = svg.append("path").attr("class", "globe-route")
    .datum({ type: "LineString", coordinates: places.map(p => [p.lon, p.lat]) });
  const markerLayer = svg.append("g");
  const label = svg.append("text").attr("class", "globe-label");

  const markers = markerLayer.selectAll("g").data(places).join("g")
    .attr("class", "globe-marker")
    .attr("tabindex", -1)
    .on("click", (event, d) => { stopTour(); select(places.indexOf(d), true); });
  markers.append("circle").attr("class", "pulse").attr("r", 9);
  markers.append("circle").attr("class", "dot").attr("r", 10);
  markers.append("text").text((d, i) => i + 1);

  function render() {
    svg.selectAll(".globe-sphere, .globe-graticule").attr("d", path);
    landLayer.selectAll("path").attr("d", path);
    route.attr("d", path);
    const center = projection.invert([SIZE / 2, SIZE / 2]);
    markers.each(function (d) {
      const visible = d3.geoDistance([d.lon, d.lat], center) < Math.PI / 2 - 0.05;
      const [x, y] = projection([d.lon, d.lat]);
      d3.select(this).attr("transform", `translate(${x},${y})`).style("display", visible ? null : "none");
    });
    const p = places[active];
    const visible = d3.geoDistance([p.lon, p.lat], center) < Math.PI / 2 - 0.05;
    const [lx, ly] = projection([p.lon, p.lat]);
    label.attr("x", lx + 16).attr("y", ly - 14).text(visible ? `${p.city}, ${p.country}` : "");
  }

  function select(index, animate) {
    active = index;
    items.forEach((el, i) => el.classList.toggle("is-active", i === index));
    markers.classed("active", (d, i) => i === index);
    const currentCountry = places[index].country_id;
    landLayer.selectAll("path").classed("current", d => d.id === currentCountry);
    flyTo(places[index], animate && !reduceMotion);
  }

  function flyTo(place, animate) {
    const target = [-place.lon, -place.lat * 0.75, 0];   // tilt a little so the place sits slightly high
    if (!animate) { projection.rotate(target); render(); return; }
    const start = projection.rotate();
    // Take the short way around the globe.
    let dLon = target[0] - start[0];
    dLon = ((dLon + 540) % 360) - 180;
    const interp = d3.interpolate(start, [start[0] + dLon, target[1], 0]);
    d3.transition().duration(1200).ease(d3.easeCubicInOut)
      .tween("rotate", () => t => { projection.rotate(interp(t)); render(); });
  }

  // Drag to rotate.
  d3.select(container).call(d3.drag()
    .on("start", () => { userTookOver = true; stopTour(); svg.interrupt(); })
    .on("drag", (event) => {
      const k = 75 / projection.scale();
      const [lambda, phi] = projection.rotate();
      projection.rotate([lambda + event.dx * k, Math.max(-80, Math.min(80, phi - event.dy * k))]);
      render();
    }));

  // Slow spin until the visitor interacts.
  if (!reduceMotion) {
    d3.timer((elapsed) => {
      if (userTookOver || tourTimer || elapsed < 2500) return;   // hold still briefly, then spin
      const r = projection.rotate();
      projection.rotate([r[0] + 0.08, r[1], r[2]]);
      render();
    });
  }

  // Timeline list and "Play my journey".
  items.forEach((el, i) => el.addEventListener("click", () => {
    userTookOver = true; stopTour(); select(i, true);
  }));

  function stopTour() {
    if (tourTimer) { clearInterval(tourTimer); tourTimer = null; }
    if (playBtn) playBtn.innerHTML = '<i class="bi bi-play-fill"></i> Play my journey';
  }
  if (playBtn) playBtn.addEventListener("click", () => {
    if (tourTimer) { stopTour(); return; }
    userTookOver = true;
    let i = 0;
    select(i, true);
    playBtn.innerHTML = '<i class="bi bi-stop-fill"></i> Stop';
    tourTimer = setInterval(() => {
      i += 1;
      if (i >= places.length) { stopTour(); return; }
      select(i, true);
    }, 2600);
  });

  // Load the world map, then draw.
  fetch(container.dataset.mapUrl)
    .then(r => r.json())
    .then(world => {
      const countries = topojson.feature(world, world.objects.countries).features;
      landLayer.selectAll("path").data(countries).join("path")
        .attr("class", d => "globe-land" + (livedIds.has(d.id) ? " lived" : ""));
      select(active, false);
    })
    .catch(() => { select(active, false); });
})();
