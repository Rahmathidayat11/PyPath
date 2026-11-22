"""
MODUL 02 - MENENGAH PYTHON
Latihan 01: Type Hint, Dataclass, Context Manager, dan Regex

Soal:
1. Buat fungsi ringkas_penjualan(data) yang menerima list tuple
   (kota, nilai) dan mengembalikan dict total nilai per kota.
   Gunakan type hint dan defaultdict.
2. Buat dataclass frozen Buku dengan field judul, tahun, dan pengarang.
   Validasi di __post_init__: judul tidak boleh kosong dan tahun harus
   positif. Judul disimpan dalam bentuk title case.
3. Buat context manager berbasis class bernama Pengukur yang mengukur
   durasi blok with dan menyimpannya di atribut durasi.
4. Buat fungsi validasi_kode_pos(kode) yang mengembalikan True hanya
   untuk tepat 5 digit angka.

Cara menjalankan:
    python 01_soal_dan_jawaban.py
"""
from __future__ import annotations

import re
import time
from collections import defaultdict
from dataclasses import dataclass


# ------------------------------------------------------------
# Jawaban 1
# ------------------------------------------------------------
def ringkas_penjualan(data: list[tuple[str, int]]) -> dict[str, int]:
    total: defaultdict[str, int] = defaultdict(int)
    for kota, nilai in data:
        total[kota] += nilai
    return dict(total)


# ------------------------------------------------------------
# Jawaban 2
# ------------------------------------------------------------
@dataclass(frozen=True)
class Buku:
    judul: str
    tahun: int
    pengarang: str = "Anonim"

    def __post_init__(self) -> None:
        if not self.judul.strip():
            raise ValueError("judul tidak boleh kosong")
        if self.tahun <= 0:
            raise ValueError("tahun harus positif")
        object.__setattr__(self, "judul", self.judul.strip().title())


# ------------------------------------------------------------
# Jawaban 3
# ------------------------------------------------------------
class Pengukur:
    def __init__(self) -> None:
        self.mulai = 0.0
        self.durasi = 0.0

    def __enter__(self) -> "Pengukur":
        self.mulai = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.durasi = time.perf_counter() - self.mulai
        return False


# ------------------------------------------------------------
# Jawaban 4
# ------------------------------------------------------------
POLA_KODE_POS = re.compile(r"^\d{5}$")


def validasi_kode_pos(kode: str) -> bool:
    return POLA_KODE_POS.match(kode) is not None


# ------------------------------------------------------------
# Pembuktian jawaban
# ------------------------------------------------------------
print("=== latihan 01 ===")

hasil = ringkas_penjualan([("Jakarta", 100), ("Bandung", 50), ("Jakarta", 25)])
print("ringkasan penjualan:", hasil)
assert hasil == {"Jakarta": 125, "Bandung": 50}

buku = Buku("  aljabar linear ", 2021, "Rina")
print("buku               :", buku)
assert buku.judul == "Aljabar Linear"
assert buku.tahun == 2021

try:
    Buku("", 2020)
except ValueError as kesalahan:
    print("validasi judul     :", kesalahan)
else:
    raise AssertionError("judul kosong seharusnya ditolak")

try:
    Buku("Fisika", 0)
except ValueError as kesalahan:
    print("validasi tahun     :", kesalahan)
else:
    raise AssertionError("tahun nol seharusnya ditolak")

with Pengukur() as pengukur:
    time.sleep(0.05)
print(f"durasi terukur     : {pengukur.durasi:.3f} detik")
assert pengukur.durasi >= 0.04

assert validasi_kode_pos("12345") is True
assert validasi_kode_pos("1234") is False
assert validasi_kode_pos("1234a") is False
print("validasi kode pos  : benar")

print("Semua soal latihan 01 lulus")
