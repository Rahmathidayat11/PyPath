"""
MODUL 01 - DASAR PYTHON
File 02: Variabel & Tipe Data

Tujuan:
1. Memahami variabel dan penamaan yang baik.
2. Mengenal tipe data bawaan: int, float, complex, bool, str, None.
3. Memahami konversi tipe (casting) dan pengecekan tipe.

Cara menjalankan:
    python 02_variabel_dan_tipe.py
"""

# ============================================================
# 1. Variabel
# ============================================================
# Python tidak perlu deklarasi tipe. Tipe mengikuti nilai yang diberikan.
nama = "Budi"
umur = 20
tinggi = 172.5
sudah_menikah = False
hobi = None

print("=== Variabel ===")
print(nama, umur, tinggi, sudah_menikah, hobi)

# Penamaan yang benar (snake_case untuk variabel & fungsi)
nama_lengkap = "Budi Santoso"
_rahasia = "boleh diawali underscore"
angka2 = 2

# Assignment berantai dan multiple assignment
a = b = c = 0
x, y, z = 1, 2, 3
print(f"a={a} b={b} c={c} | x={x} y={y} z={z}")

# Tukar nilai tanpa variabel bantu
x, y = y, x
print(f"Setelah ditukar: x={x} y={y}")

# ============================================================
# 2. Tipe data angka
# ============================================================
print("\n=== Tipe Angka ===")
bilangan_bulat = 42          # int
bilangan_desimal = 3.14      # float
bilangan_kompleks = 2 + 3j   # complex

# Python mendukung angka besar tanpa batas (big integer)
besar = 10 ** 100
print(f"int     : {bilangan_bulat}, tipe={type(bilangan_bulat).__name__}")
print(f"float   : {bilangan_desimal}, tipe={type(bilangan_desimal).__name__}")
print(f"complex : {bilangan_kompleks}, tipe={type(bilangan_kompleks).__name__}")
print(f"big int : 10^100 punya {len(str(besar))} digit")

# Notasi ilmiah dan underscore untuk keterbacaan
print(1.5e3, 1_000_000, 0b1010, 0o17, 0xFF)  # 1500.0 1000000 10 15 255

# ============================================================
# 3. Boolean & None
# ============================================================
print("\n=== Boolean & None ===")
print(True, False, None)
print(f"type(True)  = {type(True).__name__}")
print(f"type(None)  = {type(None).__name__}")
# bool adalah turunan int: True == 1, False == 0
print(f"True + True = {True + True}")

# ============================================================
# 4. String
# ============================================================
print("\n=== String ===")
teks1 = 'kutip tunggal'
teks2 = "kutip ganda"
teks3 = """triple quotes
bisa multi-baris"""
print(teks1, "|", teks2)
print(teks3)

# ============================================================
# 5. Konversi tipe (casting)
# ============================================================
print("\n=== Konversi Tipe ===")
print(int("123") + 1)        # 124
print(float("3.5") * 2)      # 7.0
print(str(99) + "9")         # "999" (string disambung)
print(int(3.99))             # 3  -> dipotong, bukan dibulatkan
print(bool(0), bool(1), bool(""), bool("abc"))  # False True False True

# Hati-hati: konversi yang tidak valid memunculkan ValueError
try:
    int("abc")
except ValueError as e:
    print(f"ValueError tertangkap: {e}")

# ============================================================
# 6. Pengecekan tipe
# ============================================================
print("\n=== Pengecekan Tipe ===")
nilai = 3.14
print(type(nilai), isinstance(nilai, float), isinstance(nilai, (int, float)))

# id() menunjukkan alamat objek di memori (berguna memahami referensi)
angka = 1000
angka_lain = angka
print(f"id sama? {id(angka) == id(angka_lain)}")  # True, menunjuk objek sama
