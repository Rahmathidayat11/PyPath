"""
MODUL 01 - DASAR PYTHON
File 06: Perulangan (for / while)

Tujuan:
1. Menggunakan for dengan range, list, string, dan dict.
2. Menggunakan while dan menghindari infinite loop.
3. break, continue, else pada loop, serta nested loop.

Cara menjalankan:
    python 06_perulangan.py
"""

print("=== For dengan range() ===")
for i in range(5):          # 0,1,2,3,4
    print(i, end=" ")
print()

for i in range(1, 6):       # 1..5
    print(i, end=" ")
print()

for i in range(10, 0, -2):  # 10,8,6,4,2
    print(i, end=" ")
print()

# ============================================================
print("\n=== For dengan koleksi ===")
buah = ["apel", "jeruk", "mangga"]
for b in buah:
    print(f"  buah: {b}")

for huruf in "Python":
    print(huruf, end="-")
print()

# Dict: iterasi key, value, atau keduanya
skor = {"Budi": 90, "Sari": 85, "Andi": 78}
for nama in skor:
    print(f"  {nama}: {skor[nama]}")
for nama, nilai in skor.items():
    print(f"  (items) {nama} -> {nilai}")

# enumerate: butuh index sekaligus nilai
for i, b in enumerate(buah, start=1):
    print(f"  {i}. {b}")

# zip: iterasi dua list bersamaan
harga = [5000, 4000, 6000]
for b, h in zip(buah, harga):
    print(f"  {b} = Rp{h:,}")

# ============================================================
print("\n=== While ===")
hitung = 5
while hitung > 0:
    print(hitung, end=" ")
    hitung -= 1
print("-> Go!")

# While dengan kondisi kompleks
saldo = 100000
tarik = 30000
bulan = 0
while saldo >= tarik:
    saldo -= tarik
    bulan += 1
print(f"Penarikan berhasil {bulan}x, sisa saldo Rp{saldo:,}")

# ============================================================
print("\n=== break, continue, else ===")
print("break: berhenti saat menemukan angka 3")
for i in range(1, 8):
    if i == 3:
        break
    print(i, end=" ")
print()

print("continue: lewati angka genap")
for i in range(1, 8):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()

# else pada loop: dijalankan jika loop selesai TANPA break
def cari_prima(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

for angka in [7, 9]:
    for i in range(2, angka):
        if angka % i == 0:
            print(f"{angka} bukan prima (habis dibagi {i})")
            break
    else:
        print(f"{angka} adalah prima")
print(f"(cek fungsi) 7 prima? {cari_prima(7)} | 9 prima? {cari_prima(9)}")

# ============================================================
print("\n=== Nested Loop: Segitiga Bintang ===")
for baris in range(1, 6):
    print("*" * baris)

print()
for baris in range(1, 6):
    print(" " * (5 - baris) + "*" * (2 * baris - 1))

# ============================================================
print("\n=== Contoh Nyata: Tebak Angka (versi simulasi) ===")
rahasia = 7
tebakan_list = [3, 9, 7]
for percobaan, tebakan in enumerate(tebakan_list, start=1):
    if tebakan < rahasia:
        print(f"  Percobaan {percobaan}: {tebakan} terlalu kecil")
    elif tebakan > rahasia:
        print(f"  Percobaan {percobaan}: {tebakan} terlalu besar")
    else:
        print(f"  Percobaan {percobaan}: {tebakan} BENAR! Selesai dalam {percobaan} tebakan")
        break
else:
    print("  Kesempatan habis, angka rahasia adalah", rahasia)

# ============================================================
print("\n=== Tabel Perkalian ===")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i*j:3}", end="")
    print()
