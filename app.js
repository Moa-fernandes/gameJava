let activities = [];
let aboutMap = {};
let currentIndex = 0;
let loadedSnippets = [];
let stepPointer = 0;

const el = {
  appShell: document.getElementById("appShell"),
  btnToggleSidebar: document.getElementById("btnToggleSidebar"),
  btnToggleRightSidebar: document.getElementById("btnToggleRightSidebar"),
  phaseTitle: document.getElementById("phaseTitle"),
  goalText: document.getElementById("goalText"),
  goalVisual: document.getElementById("goalVisual"),
  stageVisual: document.getElementById("stageVisual"),
  consoleOutput: document.getElementById("consoleOutput"),
  inputsField: document.getElementById("inputsField"),
  statusBadge: document.getElementById("statusBadge"),
  toolboxGrid: document.getElementById("toolboxGrid"),
  slotsContainer: document.getElementById("slotsContainer"),
  codeEditor: document.getElementById("codeEditor"),
  btnPlay: document.getElementById("btnPlay"),
  btnStep: document.getElementById("btnStep"),
  btnClearSlots: document.getElementById("btnClearSlots"),
  btnPrevPhase: document.getElementById("btnPrevPhase"),
  btnNextPhase: document.getElementById("btnNextPhase"),
  btnCurrentAbout: document.getElementById("btnCurrentAbout"),
  btnHint: document.getElementById("btnHint"),
  btnMenu: document.getElementById("btnMenu"),
  btnCloseModal: document.getElementById("btnCloseModal"),
  footerAuthor: document.getElementById("footerAuthor"),
  footerCopyright: document.getElementById("footerCopyright")
};

function currentActivity() {
  return activities[currentIndex];
}

function selectActivityById(id) {
  const idx = activities.findIndex((a) => a.id === Number(id));
  if (idx >= 0) loadActivity(idx);
}

function openAbout(key) {
  const info = aboutMap[key];
  if (info) {
    window.GameSidebar.openModal(info.title, info.html);
  }
}

function renderGoalVisual(act) {
  el.goalVisual.innerHTML = "";
  (act.expected_lines || []).slice(0, 6).forEach((line, i) => {
    const chip = document.createElement("span");
    const cls = i % 3 === 0 ? "chip-blue" : i % 3 === 1 ? "chip-red" : "chip-green";
    chip.className = `block-chip ${cls}`;
    chip.textContent = line;
    el.goalVisual.appendChild(chip);
  });
}

function syncEditorFromSlots() {
  el.codeEditor.value = loadedSnippets.map((s) => s.code).join("\n\n");
  renderSlots();
}

function renderSlots() {
  const act = currentActivity();
  el.slotsContainer.innerHTML = "";
  for (let i = 0; i < act.snippets.length; i++) {
    const slot = document.createElement("div");
    const snip = loadedSnippets[i];
    slot.className = `slot-box ${snip ? "filled" : ""}`;
    slot.textContent = snip ? snip.label : `SLOT ${i + 1}`;
    el.slotsContainer.appendChild(slot);
  }
}

function renderToolbox() {
  const act = currentActivity();
  el.toolboxGrid.innerHTML = "";
  act.snippets.forEach((snip) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "snippet-btn";
    if (loadedSnippets.some((x) => x.id === snip.id)) {
      btn.classList.add("loaded");
    }
    btn.textContent = `+ ${snip.label}`;
    btn.addEventListener("click", () => {
      loadedSnippets.push(snip);
      renderToolbox();
      syncEditorFromSlots();
    });
    el.toolboxGrid.appendChild(btn);
  });
}

function loadActivity(idx) {
  currentIndex = (idx + activities.length) % activities.length;
  const act = currentActivity();
  loadedSnippets = [];
  stepPointer = 0;

  el.phaseTitle.textContent = act.title;
  el.goalText.textContent = act.goal;
  el.inputsField.value = act.default_inputs.join("\n");
  el.consoleOutput.textContent = "Clique em + nos trechos da TOOLBOX, use ⏭ STEP ou aperte ▶ para rodar.";
  el.stageVisual.innerHTML = "";
  el.statusBadge.textContent = "AGUARDANDO";
  el.statusBadge.className = "status-badge";

  window.GameSidebar.highlightActive(act.id);
  renderGoalVisual(act);
  renderToolbox();
  syncEditorFromSlots();
}

