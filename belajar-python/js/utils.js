/* ============================================================
   PyPath - utilitas umum: acak, normalisasi jawaban, efek suara.
   ============================================================ */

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
