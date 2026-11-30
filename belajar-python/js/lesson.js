/* ============================================================
   PyPath - alur pelajaran: materi (PRIMM), soal, dan tipe soal.
   ============================================================ */

/* ---------------- Jalannya pelajaran ---------------- */

/* Beri penanda unik pada tiap soal agar soal yang diulang bisa dilacak. */
function withKeys(questions) {
  return questions.map((question, index) => Object.assign({}, question, { _key: "q" + index }));
}

function startLesson(unitId, lessonId) {
  const unit = findUnit(unitId);
  const lesson = findLesson(unit, lessonId);
  if (!unit || !lesson) return;

  session = {
    mode: "lesson",
    unitId: unitId,
    lessonId: lessonId,
    unitColor: unit.color,
    darkColor: unit.dark,
    title: lesson.title,
    questions: withKeys(shuffle(lesson.questions)),
    total: lesson.questions.length,
    index: 0,
    hearts: MAX_HEARTS,
    correct: 0,
    xp: 0,
    checked: false,
    answer: null,
    picked: [],
    retried: {},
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

/* Latihan ulang: kumpulan soal acak dari pelajaran lama (pengulangan berjarak). */
function startReview() {
  const questions = buildReviewQuestions(REVIEW_SIZE);
  if (questions.length < 3) return;

  session = {
    mode: "review",
    unitId: null,
    lessonId: null,
    unitColor: "#1cb0f6",
    darkColor: "#1899d6",
    title: "Latihan Ulang",
    questions: withKeys(questions),
    total: questions.length,
    index: 0,
    hearts: MAX_HEARTS,
    correct: 0,
    xp: 0,
    checked: false,
    answer: null,
    picked: [],
    retried: {},
    guide: [],
    guideIndex: 0
  };

  beginQuestions();
}

/* ---------------- Layar materi (belajar dulu) ---------------- */

/* Tahapan metode PRIMM (Predict-Run-Investigate-Modify-Make) untuk kartu materi. */
const PHASES = [
  { key: "Prediksi", hint: "Duga dulu apa yang terjadi sebelum menjalankan kode." },
  { key: "Jalankan", hint: "Baca alurnya, bayangkan hasil saat kode dijalankan." },
  { key: "Telusuri", hint: "Periksa bagian per bagian: variabel, kondisi, dan hasilnya." },
  { key: "Ubah", hint: "Coba ubah sedikit kode, lalu pikirkan efek perubahannya." }
];

function renderGuide() {
  const slide = session.guide[session.guideIndex];
  const total = session.guide.length;

  els.guideKicker.textContent = session.title + " · Materi " + (session.guideIndex + 1) + " dari " + total;
  els.guideTitle.textContent = slide.title;
  els.guideText.textContent = slide.text;
  els.guideCount.textContent = (session.guideIndex + 1) + "/" + total;
  els.guideProgress.style.width = Math.round(((session.guideIndex + 1) / total) * 100) + "%";

  const phase = PHASES[Math.min(session.guideIndex, PHASES.length - 1)];
  els.guidePhase.textContent = phase.key + " · " + phase.hint;
  els.guidePhase.classList.remove("hidden");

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
  const total = session.total;
  const filled = Math.min(session.index + (session.checked ? 1 : 0), total);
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
  session.blankInputs = [];
  session.pickedPairs = [];
  session.selectedLeft = null;
  session.inputEl = null;
  session.answerZone = null;

  els.qKicker.textContent = "Soal " + (session.index + 1) + " dari " + session.questions.length +
    " · " + KICKERS[question.type] + (session.mode === "review" ? " · Ulangan" : "");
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
  else if (question.type === "predict") renderChoice(question);
  else if (question.type === "debug") renderChoice(question);
  else if (question.type === "blank") renderBlank(question);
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
  hint.textContent = "Ketuk kiri, lalu pasangannya di kanan.";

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
  hint.textContent = "Huruf besar/kecil dan spasi diabaikan.";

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
  hint.textContent = "Ketuk kode sesuai urutan.";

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
