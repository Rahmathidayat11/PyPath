"""
MODUL 02 - MENENGAH PYTHON
File 04: Generator dan Iterator

Tujuan:
1. Memahami yield dan evaluasi lazy.
2. Merangkai generator pipeline (map/filter manual).
3. Memakai itertools untuk aliran data.
4. Membaca data besar baris per baris tanpa memuat semuanya.
5. Memakai yield from, send, dan close.

Cara menjalankan:
    python 04_generator_iterator.py
"""
from __future__ import annotations

import io
import sys
from itertools import chain, count, islice

# ============================================================
print("=== Generator dasar dan lazy ===")


def sumber(n: int):
    for i in range(n):
        print(f"  (menghasilkan {i})")
        yield i


gen = sumber(3)
print("generator sudah dibuat, belum ada output dari generator")
print("next:", next(gen))
print("next:", next(gen))
print("sisa:", list(gen))

# ============================================================
print("\n=== Pipeline generator ===")


def angka(n: int):
    for i in range(1, n + 1):
        yield i


def kalikan(data, faktor: int):
    for nilai in data:
        yield nilai * faktor


def saring(data, syarat):
    for nilai in data:
        if syarat(nilai):
            yield nilai


def ambil(data, jumlah: int):
    for i, nilai in enumerate(data):
        if i >= jumlah:
            return
        yield nilai


pipeline = ambil(saring(kalikan(angka(100), 3), lambda x: x % 2 == 0), 5)
print("pipeline:", list(pipeline))
print("catatan : tidak ada list perantara; data mengalir satu per satu.")

# ============================================================
print("\n=== Hemat memori: list vs generator ===")

N = 1_000_000
daftar = [i * 2 for i in range(N)]
generator = (i * 2 for i in range(N))
print("list     :", sys.getsizeof(daftar), "byte")
print("generator:", sys.getsizeof(generator), "byte")
print("jumlah list:", sum(daftar))
print("5 nilai pertama generator:", list(islice(generator, 5)))

# ============================================================
print("\n=== Membaca data besar sebagai stream ===")


def buat_csv(n: int) -> io.StringIO:
    """Meniru file CSV besar di memori agar contoh bisa dijalankan mandiri."""
    buffer = io.StringIO()
    buffer.write("nama,kota,nilai\n")
    for i in range(n):
        buffer.write(f"user{i},Jakarta,{i % 100}\n")
    buffer.seek(0)
    return buffer


def baca_baris(stream):
    header = stream.readline().strip().split(",")
    for baris in stream:
        if not baris.strip():
            continue
        yield dict(zip(header, baris.strip().split(",")))


stream = buat_csv(10_000)
total_nilai = 0
jumlah_baris = 0
for record in baca_baris(stream):
    total_nilai += int(record["nilai"])
    jumlah_baris += 1

print("baris diproses:", jumlah_baris)
print("total nilai   :", total_nilai)
print("catatan       : hanya satu baris yang diproses pada satu waktu.")

stream_kedua = buat_csv(200)
jakarta = (r for r in baca_baris(stream_kedua) if r["kota"] == "Jakarta")
print("contoh 2 baris:", list(islice(jakarta, 2)))

# ============================================================
print("\n=== yield from ===")


def ratakan(data):
    for item in data:
        if isinstance(item, (list, tuple)):
            yield from ratakan(item)
        else:
            yield item


bersarang = [1, [2, [3, 4]], (5, [6, 7])]
print("ratakan:", list(ratakan(bersarang)))


def gabung(*iterable):
    for data in iterable:
        yield from data


print("gabung :", list(gabung([1, 2], (3, 4), "56")))

# ============================================================
print("\n=== itertools singkat ===")

print("count + islice:", list(islice(count(10, 2), 5)))
print("chain         :", list(chain([1, 2], (3, 4), [5])))

# ============================================================
print("\n=== send dan close ===")


def akumulator():
    total = 0
    try:
        while True:
            nilai = yield total
            if nilai is None:
                continue
            total += nilai
    finally:
        print("  [akumulator] finally: generator ditutup")


gen_akum = akumulator()
print("nilai awal:", next(gen_akum))
print("kirim 10 ->", gen_akum.send(10))
print("kirim 5  ->", gen_akum.send(5))
gen_akum.close()
try:
    gen_akum.send(1)
except StopIteration:
    print("  generator sudah selesai -> StopIteration")

# ============================================================
print("\n=== Iterator manual ===")


class Rentang:
    """Menghasilkan 0..batas-1, sama seperti range tetapi dibuat manual."""

    def __init__(self, batas: int) -> None:
        self.batas = batas
        self.posisi = 0

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.posisi >= self.batas:
            raise StopIteration
        nilai = self.posisi
        self.posisi += 1
        return nilai


print("Rentang(4):", list(Rentang(4)))
r = Rentang(3)
print("iterator sekali pakai:", list(r), "lalu", list(r))
print("list bisa diulang    :", list([1, 2, 3]), list([1, 2, 3]))

# ============================================================
print("\nRingkasan: generator membuat data besar tetap hemat memori dan komposisinya mudah.")
print("Iterator sekali pakai; buat objek baru bila perlu iterasi ulang.")
