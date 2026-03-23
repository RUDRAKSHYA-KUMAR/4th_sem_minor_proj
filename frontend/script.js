/**
 * CareerLens — Frontend Logic
 * - Dynamic stream-based subject display
 * - Slider live updates
 * - Form validation
 * - FastAPI POST /predict integration
 * - Loading/result/error handling
 */

"use strict";

// ─── Config ───────────────────────────────────────────────────────────────────
const API_BASE = "http://127.0.0.1:8000";

// Career domain icons/emojis for result display
const DOMAIN_META = {
  "Technology": { icon: "⬡", color: "#7b9ea6", sub: "Engineering · Software · AI" },
  "Medical":    { icon: "⊕", color: "#6ea88c", sub: "Healthcare · Research · Pharmacy" },
  "Commerce":   { icon: "◈", color: "#c8a96e", sub: "Finance · Business · Economics" },
  "Arts":       { icon: "◇", color: "#a67b9e", sub: "Design · Performing Arts · Literature" },
  "Defence":    { icon: "△", color: "#a07060", sub: "Military · Civil Services · Security" },
};

// ─── DOM References ───────────────────────────────────────────────────────────
const streamSelect       = document.getElementById("stream");
const stepMarks          = document.getElementById("step-marks");
const stepPersonality    = document.getElementById("step-personality");
const stepPassion        = document.getElementById("step-passion");
const stepSubmit         = document.getElementById("step-submit");

const scienceMarks       = document.getElementById("science-marks");
const commerceMarks      = document.getElementById("commerce-marks");
const artsMarks          = document.getElementById("arts-marks");

const stressSlider       = document.getElementById("stress_tolerance");
const stressVal          = document.getElementById("stress_val");
const exposureSlider     = document.getElementById("public_exposure");
const exposureVal        = document.getElementById("exposure_val");
const riskSlider         = document.getElementById("risk_tolerance");
const riskVal            = document.getElementById("risk_val");
const familySlider       = document.getElementById("family_support");
const familyVal          = document.getElementById("family_val");

const careerForm         = document.getElementById("careerForm");
const submitBtn          = document.getElementById("submitBtn");

const loadingOverlay     = document.getElementById("loadingOverlay");
const resultPanel        = document.getElementById("resultPanel");
const resultBadge        = document.getElementById("resultBadge");
const resultTitle        = document.getElementById("resultTitle");
const confidenceFill     = document.getElementById("confidenceFill");
const confidencePct      = document.getElementById("confidencePct");
const resetBtn           = document.getElementById("resetBtn");

const errorBanner        = document.getElementById("errorBanner");
const errorMsg           = document.getElementById("errorMsg");
const errorClose         = document.getElementById("errorClose");

// ─── Stream Change Handler ─────────────────────────────────────────────────────
streamSelect.addEventListener("change", () => {
  const val = parseInt(streamSelect.value);

  // Show step-marks
  stepMarks.classList.remove("hidden");

  // Hide all mark groups first
  scienceMarks.classList.add("hidden");
  commerceMarks.classList.add("hidden");
  artsMarks.classList.add("hidden");

  // Clear all marks
  clearAllMarks();

  if (val === 0) scienceMarks.classList.remove("hidden");
  else if (val === 1) commerceMarks.classList.remove("hidden");
  else if (val === 2) artsMarks.classList.remove("hidden");

  // Reveal next steps progressively
  revealWithDelay(stepPersonality, 150);
  revealWithDelay(stepPassion, 280);
  revealWithDelay(stepSubmit, 400);
});

function revealWithDelay(el, delayMs) {
  setTimeout(() => el.classList.remove("hidden"), delayMs);
}

function clearAllMarks() {
  const inputs = document.querySelectorAll(".marks-group input[type='number']");
  inputs.forEach(inp => inp.value = "");
}

// ─── Slider Live Value Display ─────────────────────────────────────────────────
function bindSlider(slider, display) {
  display.textContent = slider.value;
  slider.addEventListener("input", () => { display.textContent = slider.value; });
}

