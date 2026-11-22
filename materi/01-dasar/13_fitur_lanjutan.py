"""
MODUL 01 - DASAR PYTHON
File 13: Fitur Lanjutan (comprehension, lambda, generator, decorator)

Tujuan:
1. List/dict/set comprehension.
2. lambda, map, filter, sorted dengan key.
3. Generator & yield.
4. Decorator dan closure.

Cara menjalankan:
    python 13_fitur_lanjutan.py
"""

# ============================================================
print("=== Comprehension ===")
angka = range(1, 11)

kuadrat = [n ** 2 for n in angka]
print("kuadrat    :", kuadrat)

genap = [n for n in angka if n % 2 == 0]
print("genap      :", genap)

# if-else di dalam comprehension
label = ["genap" if n % 2 == 0 else "ganjil" for n in range(1, 6)]
print("label      :", label)

# nested comprehension (perkalian matriks sederhana)
tabel = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print("tabel kali :", tabel)
print("flatten    :", [x for row in tabel for x in row])

# Dict & set comprehension
skor = {"budi": 80, "sari": 95, "andi": 70}
lulus = {k: v for k, v in skor.items() if v >= 75}
print("lulus      :", lulus)
print("set unik   :", {len(nama) for nama in skor})

# Generator expression: hemat memori (tidak membuat list penuh)
total = sum(n ** 2 for n in range(1, 1001))
print("sum 1..1000 kuadrat =", total)
print("max dengan generator:", max(len(n) for n in ["a", "abc", "ab"]))

# ============================================================
print("\n=== lambda, map, filter, sorted ===")
tambah = lambda a, b: a + b
print("lambda tambah(3,4) =", tambah(3, 4))

kata = ["python", "go", "javascript", "c"]
print("map len       :", list(map(len, kata)))
print("filter > 2    :", list(filter(lambda k: len(k) > 2, kata)))
print("sorted by len :", sorted(kata, key=len))
print("sorted desc   :", sorted(kata, key=len, reverse=True))

produk = [
    {"nama": "Laptop", "harga": 12000000},
    {"nama": "Mouse", "harga": 150000},
    {"nama": "Monitor", "harga": 2500000},
]
termurah = sorted(produk, key=lambda p: p["harga"])
print("termurah:", termurah[0]["nama"], "| termahal:", termurah[-1]["nama"])

# ============================================================
print("\n=== Generator & yield ===")

def hitung_mundur(n):
    """Generator: menghasilkan nilai satu per satu, bukan sekaligus."""
    while n > 0:
        yield n
        n -= 1

print("hitung_mundur(5):", list(hitung_mundur(5)))

def fibonacci_gen(batas):
    a, b = 0, 1
    while a < batas:
        yield a
        a, b = b, a + b

print("fibonacci < 100 :", list(fibonacci_gen(100)))

# Generator membaca file besar baris per baris (hemat memori)
def baca_baris_efisien(path):
    with open(path, encoding="utf-8") as f:
        for baris in f:
            yield baris.strip()

# next() mengambil satu nilai
gen = hitung_mundur(3)
print("next(gen):", next(gen), "| next(gen):", next(gen))
print("sisa    :", list(gen))

# ============================================================
print("\n=== Closure ===")

def membuat_pengali(faktor):
    def pengali(x):
        return x * faktor      # 'faktor' diingat dari scope luar
    return pengali

kali_3 = membuat_pengali(3)
kali_10 = membuat_pengali(10)
print("kali_3(7) =", kali_3(7), "| kali_10(7) =", kali_10(7))

# ============================================================
print("\n=== Decorator ===")
import time
from functools import wraps

def catat(func):
    """Decorator: menambahkan logging tanpa mengubah isi fungsi asli."""
    @wraps(func)          # mempertahankan nama & docstring fungsi asli
    def wrapper(*args, **kwargs):
        print(f"  -> memanggil {func.__name__}{args}")
        hasil = func(*args, **kwargs)
        print(f"  <- selesai {func.__name__} = {hasil!r}")
        return hasil
    return wrapper

@catat
def jumlahkan(a, b):
    """Menjumlahkan dua angka."""
    return a + b

print("hasil:", jumlahkan(3, 5))
print("nama fungsi tetap:", jumlahkan.__name__)

def hitung_waktu(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        mulai = time.perf_counter()
        hasil = func(*args, **kwargs)
        durasi = (time.perf_counter() - mulai) * 1000
        print(f"  {func.__name__} butuh {durasi:.2f} ms")
        return hasil
    return wrapper

@hitung_waktu
def proses_berat():
    return sum(i * i for i in range(200_000))

proses_berat()

# Decorator dengan parameter
def ulangi(times):
    def dekorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            hasil = None
            for _ in range(times):
                hasil = func(*args, **kwargs)
            return hasil
        return wrapper
    return dekorator

@ulangi(3)
def sapa(nama):
    print(f"  Halo {nama}!")
    return nama

sapa("Budi")

# ============================================================
print("\n=== Iterator manual ===")
class AngkaGenap:
    """Iterator yang menghasilkan angka genap sampai batas tertentu."""

    def __init__(self, batas):
        self.batas = batas
        self.n = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.n += 2
        if self.n > self.batas:
            raise StopIteration
        return self.n

print("angka genap:", list(AngkaGenap(10)))
