const $ = (id) => document.getElementById(id);
const fmt = (n) => Number(n).toLocaleString("en-PK");
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
let shown = 0;

function show(el, text) { el.textContent = text; el.hidden = !text; }

function countUp(target) {               // animate the price number
  if (reduce) { $("price").textContent = fmt(target); shown = target; return; }
  const from = shown, t0 = performance.now(), dur = 700;
  (function tick(t) {
    const p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
    $("price").textContent = fmt(Math.round(from + (target - from) * e));
    if (p < 1) requestAnimationFrame(tick); else shown = target;
  })(t0);
}

function drawBar(est, low, high) {       // low-high band on a 0-40 lakh scale
  const pct = (v) => Math.max(0, Math.min(v / 40, 1)) * 100;
  $("barwrap").hidden = false;
  $("fill").style.left = pct(low) + "%";
  $("fill").style.width = Math.max(pct(high) - pct(low), 1.5) + "%";
  $("dot").style.left = pct(est) + "%";
}

async function init() {
  try {
    const res = await fetch("/options");
    if (!res.ok) throw new Error();
    const o = await res.json();
    $("model").innerHTML = o.models.map((m) => `<option value="${m}">${m}</option>`).join("");
    $("year").min = o.year_min; $("year").max = o.year_max; $("year").value = 2015;
    $("km").max = o.km_max;
    $("accuracy").textContent =
      `Typical error on unseen cars: about ${o.mae_lakh} lakh (R² = ${o.r2}). ` +
      `Trained on ${o.year_min}–${o.year_max} models only.`;
  } catch {
    show($("error"), "Could not load the car list. Is the API running?");
    $("go").disabled = true;
  }
}

$("form").addEventListener("submit", async (e) => {
  e.preventDefault();
  show($("error"), ""); show($("warning"), ""); $("range").textContent = "";

  const year = parseInt($("year").value, 10);
  const km = parseInt($("km").value, 10);
  if (Number.isNaN(year) || year < 1990 || year > 2025) return show($("error"), "Enter a year between 1990 and 2025.");
  if (Number.isNaN(km) || km < 0) return show($("error"), "Mileage must be 0 km or more.");

  const body = { model: $("model").value, year, km,
    fuel: document.querySelector("input[name=fuel]:checked").value };

  $("go").disabled = true; $("go").textContent = "Estimating…";
  try {
    const res = await fetch("/predict", { method: "POST",
      headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    const d = await res.json();
    if (!res.ok) throw new Error(typeof d.detail === "string" ? d.detail : "Please check the details you entered.");
    $("plate").classList.remove("idle");
    countUp(d.estimate_pkr);
    $("range").textContent = `${d.estimate_lakh} lakh · likely ${d.low_lakh}–${d.high_lakh} lakh`;
    drawBar(d.estimate_lakh, d.low_lakh, d.high_lakh);
    show($("warning"), d.warning || "");
    $("plate").classList.add("pop"); setTimeout(() => $("plate").classList.remove("pop"), 250);
    if (window.innerWidth <= 860) $("plate").scrollIntoView({ behavior: "smooth", block: "center" });
  } catch (err) {
    show($("error"), err.message || "Something went wrong.");
  } finally {
    $("go").disabled = false; $("go").textContent = "Estimate price";
  }
});

init();