bindSlider(stressSlider, stressVal);
bindSlider(exposureSlider, exposureVal);
bindSlider(riskSlider, riskVal);
bindSlider(familySlider, familyVal);

// ─── Collect Form Data ─────────────────────────────────────────────────────────
function collectFormData() {
  const stream = parseInt(streamSelect.value);

  // Marks: start all at 0, then fill based on stream
  let math = 0, physics = 0, chemistry = 0, biology = 0, language = 0;
  let accountancy = 0, business = 0, economics = 0;
  let history = 0, political_science = 0, geography = 0, sociology = 0, psychology = 0;

  if (stream === 0) {
    math       = safeInt("math_marks");
    physics    = safeInt("physics_marks");
    chemistry  = safeInt("chemistry_marks");
    biology    = safeInt("biology_marks");
    language   = safeInt("language_marks_sci");
  } else if (stream === 1) {
    accountancy = safeInt("accountancy_marks");
    business    = safeInt("business_marks");
    economics   = safeInt("economics_marks");
    math        = safeInt("math_marks_com");
    language    = safeInt("language_marks_com");
  } else if (stream === 2) {
    history            = safeInt("history_marks");
    political_science  = safeInt("political_science_marks");
    geography          = safeInt("geography_marks");
    sociology          = safeInt("sociology_marks");
    psychology         = safeInt("psychology_marks");
    language           = safeInt("language_marks_arts");
  }

  return {
    stream,
    math_marks:              math,
    physics_marks:           physics,
    chemistry_marks:         chemistry,
    biology_marks:           biology,
    language_marks:          language,
    accountancy_marks:       accountancy,
    business_marks:          business,
    economics_marks:         economics,
    history_marks:           history,
    political_science_marks: political_science,
    geography_marks:         geography,
    sociology_marks:         sociology,
    psychology_marks:        psychology,
    personality:   parseInt(document.getElementById("personality").value),
    stress_tolerance: parseInt(stressSlider.value),
    strength:      parseInt(document.getElementById("strength").value),
    talent_area:   parseInt(document.getElementById("talent_area").value),
    experience:    parseInt(document.getElementById("experience").value),
    consistency:   parseInt(document.getElementById("consistency").value),
    training_type: parseInt(document.getElementById("training_type").value),
    performance_level: parseInt(document.getElementById("performance_level").value),
    public_exposure: parseInt(exposureSlider.value),
    risk_tolerance:  parseInt(riskSlider.value),
    family_support:  parseInt(familySlider.value),
  };
}

function safeInt(id) {
  const val = parseInt(document.getElementById(id)?.value || "0");
  return isNaN(val) ? 0 : Math.max(0, Math.min(100, val));
}

// ─── Validation ────────────────────────────────────────────────────────────────
function validateForm() {
  const errors = [];

  // Stream
  if (streamSelect.value === "") {
    errors.push("Please select your stream.");
  }

  // Required selects
  const requiredSelects = [
    { id: "personality",       label: "Personality Type" },
    { id: "strength",          label: "Core Strength" },
    { id: "talent_area",       label: "Talent Area" },
    { id: "experience",        label: "Experience" },
    { id: "consistency",       label: "Consistency" },
    { id: "training_type",     label: "Training Type" },
    { id: "performance_level", label: "Performance Level" },
  ];
  for (const { id, label } of requiredSelects) {
    const el = document.getElementById(id);
    if (!el || el.value === "") errors.push(`Please select ${label}.`);
  }

  return errors;
}

// ─── Form Submit ───────────────────────────────────────────────────────────────
careerForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  hideError();

  const validationErrors = validateForm();
  if (validationErrors.length > 0) {
    showError(validationErrors[0]);
    return;
  }

  const payload = collectFormData();

  // Show loading
  loadingOverlay.classList.remove("hidden");
  submitBtn.disabled = true;

  try {
    const resp = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!resp.ok) {
      let detail = `Server error (${resp.status})`;
      try {
        const err = await resp.json();
        detail = err.detail || err.error || detail;
      } catch {}
      throw new Error(detail);
    }

    const data = await resp.json();
    showResult(data);

  } catch (err) {
    showError(
      err.message.includes("Failed to fetch")
        ? "Cannot connect to the backend. Make sure FastAPI is running on port 8000."
        : err.message
    );
  } finally {
    loadingOverlay.classList.add("hidden");
    submitBtn.disabled = false;
  }
});

