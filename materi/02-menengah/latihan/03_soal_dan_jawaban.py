"""
MODUL 02 - MENENGAH PYTHON
Latihan 03: Enum, Dataclass, Strategy, Exception, Repository, dan Cache

Soal:
1. Buat Enum Status dengan anggota BARU, DIKIRIM, SELESAI. Lalu buat
   dataclass Pesanan berisi kode, harga, jumlah, dan status. Validasi
   harga tidak negatif dan jumlah lebih dari nol, serta sediakan method
   total().
2. Buat factory function buat_strategi_diskon(persen) yang mengembalikan
   fungsi diskon, lalu fungsi hitung_bayar(total, strategi).
3. Buat exception NilaiNegatif dan fungsi akar_kuadrat(x) yang memakai
   math.isqrt serta melempar exception tersebut untuk x negatif.
4. Buat class RepositoriPesanan dengan method simpan, cari, jumlah, dan
   hapus yang menyimpan data di dalam dict.
5. Buat fibonacci dengan functools.lru_cache dan buktikan pemanggilan
   kedua memakai cache.

Cara menjalankan:
    python 03_soal_dan_jawaban.py
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from typing import Callable


# ------------------------------------------------------------
# Jawaban 1
# ------------------------------------------------------------
class Status(Enum):
    BARU = "baru"
    DIKIRIM = "dikirim"
    SELESAI = "selesai"


@dataclass
class Pesanan:
    kode: str
    harga: int
    jumlah: int
    status: Status = Status.BARU

    def __post_init__(self) -> None:
        if self.harga < 0:
            raise ValueError("harga tidak boleh negatif")
        if self.jumlah <= 0:
            raise ValueError("jumlah harus lebih dari nol")

    def total(self) -> int:
        return self.harga * self.jumlah


# ------------------------------------------------------------
# Jawaban 2
# ------------------------------------------------------------
def buat_strategi_diskon(persen: float) -> Callable[[int], int]:
    def strategi(total: int) -> int:
        return int(total * (1 - persen / 100))

    return strategi


def hitung_bayar(total: int, strategi: Callable[[int], int]) -> int:
    return strategi(total)


# ------------------------------------------------------------
# Jawaban 3
# ------------------------------------------------------------
class NilaiNegatif(ValueError):
    """Dilempar saat fungsi menerima angka negatif."""


def akar_kuadrat(x: int) -> int:
    if x < 0:
        raise NilaiNegatif(f"tidak ada akar kuadrat bulat untuk {x}")
    return math.isqrt(x)


# ------------------------------------------------------------
# Jawaban 4
# ------------------------------------------------------------
class RepositoriPesanan:
    def __init__(self) -> None:
        self._data: dict[str, Pesanan] = {}

    def simpan(self, pesanan: Pesanan) -> None:
        self._data[pesanan.kode] = pesanan

    def cari(self, kode: str) -> Pesanan | None:
        return self._data.get(kode)

    def jumlah(self) -> int:
        return len(self._data)

    def hapus(self, kode: str) -> bool:
        return self._data.pop(kode, None) is not None


# ------------------------------------------------------------
# Jawaban 5
# ------------------------------------------------------------
@lru_cache(maxsize=None)
def fibonacci_cache(n: int) -> int:
    if n < 2:
        return n
    return fibonacci_cache(n - 1) + fibonacci_cache(n - 2)


# ------------------------------------------------------------
# Pembuktian jawaban
# ------------------------------------------------------------
print("=== latihan 03 ===")

pesanan = Pesanan("INV-01", 25_000, 4)
assert pesanan.total() == 100_000
assert pesanan.status is Status.BARU
print("total pesanan      :", pesanan.total(), "| status:", pesanan.status.value)

try:
    Pesanan("INV-02", -1, 2)
except ValueError as kesalahan:
    print("validasi harga     :", kesalahan)
else:
    raise AssertionError("harga negatif seharusnya ditolak")

try:
    Pesanan("INV-03", 1_000, 0)
except ValueError as kesalahan:
    print("validasi jumlah    :", kesalahan)
else:
    raise AssertionError("jumlah nol seharusnya ditolak")

strategi = buat_strategi_diskon(25)
assert hitung_bayar(100_000, strategi) == 75_000
assert hitung_bayar(100_000, buat_strategi_diskon(0)) == 100_000
print("bayar setelah diskon: Rp75.000")

assert akar_kuadrat(144) == 12
try:
    akar_kuadrat(-9)
except NilaiNegatif as kesalahan:
    print("akar negatif       :", kesalahan)
else:
    raise AssertionError("nilai negatif seharusnya ditolak")

repositori = RepositoriPesanan()
repositori.simpan(pesanan)
repositori.simpan(Pesanan("INV-04", 10_000, 1, Status.DIKIRIM))

assert repositori.jumlah() == 2
assert repositori.cari("INV-04") is not None
assert repositori.hapus("INV-01") is True
assert repositori.hapus("INV-01") is False
print("isi repositori     :", repositori.jumlah(), "pesanan tersisa")

assert fibonacci_cache(20) == 6765
assert fibonacci_cache(20) == 6765
info = fibonacci_cache.cache_info()
assert info.hits >= 1
print("cache fibonacci    : hits =", info.hits, "| misses =", info.misses)

print("Semua soal latihan 03 lulus")
