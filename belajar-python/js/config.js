/* ============================================================\
   PyPath - konfigurasi game: XP, nyawa, level, target harian
   Ubah angka di sini untuk menyesuaikan tingkat kesulitan.
   ============================================================ */

const STORAGE_KEY = "pypath.progress.v1";
const MAX_HEARTS = 3;
const XP_CORRECT = 10;
const XP_BONUS_FIRST = 20;
const XP_BONUS_REPEAT = 5;
const XP_PER_LEVEL = 100;      // XP yang dibutuhkan untuk naik satu level
const DAILY_GOAL = 50;         // target XP harian
const REVIEW_SIZE = 10;        // jumlah soal dalam satu sesi latihan ulang
const REVIEW_COOLDOWN_DAYS = 1; // jeda minimal sebelum pelajaran masuk daftar ulang

const LETTERS = ["A", "B", "C", "D", "E"];
const KICKERS = {
  choice: "Pilihan ganda",
  input: "Isi jawaban",
  order: "Susun kode",
  truefalse: "Benar atau salah",
  match: "Jodohkan pasangan",
  predict: "Prediksi output",
  debug: "Temukan bug",
  blank: "Lengkapi kode"
};

const PRAISE = [
  "Kerja bagus!",
  "Pelajaran selesai!",
  "Mantap sekali!",
  "Level naik!",
  "Kamu makin lancar!"
];
