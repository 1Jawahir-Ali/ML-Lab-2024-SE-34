/* ===== Behaviour only: state, API calls, live calculation, DOM updates ===== */
(() => {
  "use strict";

  const CFG = { debounceMs: 300, scaleLakh: 40, defaults: { year: 2015, km: 60000 },
                limits: { yearMin: 1990, yearMax: 2025, kmMax: 2000000 } };
  const $ = (id) => document.getElementById(id);
  const el = Object.fromEntries(["form","model","year","yearRange","km","kmRange","price","range","barwrap","fill","dot",
    "sLow","sHigh","sMae","warning","error","accuracy","status","reset"].map((id) => [id, $(id)]));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const state = { timer: null, controller: null, shown: 0 };

  /* ---------- pure helpers (calculation logic) ---------- */
  const fmt = (n) => Number(n).toLocaleString("en-PK");
  const clamp = (v, lo, hi) => Math.min(Math.max(v, lo), hi);
  const pctOf = (v, lo, hi) => ((clamp(v, lo, hi) - lo) / (hi - lo)) * 100;
  const scalePct = (lakh) => pctOf(lakh, 0, CFG.scaleLakh);

  function readInputs() {
    return { model: el.model.value, year: parseInt(el.year.value, 10), km: parseInt(el.km.value, 10),
             fuel: el.form.elements.fuel.value };
  }
  function validate(c) {
    const L = CFG.limits;
    if (!c.model) return "Choose a car model.";
    if (!Number.isInteger(c.year) || c.year < L.yearMin || c.year > L.yearMax) return `Enter a year between ${L.yearMin} and ${L.yearMax}.`;
    if (!Number.isInteger(c.km) || c.km < 0 || c.km > L.kmMax) return `Mileage must be between 0 and ${fmt(L.kmMax)} km.`;
    return "";
  }

  /* ---------- DOM updates ---------- */
  function show(node, text) { node.textContent = text; node.hidden = !text; }
  function setStatus(kind, text) { el.status.dataset.state = kind; el.status.textContent = text; }

  function paintSlider(range) {
    range.style.setProperty("--p", pctOf(range.value, range.min, range.max) + "%");
  }
  function linkPair(num, range) {            // number box <-> slider, kept in sync
    num.addEventListener("input", () => { if (num.value !== "") { range.value = clamp(+num.value, +range.min, +range.max); paintSlider(range); } });
    range.addEventListener("input", () => { num.value = range.value; paintSlider(range); });
  }

  function countUp(target) {
    if (reduceMotion) { el.price.textContent = fmt(target); state.shown = target; return; }
    const from = state.shown, t0 = performance.now(), dur = 450;
    (function tick(t) {
      const p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      el.price.textContent = fmt(Math.round(from + (target - from) * e));
      if (p < 1) requestAnimationFrame(tick); else state.shown = target;
    })(t0);
  }

  function render(d) {
    el.price.classList.remove("idle", "stale");
    countUp(d.estimate_pkr);
    el.range.textContent = `${d.estimate_lakh} lakh · likely ${d.low_lakh}–${d.high_lakh} lakh`;
    el.barwrap.hidden = false;
    el.fill.style.left = scalePct(d.low_lakh) + "%";
    el.fill.style.width = Math.max(scalePct(d.high_lakh) - scalePct(d.low_lakh), 1.5) + "%";
    el.dot.style.left = scalePct(d.estimate_lakh) + "%";
    el.sLow.textContent = d.low_lakh + " lakh";
    el.sHigh.textContent = d.high_lakh + " lakh";
    show(el.warning, d.warning || "");
    show(el.error, "");
    setStatus("live", "Live");
  }

  /* ---------- talking to the API ---------- */
  async function api(path, options) {
    const res = await fetch(path, options);
    const data = await res.json();
    if (!res.ok) throw new Error(typeof data.detail === "string" ? data.detail : "Please check the details you entered.");
    return data;
  }

  async function estimate() {
    const car = readInputs(), problem = validate(car);
    if (problem) { show(el.error, problem); show(el.warning, ""); setStatus("error", "Check inputs"); return; }
    if (state.controller) state.controller.abort();            // cancel a stale request
    state.controller = new AbortController();
    try {
      const d = await api("/predict", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify(car), signal: state.controller.signal });
      render(d);
    } catch (err) {
      if (err.name === "AbortError") return;
      show(el.error, err.message || "Something went wrong."); setStatus("error", "Offline");
    }
  }

  function schedule() {                      // debounce: wait until the user pauses
    clearTimeout(state.timer);
    el.price.classList.add("stale"); setStatus("busy", "Calculating…");
    state.timer = setTimeout(estimate, CFG.debounceMs);
  }

  /* ---------- start-up ---------- */
  function setDefaults(o) {
    el.year.value = CFG.defaults.year; el.km.value = CFG.defaults.km;
    el.yearRange.value = CFG.defaults.year; el.kmRange.value = CFG.defaults.km;
    el.form.elements.fuel.value = "Petrol";
    [el.yearRange, el.kmRange].forEach(paintSlider);
  }

  async function init() {
    try {
      const o = await api("/options");
      el.model.replaceChildren(...o.models.map((m) => new Option(m, m)));
      el.model.value = o.models.includes("Civic") ? "Civic" : o.models[0];
      el.yearRange.min = o.year_min; el.yearRange.max = o.year_max;
      el.kmRange.min = o.km_min; el.kmRange.max = o.km_max;
      el.sMae.textContent = o.mae_lakh + " lakh";
      el.accuracy.textContent = `Typical error on unseen cars: about ${o.mae_lakh} lakh (R² = ${o.r2}). Trained on ${o.year_min}–${o.year_max} models only.`;
      setDefaults(o);
      el.price.classList.add("idle");
      estimate();
    } catch {
      show(el.error, "Could not load the car list. Is the API running?");
      setStatus("error", "Offline");
    }
  }

  linkPair(el.year, el.yearRange);
  linkPair(el.km, el.kmRange);
  el.form.addEventListener("input", schedule);
  el.form.addEventListener("submit", (e) => e.preventDefault());
  el.reset.addEventListener("click", () => { setDefaults(); schedule(); });
  init();
})();
