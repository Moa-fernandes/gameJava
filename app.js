let activities = [];
let aboutMap = {};
let currentIndex = 0;
let loadedSnippets = [];
let stepPointer = 0;
let lastDetectedArraySize = null;

const el = {
  appShell: document.getElementById("appShell"),
  btnToggleSidebar: document.getElementById("btnToggleSidebar"),
  btnToggleRightSidebar: document.getElementById("btnToggleRightSidebar"),
  phaseTitle: document.getElementById("phaseTitle"),
  goalText: document.getElementById("goalText"),
  goalVisual: document.getElementById("goalVisual"),
  stageVisual: document.getElementById("stageVisual"),
  consoleOutput: document.getElementById("consoleOutput"),
  btnClearConsole: document.getElementById("btnClearConsole"),
  inputsField: document.getElementById("inputsField"),
  statusBadge: document.getElementById("statusBadge"),
  toolboxGrid: document.getElementById("toolboxGrid"),
  slotsContainer: document.getElementById("slotsContainer"),
  lineNumbers: document.getElementById("lineNumbers"),
  codeEditor: document.getElementById("codeEditor"),
  cursorPosStatus: document.getElementById("cursorPosStatus"),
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

function updateCursorStatus() {
  if (!el.cursorPosStatus || !el.codeEditor) return;
  const pos = el.codeEditor.selectionStart || 0;
  const before = el.codeEditor.value.slice(0, pos);
  const lines = before.split(/\r?\n/);
  const ln = lines.length;
  const col = lines[lines.length - 1].length + 1;
  el.cursorPosStatus.textContent = `Ln ${ln}, Col ${col}`;
}

function updateLineNumbers() {
  if (!el.lineNumbers || !el.codeEditor) return;
  const totalLines = Math.max(1, el.codeEditor.value.split(/\r?\n/).length);
  const nums = [];
  for (let i = 1; i <= totalLines; i++) nums.push(String(i));
  el.lineNumbers.textContent = nums.join("\n");
  el.lineNumbers.scrollTop = el.codeEditor.scrollTop;
  updateCursorStatus();
}

function syncInputsWithCodeArraySize() {
  const match = el.codeEditor.value.match(/new\s+double\s*\[\s*(\d+)\s*\]/);
  if (!match) return;
  const newSize = Number(match[1]);
  if (!Number.isFinite(newSize) || newSize < 1 || newSize > 50) return;
  if (lastDetectedArraySize !== null && newSize !== lastDetectedArraySize) {
    const lines = el.inputsField.value
      .split(/\r?\n/)
      .map((s) => s.trim())
      .filter((s) => s !== "");
    while (lines.length < newSize) {
      lines.push("0,0");
    }
    if (lines.length > newSize) {
      lines.length = newSize;
    }
    el.inputsField.value = lines.join("\n");
  }
  lastDetectedArraySize = newSize;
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
  const m = el.codeEditor.value.match(/new\s+double\s*\[\s*(\d+)\s*\]/);
  lastDetectedArraySize = m ? Number(m[1]) : null;
  updateLineNumbers();
  renderSlots();
}

function renderSlots() {
  const act = currentActivity();
  el.slotsContainer.innerHTML = "";
  const isManual = loadedSnippets.length === 0 && el.codeEditor.value.trim().length > 0;
  for (let i = 0; i < act.snippets.length; i++) {
    const slot = document.createElement("div");
    const snip = loadedSnippets[i];
    if (snip) {
      slot.className = "slot-box filled";
      slot.textContent = snip.label;
    } else if (isManual && i === 0) {
      slot.className = "slot-box filled";
      slot.textContent = "CUSTOM CODE";
    } else {
      slot.className = "slot-box";
      slot.textContent = `SLOT ${i + 1}`;
    }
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
      stepPointer = Math.min(act.snippets.length, loadedSnippets.length);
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
  lastDetectedArraySize = null;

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
      step_mode: stepMode,
      step_index: stepPointer
    })
  });
  const data = await res.json();

  const outText = (data.outputs || []).join("\n");
  const stepText = data.steps && data.steps.length ? `\n\n[Passos]\n- ${data.steps.join("\n- ")}` : "";
  const engText = data.engine_info ? `\n\n[${data.engine_info}]` : "";
  el.consoleOutput.textContent = (outText || "(Sem saída neste passo)") + stepText + engText;

  renderStageState(data);

  if (stepMode) {
    el.statusBadge.textContent = `STEP ${stepPointer}/${act.snippets.length}`;
    el.statusBadge.className = "status-badge step";
  } else if (data.passed) {
    el.statusBadge.textContent = "FASE CONCLUÍDA (+10 XP)";
    el.statusBadge.className = "status-badge ok";
    if (window.GameExam && typeof window.GameExam.registerPhaseCompleted === "function") {
      window.GameExam.registerPhaseCompleted(act.id);
    }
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

el.codeEditor.addEventListener("input", () => {
  updateLineNumbers();
  syncInputsWithCodeArraySize();
  renderSlots();
});

el.codeEditor.addEventListener("click", updateCursorStatus);
el.codeEditor.addEventListener("keyup", updateCursorStatus);
el.codeEditor.addEventListener("scroll", () => {
  el.lineNumbers.scrollTop = el.codeEditor.scrollTop;
});

el.codeEditor.addEventListener("keydown", (e) => {
  if (e.key === "Tab") {
    e.preventDefault();
    const start = el.codeEditor.selectionStart;
    const end = el.codeEditor.selectionEnd;
    el.codeEditor.value =
      el.codeEditor.value.substring(0, start) + "    " + el.codeEditor.value.substring(end);
    el.codeEditor.selectionStart = el.codeEditor.selectionEnd = start + 4;
    updateLineNumbers();
    syncInputsWithCodeArraySize();
  } else if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
    e.preventDefault();
    runCode({ stepMode: false });
  }
});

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
  lastDetectedArraySize = null;
  el.codeEditor.value = "";
  updateLineNumbers();
  renderToolbox();
  renderSlots();
  el.statusBadge.textContent = "AGUARDANDO";
  el.statusBadge.className = "status-badge";
});

if (el.btnClearConsole) {
  el.btnClearConsole.addEventListener("click", () => {
    el.consoleOutput.textContent = "Console limpo. Clique em ⏭ STEP ou ▶ para executar.";
    el.stageVisual.innerHTML = "";
    el.statusBadge.textContent = "AGUARDANDO";
    el.statusBadge.className = "status-badge";
  });
}

el.btnPrevPhase.addEventListener("click", () => loadActivity(currentIndex - 1));
el.btnNextPhase.addEventListener("click", () => loadActivity(currentIndex + 1));
el.btnHint.addEventListener("click", () => window.GameSidebar.openModal("Dica da Atividade", currentActivity().hint));
el.btnCloseModal.addEventListener("click", () => window.GameSidebar.closeModal());

(async function init() {
  window.GameSidebar.initAccordions();
  updateLineNumbers();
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