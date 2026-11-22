"""
MODUL 01 - DASAR PYTHON
File 14: Standard Library yang Sering Dipakai

Tujuan:
1. Mengenal modul bawaan Python yang paling berguna.
2. Contoh nyata: tanggal, random, collections, itertools, regex, hashing.

Cara menjalankan:
    python 14_standard_library.py
"""

# ============================================================
print("=== datetime ===")
from datetime import datetime, date, timedelta

sekarang = datetime.now()
print("sekarang     :", sekarang.strftime("%Y-%m-%d %H:%M:%S"))
print("tanggal      :", sekarang.date())
print("hari         :", sekarang.strftime("%A"))

besok = sekarang + timedelta(days=1)
print("besok        :", besok.strftime("%d %B %Y"))

natal = datetime(2026, 12, 25)
selisih = natal - sekarang
print(f"menuju Natal : {selisih.days} hari")

# Parsing string ke datetime
tanggal = datetime.strptime("17-08-2026", "%d-%m-%Y")
print("parsing      :", tanggal.strftime("%A, %d %B %Y"))

# ============================================================
print("\n=== random ===")
import random

random.seed(42)      # seed agar hasil dapat direproduksi
print("randint(1,100) :", random.randint(1, 100))
print("random()       :", round(random.random(), 4))
print("choice         :", random.choice(["batu", "gunting", "kertas"]))
print("sample 3 dari 10:", random.sample(range(1, 11), 3))

kartu = ["A", "K", "Q", "J", "10", "9"]
random.shuffle(kartu)
print("setelah shuffle:", kartu)

# ============================================================
print("\n=== collections ===")
from collections import Counter, defaultdict, deque, namedtuple

teks = "belajar python itu menyenangkan dan python itu populer"
frekuensi = Counter(teks.split())
print("kata terbanyak:", frekuensi.most_common(3))

# defaultdict: tidak perlu cek key ada atau tidak
kelompok = defaultdict(list)
for nama in ["budi", "sari", "andi", "bella"]:
    kelompok[nama[0]].append(nama)
print("kelompok huruf:", dict(kelompok))

# deque: antrean efisien dari dua sisi
antrean = deque(["a", "b"])
antrean.append("c")
antrean.appendleft("z")
print("deque:", antrean, "| popleft:", antrean.popleft())

# namedtuple: tuple dengan nama field
Titik = namedtuple("Titik", ["x", "y"])
t = Titik(3, 4)
print("Titik:", t, "| x:", t.x, "| jarak:", (t.x**2 + t.y**2) ** 0.5)

# ============================================================
print("\n=== itertools ===")
from itertools import combinations, permutations, product, chain, groupby

print("combinations([1,2,3], 2):", list(combinations([1, 2, 3], 2)))
print("permutations('AB')      :", list(permutations("AB")))
print("product('AB', repeat=2) :", list(product("AB", repeat=2)))
print("chain                   :", list(chain([1, 2], ["a", "b"])))

data = [("buah", "apel"), ("buah", "jeruk"), ("sayur", "bayam")]
for key, grup in groupby(data, key=lambda x: x[0]):
    print(f"  {key}: {[g[1] for g in grup]}")

# ============================================================
print("\n=== re (regular expression) ===")
import re

teks = "Hubungi 0812-3456-7890 atau 0857-1111-2222. Email: budi@mail.com"
telepon = re.findall(r"\b08\d{2}-\d{4}-\d{4}\b", teks)
print("nomor telepon:", telepon)

email = re.search(r"[\w.]+@[\w.]+", teks)
print("email        :", email.group() if email else None)

# Substitusi (sensor nomor)
print("disensor     :", re.sub(r"\b08\d{2}-\d{4}-\d{4}\b", "****", teks))

# Validasi dengan pattern penuh
def valid_username(s):
    return bool(re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_]{2,15}", s))

for u in ["budi_123", "1budi", "ab", "budi-santoso"]:
    print(f"  username {u!r:<16} valid? {valid_username(u)}")

# ============================================================
print("\n=== hashlib ===")
import hashlib

teks = "password123"
print("md5    :", hashlib.md5(teks.encode()).hexdigest())
print("sha256 :", hashlib.sha256(teks.encode()).hexdigest())
print("sha256 panjang:", len(hashlib.sha256(teks.encode()).hexdigest()), "karakter")

# ============================================================
print("\n=== os, sys, platform ===")
import os
import sys
import platform

print("cwd       :", os.getcwd())
print("python    :", platform.python_version())
print("os        :", platform.system(), platform.release())
print("argv      :", sys.argv)
print("env HOME  :", os.environ.get("USERPROFILE") or os.environ.get("HOME"))

# ============================================================
print("\n=== math & statistics ===")
import math
import statistics

data = [2, 4, 4, 4, 5, 5, 7, 9]
print("mean      :", statistics.mean(data))
print("median    :", statistics.median(data))
print("stdev     :", round(statistics.stdev(data), 3))
print("sqrt(2)   :", round(math.sqrt(2), 6))
print("gcd(48,18):", math.gcd(48, 18))

# ============================================================
print("\n=== uuid & secrets (untuk keamanan) ===")
import uuid
import secrets

print("uuid4      :", uuid.uuid4())
print("token aman :", secrets.token_hex(16))
print("pilihan aman:", secrets.choice(["merah", "hijau", "biru"]))
