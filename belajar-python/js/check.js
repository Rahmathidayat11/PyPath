/* ============================================================
   PyPath - pemeriksaan jawaban, umpan balik, dan layar hasil.
   ============================================================ */

/* Prediksi output (code tracing): pilihan ganda dengan tampilan khusus. */
function renderPredict(question) {
  renderChoice(question);
}

/* Temukan bug: pilihan ganda dengan tampilan khusus. */
function renderDebug(question) {
  renderChoice(question);
}

/* Isi bagian kosong pada kode: satu input per gap (__1__, __2__, ...). */
function renderBlank(question) {
  const hint = document.createElement("p");
  hint.className = "order-hint";
  hint.textContent = "Isi tiap kotak kosong.";
  els.qBody.appendChild(hint);

  session.blankInputs = [];
  const gaps = question.blanks; // mis. ["range", ":"]

  gaps.forEach((gap, gapIndex) => {
    const row = document.createElement("div");
    row.className = "blank-row";

    const label = document.createElement("span");
    label.className = "blank-label";
    label.textContent = "Kotak " + (gapIndex + 1);

    const input = document.createElement("input");
    input.type = "text";
    input.className = "answer-input blank-input";
    input.autocomplete = "off";
    input.autocapitalize = "off";
    input.spellcheck = false;
    input.placeholder = "__" + (gapIndex + 1) + "__";

    input.addEventListener("input", () => {
      if (session.checked) return;
      session.blankInputs[gapIndex] = input.value;
      els.btnCheck.disabled = session.blankInputs.some((value) => !value || !value.trim().length);
    });

    row.appendChild(label);
    row.appendChild(input);
    els.qBody.appendChild(row);
    session.blankInputs[gapIndex] = "";
  });

  setTimeout(() => {
    if (session.blankInputs[0] !== undefined) {
      const first = els.qBody.querySelector(".blank-input");
      if (first) first.focus();
    }
  }, 60);
}

/* ---------------- Pemeriksaan jawaban ---------------- */

function correctAnswerText(question) {
  if (question.type === "choice" || question.type === "predict" || question.type === "debug") {
    return question.options[question.answer];
  }
  if (question.type === "input") return question.answers[0];
  if (question.type === "blank") return question.blanks.join(", ");
  if (question.type === "truefalse") return question.answer ? "Benar" : "Salah";
  if (question.type === "match") {
    return question.pairs.map((pair) => pair.left + " → " + pair.right).join(", ");
  }
  return question.answer.join(" ");
}

function checkAnswer() {
  if (session.checked) return;
  const question = currentQuestion();
  let isCorrect = false;

  if (question.type === "choice" || question.type === "predict" || question.type === "debug") {
    isCorrect = session.answer === question.answer;
    els.qBody.querySelectorAll(".option").forEach((option) => {
      const index = Number(option.dataset.index);
      option.classList.add("disabled");
      if (index === question.answer) option.classList.add("correct");
      else if (index === session.answer) option.classList.add("wrong");
      else option.classList.add("dim");
      option.classList.remove("selected");
    });
  } else if (question.type === "input") {
    const value = normalize(session.answer || "");
    isCorrect = question.answers.some((accepted) => normalize(accepted) === value);
    session.inputEl.classList.add(isCorrect ? "correct" : "wrong");
    session.inputEl.readOnly = true;
  } else if (question.type === "truefalse") {
    isCorrect = session.answer === question.answer;
    els.qBody.querySelectorAll(".tf-btn").forEach((button) => {
      const value = button.classList.contains("tf-true");
      const isAnswer = value === question.answer;
      const isPicked = session.answer === value;
      button.classList.add("disabled");
      button.classList.remove("selected");
      if (isAnswer) button.classList.add("correct");
      else if (isPicked) button.classList.add("wrong");
      else button.classList.add("dim");
    });
  } else if (question.type === "blank") {
    isCorrect = question.blanks.every((blank, index) =>
      normalize(session.blankInputs[index] || "") === normalize(blank));
    els.qBody.querySelectorAll(".blank-input").forEach((input, index) => {
      input.readOnly = true;
      input.classList.add(
        normalize(session.blankInputs[index] || "") === normalize(question.blanks[index]) ? "correct" : "wrong");
    });
  } else if (question.type === "match") {
    const keys = Object.keys(session.pairMap || {});
    isCorrect = keys.length === question.pairs.length &&
      keys.every((leftId) => Number(session.pairMap[leftId]) === Number(leftId));
    session.answerZone.querySelectorAll(".token").forEach((token) => token.classList.add("disabled"));
    session.answerZone.querySelectorAll(".match-slot").forEach((slot) => slot.classList.add("disabled"));
    if (isCorrect) session.answerZone.classList.add("correct");
    else session.answerZone.classList.add("wrong");
  } else {
    const built = session.picked.map((token) => token.text).join(" ");
    isCorrect = normalize(built) === normalize(question.answer.join(" "));
    session.answerZone.classList.add(isCorrect ? "correct" : "wrong");
    session.answerZone.querySelectorAll(".token").forEach((token) => token.classList.add("disabled"));
    els.qBody.querySelectorAll(".order-pool .token").forEach((token) => token.classList.add("disabled"));
  }

  session.checked = true;

  if (isCorrect) {
    session.correct += 1;
    session.xp += XP_CORRECT;
    progress.xp += XP_CORRECT;
    progress.todayXp += XP_CORRECT;
    saveProgress();
    playCorrect();
    showFeedback(true, "Tepat sekali!  +" + XP_CORRECT + " XP", question.explain);
  } else {
    session.hearts -= 1;
    playWrong();
    // Pengulangan terkontrol: soal yang salah dibawa ke ujung sesi agar diulang.
    if (!session.retried[question._key]) {
      session.retried[question._key] = true;
      session.questions.push(question);
    }
    showFeedback(false, "Belum tepat", question.explain + " Jawaban benar: " + correctAnswerText(question) + ".");
  }

  els.btnCheck.classList.add("hidden");
  els.btnNext.classList.remove("hidden");
  els.btnNext.textContent = session.hearts <= 0 ? "Selesai" : "Lanjut";
  els.btnNext.focus();
  updateLessonChrome();
}

