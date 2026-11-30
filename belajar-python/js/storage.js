/* ============================================================
   PyPath - simpan/muat progres, level, dan daftar ulasan.
   ============================================================ */

/* ---------------- Penyimpanan progres ---------------- */

/* Kunci tanggal lokal dengan bentuk "YYYY-M-D" (tanpa nol di depan). */
function dayKeyOf(value) {
  const d = new Date(value);
  return d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate();
}

function todayKey() {
  return dayKeyOf(Date.now());
}

function dayDiff(fromKey, toKey) {
  const a = fromKey.split("-").map(Number);
  const b = toKey.split("-").map(Number);
  const d1 = new Date(a[0], a[1] - 1, a[2]);
  const d2 = new Date(b[0], b[1] - 1, b[2]);
  return Math.round((d2 - d1) / 86400000);
}

/* Progres kosong untuk pengguna baru atau setelah reset. */
function blankProgress() {
  return { xp: 0, completed: {}, lastDay: null, todayXp: 0, streak: 0 };
}

function loadProgress() {
  let data = null;
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) data = JSON.parse(raw);
  } catch (err) {
    /* localStorage bisa diblokir; aplikasi tetap jalan tanpa simpan */
  }
  const fresh = blankProgress();
  if (!data) return fresh;
  return {
    xp: Number(data.xp) || 0,
    completed: data.completed || {},
    lastDay: data.lastDay || null,       // hari terakhir belajar (YYYY-M-D)
    todayXp: Number(data.todayXp) || 0,  // XP yang dikumpulkan hari ini
    streak: Number(data.streak) || 0     // jumlah hari beruntun
  };
}

/* Perbarui streak saat aplikasi dibuka, lalu reset XP harian bila hari berganti. */
function refreshDaily() {
  const today = todayKey();
  if (progress.lastDay === today) return;

  if (progress.lastDay) {
    const gap = dayDiff(progress.lastDay, today);
    progress.streak = gap === 1 ? progress.streak + 1 : 1;
  } else {
    progress.streak = 1;
  }
  progress.lastDay = today;
  progress.todayXp = 0;
  saveProgress();
}

function saveProgress() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
  } catch (err) {
    /* abaikan bila penyimpanan tidak tersedia */
  }
}

/* ---------------- Level ---------------- */

function levelInfo(xp) {
  const level = Math.floor(xp / XP_PER_LEVEL) + 1;
  const inLevel = xp % XP_PER_LEVEL;
  const nextAt = level * XP_PER_LEVEL;
  return { level: level, inLevel: inLevel, rest: XP_PER_LEVEL - inLevel, nextAt: nextAt };
}

/* ---------------- Daftar pelajaran & ulasan ---------------- */

/* Semua pelajaran dalam satu larik datar agar mudah diacak & dirujuk. */
function allLessons() {
  const list = [];
  UNITS.forEach((unit) => {
    unit.lessons.forEach((lesson) => {
      list.push({ unit: unit, lesson: lesson });
    });
  });
  return list;
}

/* Pelajaran yang selesai minimal REVIEW_COOLDOWN_DAYS lalu & belum diulang hari ini. */
function reviewPool() {
  const today = todayKey();
  return allLessons().filter((entry) => {
    const record = progress.completed[entry.lesson.id];
    if (!record) return false;
    if (!record.date) return true;
    const gap = dayDiff(dayKeyOf(record.date), today);
    return gap >= REVIEW_COOLDOWN_DAYS;
  });
}

/* Ambil soal acak dari kumpulan pelajaran lama untuk latihan ulang. */
function buildReviewQuestions(count) {
  const pool = reviewPool();
  if (!pool.length) return [];
  const picked = shuffle(pool).slice(0, Math.min(pool.length, 6));
  let bank = [];
  picked.forEach((entry) => {
    entry.lesson.questions.forEach((q) => bank.push(q));
  });
  bank = shuffle(bank);
  return bank.slice(0, Math.min(count, bank.length));
}

function totalLessons() {
  return UNITS.reduce((sum, unit) => sum + unit.lessons.length, 0);
}

function completedLessons() {
  return Object.keys(progress.completed).length;
}