function renderStageState(data) {
  el.stageVisual.innerHTML = "";
  const chips = data.state?.chips || [];
  chips.forEach((txt, idx) => {
    const chip = document.createElement("span");
    chip.className = `block-chip ${idx % 2 === 0 ? "chip-blue" : "chip-green"}`;
    chip.textContent = txt;
    el.stageVisual.appendChild(chip);
  });
}

async function runCode({ stepMode = false, customCode = null } = {}) {
  const act = currentActivity();
  const code = customCode !== null ? customCode : el.codeEditor.value;
  const inputs = el.inputsField.value.split(/\r?\n/).map((s) => s.trim());

  const res = await fetch("/api/run", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      activity_id: act.id,
      code,
      inputs,
      step_mode: stepMode
    })
  });
  const data = await res.json();

  const outText = (data.outputs || []).join("\n");
  const stepText = data.steps && data.steps.length ? `\n\n[Passos]\n- ${data.steps.join("\n- ")}` : "";
  const engText = data.engine_info ? `\n\n[${data.engine_info}]` : "";
  el.consoleOutput.textContent = (outText || "(Sem saída ainda)") + stepText + engText;

  renderStageState(data);

  if (stepMode) {
    el.statusBadge.textContent = `STEP ${stepPointer}/${act.snippets.length}`;
    el.statusBadge.className = "status-badge step";
  } else if (data.passed) {
    el.statusBadge.textContent = "FASE CONCLUÍDA";
    el.statusBadge.className = "status-badge ok";
  } else {
    el.statusBadge.textContent = "AJUSTAR CÓDIGO";
    el.statusBadge.className = "status-badge fail";
  }
}

async function stepNextSnippet() {
  const act = currentActivity();
  if (stepPointer < act.snippets.length) {
    const nextSnip = act.snippets[stepPointer];
    loadedSnippets.push(nextSnip);
    stepPointer += 1;
    renderToolbox();
    syncEditorFromSlots();
    await runCode({ stepMode: true, customCode: el.codeEditor.value });
  } else {
    await runCode({ stepMode: false, customCode: el.codeEditor.value });
  }
}

document.querySelectorAll(".nav-phase[data-activity-id]").forEach((btn) => {
  btn.addEventListener("click", () => selectActivityById(btn.dataset.activityId));
});

document.querySelectorAll(".nav-about[data-about-key]").forEach((btn) => {
  btn.addEventListener("click", () => openAbout(btn.dataset.aboutKey));
});

el.btnToggleSidebar.addEventListener("click", () => el.appShell.classList.toggle("left-collapsed"));
el.btnMenu.addEventListener("click", () => el.appShell.classList.toggle("left-collapsed"));
el.btnToggleRightSidebar.addEventListener("click", () => el.appShell.classList.toggle("right-collapsed"));
el.btnCurrentAbout.addEventListener("click", () => openAbout(currentActivity().about_key));
el.btnPlay.addEventListener("click", () => runCode({ stepMode: false }));
el.btnStep.addEventListener("click", () => stepNextSnippet());
el.btnClearSlots.addEventListener("click", () => {
  loadedSnippets = [];
  stepPointer = 0;
  el.codeEditor.value = "";
  renderToolbox();
  renderSlots();
  el.statusBadge.textContent = "AGUARDANDO";
  el.statusBadge.className = "status-badge";
});
el.btnPrevPhase.addEventListener("click", () => loadActivity(currentIndex - 1));
el.btnNextPhase.addEventListener("click", () => loadActivity(currentIndex + 1));
el.btnHint.addEventListener("click", () => window.GameSidebar.openModal("Dica da Atividade", currentActivity().hint));
el.btnCloseModal.addEventListener("click", () => window.GameSidebar.closeModal());

(async function init() {
  window.GameSidebar.initAccordions();
  const resp = await fetch("/api/activities");
  const payload = await resp.json();
  activities = payload.activities || [];
  aboutMap = payload.about || {};
  if (payload.author) {
    el.footerAuthor.textContent = payload.author.student_line;
    el.footerCopyright.textContent = payload.author.copyright;
  }
  if (payload.exam && window.GameExam) {
    window.GameExam.init(payload.exam);
  }
  window.GameSidebar.renderGroupActivities(activities, selectActivityById);
  loadActivity(0);
})();