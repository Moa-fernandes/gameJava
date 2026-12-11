window.GameExam = (function () {
  const STORAGE_KEY = "gamejava_exam_state_v1";
  let examData = null;
  let userAnswers = {};
  let completedDate = null;

  function loadSaved() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        userAnswers = parsed.answers || {};
        completedDate = parsed.completedDate || null;
      }
    } catch (e) {
      userAnswers = {};
      completedDate = null;
    }
  }

  function saveState() {
    localStorage.setItem(
      STORAGE_KEY,
      JSON.stringify({
        answers: userAnswers,
        completedDate
      })
    );
  }

  function formatNowBr() {
    const d = new Date();
    const pad = (n) => String(n).padStart(2, "0");
    return `${pad(d.getDate())}/${pad(d.getMonth() + 1)}/${d.getFullYear()} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }

  function computeStats() {
    if (!examData) return { correct: 0, answered: 0, total: 15, points: 0, xp: 0 };
    let correct = 0;
    let answered = 0;
    examData.questions.forEach((q) => {
      const chosen = userAnswers[q.number];
      if (chosen) {
        answered += 1;
        if (chosen === q.correct) correct += 1;
      }
    });
    const points = correct * (examData.points_per_question || 2);
    const xp = correct * (examData.xp_per_question || 20);
    return {
      correct,
      answered,
      total: examData.questions.length,
      points,
      xp
    };
  }

  function updateSidebarStats() {
    if (!examData) return;
    const stats = computeStats();
    const maxXp = stats.total * (examData.xp_per_question || 20);
    const pct = Math.min(100, Math.round((stats.xp / maxXp) * 100));

    let levelTitle = "Nível 1 · Iniciante";
    if (stats.xp >= 260) levelTitle = "Nível 4 · Mestre POO";
    else if (stats.xp >= 180) levelTitle = "Nível 3 · Dev Backend";
    else if (stats.xp >= 80) levelTitle = "Nível 2 · Aprendiz Java";

    document.getElementById("xpLevelBadge").textContent = levelTitle;
    document.getElementById("xpTotalBadge").textContent = `${stats.xp} XP`;
    document.getElementById("xpBarFill").style.width = `${pct}%`;
    document.getElementById("xpProgressText").textContent = `${stats.xp} / ${maxXp} XP · ${stats.correct}/${stats.total} acertos`;

    document.getElementById("examTitleSide").textContent = examData.title;
    document.getElementById("examDateAddedSide").textContent = examData.date_added;
    document.getElementById("examDateDoneSide").textContent = completedDate || "Em andamento / Não concluída";
    document.getElementById("examScoreSide").textContent = `${stats.points} / ${stats.total * 2} pts (${stats.xp} XP)`;

    const datesTop = document.getElementById("examModalDates");
    if (datesTop) {
      datesTop.textContent = `Entrou em: ${examData.date_added} · Feita em: ${completedDate || "Ainda não finalizada"}`;
    }

    const summaryBar = document.getElementById("examSummaryBar");
    if (summaryBar) {
      summaryBar.innerHTML = `<strong>Progresso:</strong> ${stats.answered}/${stats.total} respondidas · <strong>Acertos:</strong> ${stats.correct} (${stats.points} pts / ${stats.xp} XP). Cada questão mostra a <strong>correta</strong>, a <strong>errada</strong> e o <strong>motivo</strong>.`;
    }

    const quickMap = document.getElementById("examQuickMap");
    if (quickMap) {
      quickMap.innerHTML = "";
      examData.questions.forEach((q) => {
        const pill = document.createElement("button");
        pill.type = "button";
        pill.className = "q-pill";
        const chosen = userAnswers[q.number];
        if (chosen) {
          pill.classList.add(chosen === q.correct ? "q-correct" : "q-wrong");
        }
        pill.textContent = `Q${q.number}`;
        pill.addEventListener("click", () => openModal(q.number));
        quickMap.appendChild(pill);
      });
    }
  }

  function renderQuestions() {
    const container = document.getElementById("examQuestionsContainer");
    if (!container || !examData) return;
    container.innerHTML = "";

    examData.questions.forEach((q) => {
      const chosen = userAnswers[q.number];
      const isAnswered = Boolean(chosen);
      const isRight = chosen === q.correct;

      const card = document.createElement("div");
      card.id = `exam_q_${q.number}`;
      card.className = `exam-q-card ${isAnswered ? (isRight ? "answered-ok" : "answered-err") : ""}`;

      const header = document.createElement("div");
      header.className = "exam-q-header";
      header.innerHTML = `<span>${q.topic}</span><span>${q.points} pts (+20 XP)</span>`;
      card.appendChild(header);

      const prompt = document.createElement("pre");
      prompt.className = "exam-q-prompt";
      prompt.textContent = q.prompt;
      card.appendChild(prompt);

      const optsDiv = document.createElement("div");
      optsDiv.className = "exam-options-list";

      q.options.forEach((opt) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "exam-opt-btn";
        if (isAnswered) {
          if (opt.key === q.correct) {
            btn.classList.add("opt-right");
          } else if (opt.key === chosen && chosen !== q.correct) {
            btn.classList.add("opt-wrong");
          }
        }
        btn.textContent = `${opt.key}) ${opt.text}`;
        btn.addEventListener("click", () => {
          userAnswers[q.number] = opt.key;
          const allDone = examData.questions.every((item) => Boolean(userAnswers[item.number]));
          if (allDone && !completedDate) {
            completedDate = formatNowBr();
          } else if (!completedDate) {
            completedDate = `Iniciada em ${formatNowBr()}`;
          }
          if (allDone) {
            completedDate = formatNowBr();
          }
          saveState();
          updateSidebarStats();
          renderQuestions();
        });
        optsDiv.appendChild(btn);
      });

      card.appendChild(optsDiv);

      if (isAnswered) {
        const fb = document.createElement("div");
        fb.className = `exam-feedback ${isRight ? "fb-ok" : "fb-err"}`;
        if (isRight) {
          fb.innerHTML = `<strong>✔ Resposta Correta (${q.correct})! +20 XP</strong><br><strong>Motivo:</strong> ${q.reason}`;
        } else {
          fb.innerHTML = `<strong>✖ Sua resposta (${chosen}) está errada. Alternativa correta: (${q.correct})</strong><br><strong>Motivo:</strong> ${q.reason}`;
        }
        card.appendChild(fb);
      }

      container.appendChild(card);
    });
  }

  function openModal(scrollToQuestion = null) {
    renderQuestions();
    updateSidebarStats();
    document.getElementById("examModalOverlay").classList.remove("hidden");
    if (scrollToQuestion) {
      const target = document.getElementById(`exam_q_${scrollToQuestion}`);
      if (target) target.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }

  function closeModal() {
    document.getElementById("examModalOverlay").classList.add("hidden");
  }

  function resetExam() {
    userAnswers = {};
    completedDate = null;
    saveState();
    updateSidebarStats();
    renderQuestions();
  }

  function init(data) {
    examData = data;
    loadSaved();
    updateSidebarStats();

    document.getElementById("btnOpenExamModal").addEventListener("click", () => openModal());
    document.getElementById("btnRightMenu").addEventListener("click", () => openModal());
    document.getElementById("btnCloseExamModal").addEventListener("click", closeModal);
    document.getElementById("btnResetExam").addEventListener("click", resetExam);
  }

  return {
    init,
    openModal,
    closeModal
  };
})();