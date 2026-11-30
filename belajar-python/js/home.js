/* ============================================================
   PyPath - halaman utama: panel strategi + peta pelajaran.
   ============================================================ */

/* ---------------- Peta pelajaran ---------------- */

function renderHome() {
  const lv = levelInfo(progress.xp);

  els.statXp.textContent = progress.xp;
  els.statLevel.textContent = "Lv " + lv.level;
  els.statStreak.textContent = progress.streak;

  els.studyLevel.textContent = "Lv " + lv.level;
  els.studyLessons.textContent = completedLessons() + "/" + totalLessons();
  els.studyStreak.textContent = progress.streak;

  const goalDone = Math.min(progress.todayXp, DAILY_GOAL);
  els.goalValue.textContent = goalDone + " / " + DAILY_GOAL + " XP";
  els.goalFill.style.width = Math.round((goalDone / DAILY_GOAL) * 100) + "%";
  els.studyTitle.textContent = progress.todayXp >= DAILY_GOAL
    ? "Target hari ini tercapai! 🎉"
    : (progress.todayXp > 0 ? "Sedikit lagi!" : "Ayo mulai harimu");

  const reviewable = buildReviewQuestions(REVIEW_SIZE);
  els.studyReview.textContent = reviewable.length;
  els.btnReview.disabled = reviewable.length < 3;
  els.btnReviewHint.textContent = reviewable.length >= 3
    ? reviewable.length + " soal siap · +" + XP_CORRECT + " XP per benar"
    : "selesaikan 1 pelajaran dulu";

  let html = "";
  UNITS.forEach((unit, unitIndex) => {
    const doneCount = unit.lessons.filter((lesson) => progress.completed[lesson.id]).length;
    const isUnitComplete = doneCount === unit.lessons.length;

    html += '<section class="unit" style="--unit-color:' + unit.color +
      ";--unit-dark:" + unit.dark + ";--unit-soft:" + unit.soft + '">';
    html += '<header class="unit-header"><div class="unit-meta">' +
      '<span class="unit-kicker">Unit ' + (unitIndex + 1) + " · " + doneCount + "/" + unit.lessons.length +
      (isUnitComplete ? " ✓" : "") + "</span>" +
      "<h2>" + unit.title + "</h2><p>" + unit.subtitle + "</p></div>" +
      '<div class="unit-icon">' + unit.icon + "</div></header>";
    html += '<div class="unit-path">';

    unit.lessons.forEach((lesson, lessonIndex) => {
      const isDone = Boolean(progress.completed[lesson.id]);
      const unlocked = lessonIndex === 0 || Boolean(progress.completed[unit.lessons[lessonIndex - 1].id]);
      const classes = ["node"];
      if (isDone) classes.push("done");
      if (!unlocked) classes.push("locked");
      if (unlocked && !isDone) classes.push("pulse");

      html += '<div class="node-row"><button class="' + classes.join(" ") +
        '" data-unit="' + unit.id + '" data-lesson="' + lesson.id + '"' +
        (unlocked ? "" : " disabled") +
        ' aria-label="' + lesson.title + '">' +
        '<span class="node-circle">' + (isDone ? "✓" : unlocked ? lesson.icon : "🔒") + "</span>" +
        '<span class="node-label">' + lesson.title + "</span></button></div>";
    });

    html += "</div></section>";
  });

  els.path.innerHTML = html;

  els.path.querySelectorAll(".node:not(.locked)").forEach((node) => {
    node.addEventListener("click", () => startLesson(node.dataset.unit, node.dataset.lesson));
  });
}
