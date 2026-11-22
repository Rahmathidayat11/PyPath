/* ============================================================
   PyPath — logika aplikasi: navigasi layar, soal, XP, nyawa
   ============================================================ */

const STORAGE_KEY = "pypath.progress.v1";
const MAX_HEARTS = 3;
const XP_CORRECT = 10;
const XP_BONUS_FIRST = 20;
const XP_BONUS_REPEAT = 5;

const LETTERS = ["A", "B", "C", "D", "E"];
const KICKERS = {
  choice: "Pilihan ganda",
  input: "Isi jawaban",
  order: "Susun kode",
  truefalse: "Benar atau salah",
  match: "Jodohkan pasangan"
};

const PRAISE = [
  "Kerja bagus!",
  "Pelajaran selesai!",
  "Mantap sekali!",
  "Level naik!",
  "Kamu makin lancar!"
];

const els = {};
let progress = loadProgress();
let session = null;

/* ---------------- Penyimpanan progres ---------------- */

function loadProgress() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) {
      const data = JSON.parse(raw);
      return { xp: Number(data.xp) || 0, completed: data.completed || {} };
    }
  } catch (err) {
    /* localStorage bisa diblokir; aplikasi tetap jalan tanpa simpan */
  }
  return { xp: 0, completed: {} };
}

function saveProgress() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
  } catch (err) {
    /* abaikan bila penyimpanan tidak tersedia */
  }
}

function totalLessons() {
  return UNITS.reduce((sum, unit) => sum + unit.lessons.length, 0);
}

function completedLessons() {
  return Object.keys(progress.completed).length;
}

/* ---------------- Utilitas ---------------- */

