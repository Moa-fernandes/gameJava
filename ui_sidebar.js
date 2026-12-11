window.GameSidebar = (function () {
  function initAccordions() {
    document.querySelectorAll(".accordion-item").forEach((item) => {
      item.classList.remove("open");
      const panel = item.querySelector(".accordion-panel");
      const trigger = item.querySelector(".accordion-trigger");
      const icon = item.querySelector(".acc-icon");
      if (panel) panel.classList.add("hidden");
      if (trigger) trigger.setAttribute("aria-expanded", "false");
      if (icon) icon.textContent = "▸";
    });

    document.querySelectorAll(".accordion-trigger").forEach((btn) => {
      btn.addEventListener("click", () => {
        const item = btn.closest(".accordion-item");
        const panel = item.querySelector(".accordion-panel");
        const icon = btn.querySelector(".acc-icon");
        const willOpen = panel.classList.contains("hidden");
        panel.classList.toggle("hidden", !willOpen);
        item.classList.toggle("open", willOpen);
        btn.setAttribute("aria-expanded", willOpen ? "true" : "false");
        if (icon) icon.textContent = willOpen ? "▾" : "▸";
      });
    });

    const modalOverlay = document.getElementById("modalOverlay");
    if (modalOverlay) {
      modalOverlay.addEventListener("click", (e) => {
        if (e.target === modalOverlay) closeModal();
      });
    }

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        closeModal();
        if (window.GameExam && typeof window.GameExam.closeModal === "function") {
          window.GameExam.closeModal();
        }
      }
    });
  }

  function renderGroupActivities(activities, onSelectActivityId) {
    const groups = ["poo_02", "poo_03", "poo_04", "poo_05", "poo_06"];
    groups.forEach((grp) => {
      const container = document.getElementById(`acc_${grp}`);
      if (!container) return;
      container.innerHTML = "";
      activities
        .filter((a) => a.group === grp)
        .forEach((act) => {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "nav-phase";
          btn.dataset.activityId = String(act.id);
          btn.textContent = act.title;
          btn.addEventListener("click", () => onSelectActivityId(act.id));
          container.appendChild(btn);
        });
    });
  }

  function highlightActive(activeId) {
    document.querySelectorAll(".nav-phase").forEach((btn) => {
      btn.classList.toggle("active", Number(btn.dataset.activityId) === activeId);
    });
  }

  function openModal(title, htmlText) {
    const titleEl = document.getElementById("modalTitle");
    const bodyEl = document.getElementById("modalBody");
    const overlayEl = document.getElementById("modalOverlay");
    if (titleEl) titleEl.textContent = title;
    if (bodyEl) bodyEl.innerHTML = htmlText;
    if (overlayEl) overlayEl.classList.remove("hidden");
  }

  function closeModal() {
    const overlayEl = document.getElementById("modalOverlay");
    if (overlayEl) overlayEl.classList.add("hidden");
  }

  return {
    initAccordions,
    renderGroupActivities,
    highlightActive,
    openModal,
    closeModal
  };
})();