function showFeedback(good, title, explain) {
  els.feedback.className = "feedback " + (good ? "good" : "bad");
  els.feedbackIcon.textContent = good ? "✓" : "✕";
  els.fbTitle.textContent = title;
  els.fbExplain.textContent = explain;
}

function triggerNext() {
  if (!session.checked) {
    if (!els.btnCheck.disabled) checkAnswer();
    return;
  }

  if (session.hearts <= 0) {
    showFail();
    return;
  }

  session.index += 1;
  if (session.index >= session.questions.length) finishLesson();
  else renderQuestion();
}

function finishLesson() {
  const isFirstTime = session.mode === "lesson" && !progress.completed[session.lessonId];
  const bonus = isFirstTime ? XP_BONUS_FIRST : XP_BONUS_REPEAT;
  session.xp += bonus;
  progress.xp += bonus;
  progress.todayXp += bonus;

  if (session.mode === "lesson") {
    const accuracy = Math.round((session.correct / session.total) * 100);
    const previous = progress.completed[session.lessonId];
    progress.completed[session.lessonId] = {
      best: Math.max(accuracy, previous ? previous.best : 0),
      date: Date.now()
    };
  }
  saveProgress();

  const accuracy = Math.round((session.correct / session.total) * 100);
  const lv = levelInfo(progress.xp);

  els.doneTitle.textContent = PRAISE[Math.floor(Math.random() * PRAISE.length)];
  els.doneSub.textContent = session.mode === "review"
    ? "Latihan ulang selesai."
    : (isFirstTime ? "Pelajaran baru terbuka di peta." : "Pengulangan menambah XP.");
  els.doneXp.textContent = "+" + session.xp + " XP";
  els.doneAcc.textContent = accuracy + "%";
  els.doneHearts.textContent = String(session.hearts);
  els.doneHearts.parentElement.style.color = session.hearts > 0 ? "" : "#ff4b4b";
  els.doneLevel.textContent = "Lv " + lv.level + " · sisa " + lv.rest + " XP ke Lv " + (lv.level + 1);

  showScreen("done");
}

function showFail() {
  els.modalFail.classList.remove("hidden");
}

function openQuitModal() {
  els.confirmTitle.textContent = "Keluar dari pelajaran?";
  els.confirmText.textContent = "Progres pelajaran ini tidak disimpan.";
  els.btnQuitYes.textContent = "Ya, keluar";
  delete els.modalQuit.dataset.mode;
  els.modalQuit.classList.remove("hidden");
}

function closeQuitModal() {
  els.modalQuit.classList.add("hidden");
}
