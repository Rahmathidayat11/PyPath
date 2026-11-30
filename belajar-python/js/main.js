/* ============================================================
   PyPath - pemasangan awal: elemen DOM, event, dan init.
   ============================================================ */

/* ---------------- Pemasangan awal ---------------- */

function cacheElements() {
  els["screen-home"] = document.getElementById("screen-home");
  els["screen-guide"] = document.getElementById("screen-guide");
  els["screen-lesson"] = document.getElementById("screen-lesson");
  els["screen-done"] = document.getElementById("screen-done");

  els.statXp = document.getElementById("stat-xp");
  els.statLevel = document.getElementById("stat-level");
  els.statStreak = document.getElementById("stat-streak");
  els.studyLevel = document.getElementById("study-level");
  els.studyTitle = document.getElementById("study-title");
  els.studyLessons = document.getElementById("study-lessons");
  els.studyReview = document.getElementById("study-review");
  els.studyStreak = document.getElementById("study-streak");
  els.goalValue = document.getElementById("goal-value");
  els.goalFill = document.getElementById("goal-fill");
  els.btnReview = document.getElementById("btn-review");
  els.btnReviewHint = document.getElementById("btn-review-hint");
  els.path = document.getElementById("path");
  els.guideKicker = document.getElementById("guide-kicker");
  els.guideTitle = document.getElementById("guide-title");
  els.guideText = document.getElementById("guide-text");
  els.guideCode = document.getElementById("guide-code");
  els.guideCount = document.getElementById("guide-count");
  els.guidePhase = document.getElementById("guide-phase");
  els.guideProgress = document.getElementById("guide-progress");
  els.btnGuideNext = document.getElementById("btn-guide-next");
  els.btnGuideSkip = document.getElementById("btn-guide-skip");
  els.btnGuideQuit = document.getElementById("btn-guide-quit");
  els.lessonProgress = document.getElementById("lesson-progress");
  els.lessonHearts = document.getElementById("lesson-hearts");
  els.qKicker = document.getElementById("q-kicker");
  els.qPrompt = document.getElementById("q-prompt");
  els.qCode = document.getElementById("q-code");
  els.qBody = document.getElementById("q-body");
  els.feedback = document.getElementById("feedback");
  els.feedbackIcon = document.getElementById("fb-icon");
  els.fbTitle = document.getElementById("fb-title");
  els.fbExplain = document.getElementById("fb-explain");
  els.btnCheck = document.getElementById("btn-check");
  els.btnNext = document.getElementById("btn-next");
  els.btnQuit = document.getElementById("btn-quit");
  els.btnReset = document.getElementById("btn-reset");
  els.modalFail = document.getElementById("modal-fail");
  els.btnRetry = document.getElementById("btn-retry");
  els.btnFailHome = document.getElementById("btn-fail-home");
  els.modalQuit = document.getElementById("modal-quit");
  els.confirmTitle = document.getElementById("confirm-title");
  els.confirmText = document.getElementById("confirm-text");
  els.btnQuitYes = document.getElementById("btn-quit-yes");
  els.btnQuitNo = document.getElementById("btn-quit-no");
  els.btnDoneContinue = document.getElementById("btn-done-continue");
  els.doneTitle = document.getElementById("done-title");
  els.doneSub = document.getElementById("done-sub");
  els.doneXp = document.getElementById("done-xp");
  els.doneAcc = document.getElementById("done-acc");
  els.doneHearts = document.getElementById("done-hearts");
  els.doneLevel = document.getElementById("done-level");
}

function bindEvents() {
  els.btnCheck.addEventListener("click", checkAnswer);
  els.btnNext.addEventListener("click", triggerNext);
  els.btnReview.addEventListener("click", startReview);
  els.btnGuideNext.addEventListener("click", guideNext);
  els.btnGuideSkip.addEventListener("click", beginQuestions);

  els.btnGuideQuit.addEventListener("click", openQuitModal);
  els.btnQuit.addEventListener("click", openQuitModal);

  els.btnQuitNo.addEventListener("click", closeQuitModal);
  els.btnQuitYes.addEventListener("click", () => {
    const isReset = els.modalQuit.dataset.mode === "reset";
    els.modalQuit.classList.add("hidden");
    if (isReset) {
      progress = blankProgress();
      saveProgress();
      renderHome();
    } else {
      session = null;
      renderHome();
      showScreen("home");
    }
  });

  els.btnReset.addEventListener("click", () => {
    els.confirmTitle.textContent = "Reset semua progres?";
    els.confirmText.textContent = "Semua XP dan progres akan dihapus.";
    els.btnQuitYes.textContent = "Ya, reset";
    els.modalQuit.dataset.mode = "reset";
    els.modalQuit.classList.remove("hidden");
  });

  els.btnDoneContinue.addEventListener("click", () => {
    renderHome();
    showScreen("home");
  });

  els.btnRetry.addEventListener("click", () => {
    els.modalFail.classList.add("hidden");
    if (session.mode === "review") startReview();
    else startLesson(session.unitId, session.lessonId);
  });

  els.btnFailHome.addEventListener("click", () => {
    els.modalFail.classList.add("hidden");
    renderHome();
    showScreen("home");
  });
}

function init() {
  progress = loadProgress();
  refreshDaily();
  cacheElements();
  bindEvents();
  renderHome();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", init);
} else {
  init();
}
