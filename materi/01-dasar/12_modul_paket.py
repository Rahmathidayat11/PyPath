"""
MODUL 01 - DASAR PYTHON
File 12: Modul & Package

Tujuan:
1. Mengimpor modul dengan berbagai gaya.
2. Membuat package sendiri (folder paket_matematika).
3. Memahami __name__ == "__main__" dan sys.path.

Struktur:
    01-dasar/
      paket_matematika/
        __init__.py
        geometri.py
        statistik.py
      12_modul_paket.py

Cara menjalankan (dari folder 01-dasar):
    python 12_modul_paket.py
"""

# ============================================================
print("=== Import modul bawaan ===")
import math
print("math.sqrt(16) =", math.sqrt(16))
print("math.pi       =", round(math.pi, 5))

import math as m
print("alias m.factorial(5) =", m.factorial(5))

from math import ceil, floor
print("ceil(4.1) =", ceil(4.1), "| floor(4.9) =", floor(4.9))

from random import randint, choice
print("randint(1,10) =", randint(1, 10))
print("choice        =", choice(["batu", "gunting", "kertas"]))

# ============================================================
print("\n=== Import package buatan sendiri ===")

# Pastikan folder file ini ada di sys.path (biasanya otomatis saat run script)
import sys
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import paket_matematika
from paket_matematika import geometri
from paket_matematika.statistik import rata_rata, median

print("versi package      :", paket_matematika.__version__)
print("luas persegi 4x5   :", geometri.luas_persegi(4, 5))
print("luas lingkaran r=7 :", round(geometri.luas_lingkaran(7), 2))

data = [10, 20, 30, 40, 50]
print("rata_rata(data)    :", rata_rata(data))
print("median(data)       :", median(data))
print("panggilan lewat package:", paket_matematika.geometri.keliling_persegi(4, 5))

# Melihat isi package
print("\nisi paket_matematika:", [n for n in dir(paket_matematika) if not n.startswith("_")])

# ============================================================
print("\n=== __name__ == '__main__' ===")
# Saat file dijalankan langsung, __name__ bernilai "__main__".
# Saat diimpor sebagai modul, __name__ bernilai nama modulnya.
print("nilai __name__ file ini:", __name__)

def fungsi_utama():
    return "logika utama"

if __name__ == "__main__":
    print("Blok ini hanya jalan jika file dieksekusi langsung.")
    print("Hasil fungsi_utama():", fungsi_utama())
else:
    print("File ini diimpor sebagai modul.")

# ============================================================
print("\n=== Modul dari file lain ===")
# Modul helper sederhana bisa dibuat sebagai file .py di folder yang sama.
# Lihat juga: paket_matematika/__init__.py untuk contoh re-export.
print("Untuk membuat modul sendiri: buat file `namamodul.py`, lalu `import namamodul`.")
print("Untuk package: buat folder + file __init__.py di dalamnya.")