function shuffle(items) {
  const arr = items.slice();
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

/* Normalisasi jawaban: abaikan besar-kecil huruf, spasi, dan jenis kutip. */
function normalize(text) {
  return String(text)
    .replace(/[\u2018\u2019]/g, "'")
    .replace(/[\u201C\u201D]/g, '"')
    .replace(/'/g, '"')
    .replace(/\s+/g, "")
    .replace(/;+$/, "")
    .toLowerCase();
}

function findUnit(unitId) {
  return UNITS.find((unit) => unit.id === unitId);
}

function findLesson(unit, lessonId) {
  return unit.lessons.find((lesson) => lesson.id === lessonId);
}

function showScreen(name) {
  document.querySelectorAll(".screen").forEach((screen) => screen.classList.remove("active"));
  els["screen-" + name].classList.add("active");
  window.scrollTo(0, 0);
}

/* ---------------- Suara sederhana ---------------- */

let audioCtx = null;

function beep(notes, type) {
  try {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    audioCtx = audioCtx || new Ctx();
    let time = audioCtx.currentTime;
    notes.forEach(([freq, dur]) => {
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type || "sine";
      osc.frequency.value = freq;
      gain.gain.setValueAtTime(0.0001, time);
      gain.gain.exponentialRampToValueAtTime(0.12, time + 0.01);
      gain.gain.exponentialRampToValueAtTime(0.0001, time + dur);
      osc.connect(gain).connect(audioCtx.destination);
      osc.start(time);
      osc.stop(time + dur);
      time += dur;
    });
  } catch (err) {
    /* suara opsional */
  }
}

const playCorrect = () => beep([[880, 0.09], [1174, 0.14]], "sine");
const playWrong = () => beep([[220, 0.16], [165, 0.2]], "square");

/* ---------------- Peta pelajaran ---------------- */

function renderHome() {
  els.statXp.textContent = progress.xp;
  els.statLessons.textContent = completedLessons() + "/" + totalLessons();

  let html = "";
  UNITS.forEach((unit, unitIndex) => {
    const doneCount = unit.lessons.filter((lesson) => progress.completed[lesson.id]).length;
    const isUnitComplete = doneCount === unit.lessons.length;

    html += '<section class="unit" style="--unit-color:' + unit.color +
      ";--unit-dark:" + unit.dark + ";--unit-soft:" + unit.soft + '">';
    html += '<header class="unit-header"><div class="unit-meta">' +
      '<span class="unit-kicker">Unit ' + (unitIndex + 1) + " · " + doneCount + "/" + unit.lessons.length +
      (isUnitComplete ? " selesai ✓" : " selesai") + "</span>" +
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

/* ---------------- Jalannya pelajaran ---------------- */

function startLesson(unitId, lessonId) {
  const unit = findUnit(unitId);
  const lesson = findLesson(unit, lessonId);
  if (!unit || !lesson) return;

  session = {
    unitId: unitId,
    lessonId: lessonId,
    unitColor: unit.color,
    darkColor: unit.dark,
    title: lesson.title,
    questions: shuffle(lesson.questions),
    index: 0,
    hearts: MAX_HEARTS,
    correct: 0,
    xp: 0,
    checked: false,
    answer: null,
    picked: [],
    guide: GUIDES[lessonId] || [],
    guideIndex: 0
  };

  if (session.guide.length > 0) {
    showScreen("guide");
    renderGuide();
  } else {
    beginQuestions();
  }
}

/* ---------------- Layar materi (belajar dulu) ---------------- */

function renderGuide() {
  const slide = session.guide[session.guideIndex];
  const total = session.guide.length;

  els.guideKicker.textContent = session.title + " · Materi " + (session.guideIndex + 1) + " dari " + total;
  els.guideTitle.textContent = slide.title;
  els.guideText.textContent = slide.text;
  els.guideCount.textContent = (session.guideIndex + 1) + "/" + total;
  els.guideProgress.style.width = Math.round(((session.guideIndex + 1) / total) * 100) + "%";

  if (slide.code) {
    els.guideCode.textContent = slide.code;
    els.guideCode.classList.remove("hidden");
  } else {
    els.guideCode.textContent = "";
    els.guideCode.classList.add("hidden");
  }

  const isLast = session.guideIndex === total - 1;
  els.btnGuideNext.textContent = isLast ? "Mulai latihan" : "Lanjut";
  els.btnGuideSkip.classList.toggle("hidden", isLast || total <= 1);

  window.scrollTo(0, 0);
}

function guideNext() {
  if (session.guideIndex < session.guide.length - 1) {
    session.guideIndex += 1;
    renderGuide();
  } else {
    beginQuestions();
  }
}

function beginQuestions() {
  showScreen("lesson");
  renderQuestion();
}


function currentQuestion() {
  return session.questions[session.index];
}

function updateLessonChrome() {
  const total = session.questions.length;
  const filled = session.index + (session.checked ? 1 : 0);
  const ratio = total ? filled / total : 0;
  els.lessonProgress.style.width = Math.round(ratio * 100) + "%";

  let heartsHtml = "";
  for (let i = 0; i < MAX_HEARTS; i++) {
    heartsHtml += '<span class="heart' + (i < session.hearts ? "" : " lost") + '">♥</span>';
  }
  els.lessonHearts.innerHTML = heartsHtml;
}

function renderQuestion() {
  const question = currentQuestion();

  session.checked = false;
  session.answer = null;
  session.picked = [];
  session.pickedPairs = [];
  session.selectedLeft = null;
  session.inputEl = null;
  session.answerZone = null;

  els.qKicker.textContent = "Soal " + (session.index + 1) + " dari " + session.questions.length +
    " · " + KICKERS[question.type];
  els.qPrompt.textContent = question.prompt;

  if (question.code) {
    els.qCode.textContent = question.code;
    els.qCode.classList.remove("hidden");
  } else {
    els.qCode.textContent = "";
    els.qCode.classList.add("hidden");
  }

  els.qBody.innerHTML = "";
  els.feedback.className = "feedback hidden";
  els.btnCheck.classList.remove("hidden");
  els.btnCheck.disabled = true;
  els.btnCheck.textContent = "Cek";
  els.btnNext.classList.add("hidden");

  updateLessonChrome();

  if (question.type === "choice") renderChoice(question);
  else if (question.type === "input") renderInput(question);
  else if (question.type === "truefalse") renderTrueFalse(question);
  else if (question.type === "match") renderMatch(question);
  else renderOrder(question);
}

/* ---------------- Soal benar / salah ---------------- */

function renderTrueFalse(question) {
  const wrap = document.createElement("div");
  wrap.className = "tf-wrap";

  const benar = document.createElement("button");
  benar.type = "button";
  benar.className = "tf-btn tf-true";
  benar.textContent = "✔ Benar";

  const salah = document.createElement("button");
  salah.type = "button";
  salah.className = "tf-btn tf-false";
  salah.textContent = "✘ Salah";

  function pick(value) {
    if (session.checked) return;
    session.answer = value;
    benar.classList.toggle("selected", value === true);
    salah.classList.toggle("selected", value === false);
    els.btnCheck.disabled = false;
  }

  benar.addEventListener("click", () => pick(true));
  salah.addEventListener("click", () => pick(false));

  wrap.appendChild(benar);
  wrap.appendChild(salah);
  els.qBody.appendChild(wrap);
}

/* ---------------- Soal jodohkan pasangan ---------------- */

function renderMatch(question) {
  const hint = document.createElement("p");
  hint.className = "order-hint";
  hint.textContent = "Ketuk satu kartu di kiri, lalu ketuk pasangannya di kanan. Ketuk hasil pasangan untuk membatalkan.";

  const grid = document.createElement("div");
  grid.className = "match-grid";

  const leftCol = document.createElement("div");
  leftCol.className = "match-col";

  const rightCol = document.createElement("div");
  rightCol.className = "match-col";

  // pasangan disusun acak di kedua kolom
  const pairs = question.pairs.map((pair, id) => ({ id: id, left: pair.left, right: pair.right }));
  const lefts = shuffle(pairs);
  const rights = shuffle(pairs);

  session.pairMap = {};        // leftId -> rightId
  session.selectedLeft = null;

  function isUsed(rightId) {
    return Object.keys(session.pairMap).some((leftId) => session.pairMap[leftId] === rightId);
  }

  function findRight(rightId) {
    return rights.find((item) => item.id === rightId);
  }

  function redraw() {
    leftCol.innerHTML = "";
    rightCol.innerHTML = "";

    lefts.forEach((item) => {
      const row = document.createElement("div");
      row.className = "match-row";

      const leftBtn = document.createElement("button");
      leftBtn.type = "button";
      const isSelected = session.selectedLeft === item.id;
      const pairedId = session.pairMap[item.id];
      leftBtn.className = "token match-left" + (isSelected ? " selected" : "") +
        (session.checked ? " disabled" : "");
      leftBtn.textContent = item.left;
      leftBtn.addEventListener("click", () => {
        if (session.checked) return;
        session.selectedLeft = session.selectedLeft === item.id ? null : item.id;
        redraw();
      });

      const slot = document.createElement("button");
      slot.type = "button";
      if (pairedId !== undefined && pairedId !== null) {
        const rightItem = findRight(pairedId);
        slot.className = "match-slot filled" + (session.checked ? " disabled" : "");
        slot.textContent = rightItem.right;
        slot.addEventListener("click", () => {
          if (session.checked) return;
          delete session.pairMap[item.id];
          session.selectedLeft = item.id;
          redraw();
          els.btnCheck.disabled = Object.keys(session.pairMap).length !== question.pairs.length;
        });
      } else {
        slot.className = "match-slot empty";
        slot.textContent = "— pilih —";
        slot.disabled = true;
      }

      row.appendChild(leftBtn);
      row.appendChild(slot);
      leftCol.appendChild(row);
    });

    rights.forEach((item) => {
      if (isUsed(item.id)) return;
      const button = document.createElement("button");
      button.type = "button";
      button.className = "token match-right" + (session.checked ? " disabled" : "");
      button.textContent = item.right;
      button.addEventListener("click", () => {
        if (session.checked) return;
        if (session.selectedLeft === null) return;
        // lepas pasangan lama bila kanan ini sudah dipakai
        Object.keys(session.pairMap).forEach((leftId) => {
          if (session.pairMap[leftId] === item.id) delete session.pairMap[leftId];
        });
        session.pairMap[session.selectedLeft] = item.id;
        session.selectedLeft = null;
        redraw();
        els.btnCheck.disabled = Object.keys(session.pairMap).length !== question.pairs.length;
      });
      rightCol.appendChild(button);
    });

    if (rightCol.children.length === 0) {
      const doneNote = document.createElement("p");
      doneNote.className = "order-hint";
      doneNote.textContent = "Semua kartu kanan sudah terpakai.";
      rightCol.appendChild(doneNote);
    }
  }

  redraw();

  grid.appendChild(leftCol);
  grid.appendChild(rightCol);
  els.qBody.appendChild(hint);
  els.qBody.appendChild(grid);

  session.answerZone = grid;
}

function renderChoice(question) {
  const wrap = document.createElement("div");
  wrap.className = "options";

  question.options.forEach((text, index) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "option";
    button.dataset.index = String(index);

    const letter = document.createElement("span");
    letter.className = "option-letter";
    letter.textContent = LETTERS[index] || String(index + 1);

    const label = document.createElement("span");
    label.textContent = text;

    button.appendChild(letter);
    button.appendChild(label);

    button.addEventListener("click", () => {
      if (session.checked) return;
      session.answer = index;
      wrap.querySelectorAll(".option").forEach((item) => item.classList.remove("selected"));
      button.classList.add("selected");
      els.btnCheck.disabled = false;
    });

    wrap.appendChild(button);
  });

  els.qBody.appendChild(wrap);
}

function renderInput(question) {
  const input = document.createElement("input");
  input.type = "text";
  input.className = "answer-input";
  input.autocomplete = "off";
  input.autocapitalize = "off";
  input.spellcheck = false;
  input.placeholder = question.placeholder || "tulis jawabanmu di sini";

  const hint = document.createElement("p");
  hint.className = "input-hint";
  hint.textContent = "Tidak peka huruf besar/kecil. Spasi tambahan diabaikan.";

  input.addEventListener("input", () => {
    if (session.checked) return;
    session.answer = input.value;
    els.btnCheck.disabled = input.value.trim().length === 0;
  });

  input.addEventListener("keydown", (event) => {
    if (event.key !== "Enter") return;
    event.preventDefault();
    event.stopPropagation();
    if (session.checked) triggerNext();
    else if (!els.btnCheck.disabled) checkAnswer();
  });

  els.qBody.appendChild(input);
  els.qBody.appendChild(hint);
  setTimeout(() => input.focus(), 60);
  session.inputEl = input;
}

function renderOrder(question) {
  const hint = document.createElement("p");
  hint.className = "order-hint";
  hint.textContent = "Ketuk setiap bagian kode sesuai urutan yang benar.";

  const answerZone = document.createElement("div");
  answerZone.className = "order-answer";

  const placeholder = document.createElement("span");
  placeholder.className = "order-placeholder";
  placeholder.textContent = "Hasil susunanmu muncul di sini";
  answerZone.appendChild(placeholder);

  const pool = document.createElement("div");
  pool.className = "order-pool";

  const tokens = question.tokens.map((text, id) => ({ id: id, text: text }));
  const correctOrder = normalize(question.answer.join(" "));

  for (let attempt = 0; attempt < 12; attempt++) {
    const shuffled = shuffle(tokens);
    if (normalize(shuffled.map((token) => token.text).join(" ")) !== correctOrder) {
      tokens.splice(0, tokens.length, ...shuffled);
      break;
    }
  }

  function redraw() {
    answerZone.innerHTML = "";
    pool.innerHTML = "";

    if (session.picked.length === 0) {
      const empty = document.createElement("span");
      empty.className = "order-placeholder";
      empty.textContent = "Hasil susunanmu muncul di sini";
      answerZone.appendChild(empty);
    }

    session.picked.forEach((token, position) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "token in-answer" + (session.checked ? " disabled" : "");
      button.textContent = token.text;
      button.addEventListener("click", () => {
        if (session.checked) return;
        session.picked.splice(position, 1);
        redraw();
      });
      answerZone.appendChild(button);
    });

    tokens.forEach((token) => {
      if (session.picked.some((picked) => picked.id === token.id)) return;
      const button = document.createElement("button");
      button.type = "button";
      button.className = "token" + (session.checked ? " disabled" : "");
      button.textContent = token.text;
      button.addEventListener("click", () => {
        if (session.checked) return;
        session.picked.push(token);
        redraw();
      });
      pool.appendChild(button);
    });

    answerZone.classList.toggle("filled", session.picked.length > 0);
    if (!session.checked) els.btnCheck.disabled = session.picked.length !== tokens.length;
  }

  redraw();

  els.qBody.appendChild(hint);
  els.qBody.appendChild(answerZone);
  els.qBody.appendChild(pool);

  session.answerZone = answerZone;
}

/* ---------------- Pemeriksaan jawaban ---------------- */

function correctAnswerText(question) {
  if (question.type === "choice") return question.options[question.answer];
  if (question.type === "input") return question.answers[0];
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

  if (question.type === "choice") {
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
    saveProgress();
    playCorrect();
    showFeedback(true, "Tepat sekali!  +" + XP_CORRECT + " XP", question.explain);
  } else {
    session.hearts -= 1;
    playWrong();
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
  const isFirstTime = !progress.completed[session.lessonId];
  const bonus = isFirstTime ? XP_BONUS_FIRST : XP_BONUS_REPEAT;
  session.xp += bonus;
  progress.xp += bonus;

  const accuracy = Math.round((session.correct / session.questions.length) * 100);
  const previous = progress.completed[session.lessonId];
  progress.completed[session.lessonId] = {
    best: Math.max(accuracy, previous ? previous.best : 0),
    date: Date.now()
  };
  saveProgress();

  els.doneTitle.textContent = PRAISE[Math.floor(Math.random() * PRAISE.length)];
  els.doneSub.textContent = '"' + session.title + '" selesai.' +
    (isFirstTime ? " Pelajaran baru terbuka di peta." : " Pengulangan tetap menambah XP.");
  els.doneXp.textContent = "+" + session.xp + " XP";
  els.doneAcc.textContent = accuracy + "%";
  els.doneHearts.textContent = String(session.hearts);
  els.doneHearts.parentElement.style.color = session.hearts > 0 ? "" : "#ff4b4b";

  showScreen("done");
}

function showFail() {
  els.modalFail.classList.remove("hidden");
}

function openQuitModal() {
  els.confirmTitle.textContent = "Keluar dari pelajaran?";
  els.confirmText.textContent = "Progres pelajaran ini tidak disimpan. Kamu bisa memulainya lagi kapan saja dari peta.";
  els.btnQuitYes.textContent = "Ya, keluar";
  delete els.modalQuit.dataset.mode;
  els.modalQuit.classList.remove("hidden");
}

function closeQuitModal() {
  els.modalQuit.classList.add("hidden");
}

/* ---------------- Pemasangan awal ---------------- */

function cacheElements() {
  els["screen-home"] = document.getElementById("screen-home");
  els["screen-guide"] = document.getElementById("screen-guide");
  els["screen-lesson"] = document.getElementById("screen-lesson");
  els["screen-done"] = document.getElementById("screen-done");

  els.statXp = document.getElementById("stat-xp");
  els.statLessons = document.getElementById("stat-lessons");
  els.path = document.getElementById("path");
  els.guideKicker = document.getElementById("guide-kicker");
  els.guideTitle = document.getElementById("guide-title");
  els.guideText = document.getElementById("guide-text");
  els.guideCode = document.getElementById("guide-code");
  els.guideCount = document.getElementById("guide-count");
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
}

function bindEvents() {
  els.btnCheck.addEventListener("click", checkAnswer);
  els.btnNext.addEventListener("click", triggerNext);
  els.btnGuideNext.addEventListener("click", guideNext);
  els.btnGuideSkip.addEventListener("click", beginQuestions);

  els.btnGuideQuit.addEventListener("click", openQuitModal);
  els.btnQuit.addEventListener("click", openQuitModal);

  els.btnQuitNo.addEventListener("click", closeQuitModal);
  els.btnQuitYes.addEventListener("click", () => {
    const isReset = els.modalQuit.dataset.mode === "reset";
    els.modalQuit.classList.add("hidden");
    if (isReset) {
      progress = { xp: 0, completed: {} };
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
    els.confirmText.textContent = "Semua XP dan pelajaran yang selesai akan dihapus. Tindakan ini tidak bisa dibatalkan.";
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
    startLesson(session.unitId, session.lessonId);
  });

  els.btnFailHome.addEventListener("click", () => {
    els.modalFail.classList.add("hidden");
    renderHome();
    showScreen("home");
  });
}

function init() {
  cacheElements();
  bindEvents();
  renderHome();
}

init();
