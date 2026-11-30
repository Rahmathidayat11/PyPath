/* ============================================================
   PyPath - state global yang dipakai bersama antar modul.
   ============================================================ */

const els = {};
let progress = null;   // diisi oleh init() lewat loadProgress()
let session = null;   // sesi pelajaran yang sedang berjalan