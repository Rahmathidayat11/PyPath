"""
MODUL 02 - MENENGAH PYTHON
Latihan 02: Decorator, Generator, dan itertools

Soal:
1. Buat decorator hitung_panggilan yang menambahkan atribut jumlah pada
   fungsi hasil dekorasi dan menambah nilainya setiap fungsi dipanggil.
2. Buat generator fibonacci(jumlah) yang menghasilkan deret Fibonacci
   sebanyak jumlah suku, dimulai dari 0 dan 1.
3. Buat fungsi kata_terbanyak(teks, n) yang mengembalikan n kata paling
   sering muncul beserta jumlahnya, memakai Counter.
4. Buat fungsi rata_rata_bergerak(data, ukuran) memakai deque yang
   mengembalikan list rata-rata setiap jendela penuh.
5. Buat generator bilangan_prima() tanpa batas dan fungsi ambil_prima(n)
   yang mengambil n bilangan prima pertama memakai islice.

Cara menjalankan:
    python 02_soal_dan_jawaban.py
"""
from __future__ import annotations

import re
from collections import Counter, deque
from functools import wraps
from itertools import islice
from typing import Callable, Iterable


# ------------------------------------------------------------
# Jawaban 1
# ------------------------------------------------------------
def hitung_panggilan(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.jumlah += 1
        return func(*args, **kwargs)

    wrapper.jumlah = 0
    return wrapper


# ------------------------------------------------------------
# Jawaban 2
# ------------------------------------------------------------
def fibonacci(jumlah: int) -> Iterable[int]:
    a, b = 0, 1
    for _ in range(jumlah):
        yield a
        a, b = b, a + b


# ------------------------------------------------------------
# Jawaban 3
# ------------------------------------------------------------
def kata_terbanyak(teks: str, n: int = 3) -> list[tuple[str, int]]:
    kata = re.findall(r"[a-z]+", teks.lower())
    return Counter(kata).most_common(n)


# ------------------------------------------------------------
# Jawaban 4
# ------------------------------------------------------------
def rata_rata_bergerak(data: list[float], ukuran: int) -> list[float]:
    if ukuran <= 0:
        raise ValueError("ukuran jendela harus lebih dari nol")
    jendela: deque[float] = deque(maxlen=ukuran)
    hasil: list[float] = []
    for nilai in data:
        jendela.append(nilai)
        if len(jendela) == ukuran:
            hasil.append(sum(jendela) / ukuran)
    return hasil


# ------------------------------------------------------------
# Jawaban 5
# ------------------------------------------------------------
def bilangan_prima() -> Iterable[int]:
    kandidat = 2
    while True:
        akar = int(kandidat ** 0.5)
        if all(kandidat % pembagi for pembagi in range(2, akar + 1)):
            yield kandidat
        kandidat += 1


def ambil_prima(jumlah: int) -> list[int]:
    return list(islice(bilangan_prima(), jumlah))


# ------------------------------------------------------------
# Pembuktian jawaban
# ------------------------------------------------------------
print("=== latihan 02 ===")


@hitung_panggilan
def tambah(a: int, b: int) -> int:
    return a + b


assert tambah(1, 2) == 3
assert tambah(10, 20) == 30
assert tambah.jumlah == 2
print("decorator          : jumlah panggilan =", tambah.jumlah)

assert list(fibonacci(8)) == [0, 1, 1, 2, 3, 5, 8, 13]
print("fibonacci(8)       :", list(fibonacci(8)))

teks = "apel jeruk apel mangga apel jeruk durian"
assert kata_terbanyak(teks, 2) == [("apel", 3), ("jeruk", 2)]
print("kata terbanyak     :", kata_terbanyak(teks, 2))

assert rata_rata_bergerak([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
print("rata-rata bergerak :", rata_rata_bergerak([1, 2, 3, 4, 5], 3))

assert ambil_prima(6) == [2, 3, 5, 7, 11, 13]
print("enam prima pertama :", ambil_prima(6))

print("Semua soal latihan 02 lulus")