// ─── Result Display ────────────────────────────────────────────────────────────
function showResult(data) {
  const domain  = data.predicted_domain;
  const pct     = data.confidence; // already 0–100
  const meta    = DOMAIN_META[domain] || { icon: "◈", color: "#c8a96e", sub: "" };

  // Update badge / title
  resultBadge.textContent = meta.icon;
  resultBadge.style.color = meta.color;
  resultTitle.textContent = domain;
  resultTitle.style.color = meta.color;

  // Animate confidence bar (defer slightly for animation)
  confidenceFill.style.background = meta.color;
  confidenceFill.style.width = "0%";
  confidencePct.textContent = "";

  resultPanel.classList.remove("hidden");
  resultPanel.scrollIntoView({ behavior: "smooth", block: "center" });

  setTimeout(() => {
    confidenceFill.style.width = `${pct}%`;
    confidencePct.textContent = `${pct.toFixed(1)}%`;
  }, 100);

  // ── Render job role chips ────────────────────────────────────────────────────
  const chipsContainer = document.getElementById("jobRolesChips");
  chipsContainer.innerHTML = "";
  if (data.job_roles && data.job_roles.length > 0) {
    data.job_roles.forEach((role, i) => {
      const chip = document.createElement("span");
      chip.className = "job-role-chip";
      chip.textContent = role;
      chip.style.setProperty("--chip-color", meta.color);
      // Stagger chip entrance animations
      chip.style.animationDelay = `${0.2 + i * 0.08}s`;
      chipsContainer.appendChild(chip);
    });
    document.getElementById("jobRolesSection").style.display = "";
  } else {
    document.getElementById("jobRolesSection").style.display = "none";
  }

  // Add subtitle if not already present
  let sub = resultPanel.querySelector(".result-sub");
  if (!sub) {
    sub = document.createElement("p");
    sub.className = "result-sub";
    sub.style.cssText = "font-family:'DM Mono',monospace;font-size:11px;letter-spacing:0.08em;color:var(--text-muted);margin-top:-24px;margin-bottom:28px;";
    resultTitle.insertAdjacentElement("afterend", sub);
  }
  sub.textContent = meta.sub;

  // Scroll & hide form
  careerForm.style.opacity = "0.3";
  careerForm.style.pointerEvents = "none";
}

// ─── Reset ─────────────────────────────────────────────────────────────────────
resetBtn.addEventListener("click", () => {
  careerForm.reset();
  careerForm.style.opacity = "";
  careerForm.style.pointerEvents = "";

  resultPanel.classList.add("hidden");
  document.getElementById("jobRolesChips").innerHTML = "";
  stepMarks.classList.add("hidden");
  stepPersonality.classList.add("hidden");
  stepPassion.classList.add("hidden");
  stepSubmit.classList.add("hidden");
  scienceMarks.classList.add("hidden");
  commerceMarks.classList.add("hidden");
  artsMarks.classList.add("hidden");

  // Reset sliders
  stressVal.textContent   = "3";
  exposureVal.textContent = "3";
  riskVal.textContent     = "3";
  familyVal.textContent   = "3";

  window.scrollTo({ top: 0, behavior: "smooth" });
});

// ─── Error Banner ──────────────────────────────────────────────────────────────
function showError(msg) {
  errorMsg.textContent = msg;
  errorBanner.classList.remove("hidden");
}
function hideError() {
  errorBanner.classList.add("hidden");
}
errorClose.addEventListener("click", hideError);

// Auto-dismiss after 6 seconds
const _origShowError = showError;
window.showError = (msg) => {
  _origShowError(msg);
  setTimeout(hideError, 6000);
};
