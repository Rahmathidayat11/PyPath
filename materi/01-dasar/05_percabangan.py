"""
MODUL 01 - DASAR PYTHON
File 05: Percabangan (if / elif / else / match)

Tujuan:
1. Mengatur alur program dengan kondisi.
2. Memahami truthiness (nilai yang dianggap True/False).
3. Menggunakan match-case (Python 3.10+).

Cara menjalankan:
    python 05_percabangan.py
"""

print("=== If / Elif / Else ===")
nilai = 78

if nilai >= 90:
    grade = "A"
elif nilai >= 80:
    grade = "B"
elif nilai >= 70:
    grade = "C"
elif nilai >= 60:
    grade = "D"
else:
    grade = "E"

print(f"Nilai {nilai} -> Grade {grade}")

# ============================================================
print("\n=== Truthiness ===")
# Nilai yang dianggap False: False, None, 0, 0.0, "", [], (), {}, set()
falsy_values = [False, None, 0, 0.0, "", [], {}, set(), range(0)]
for v in falsy_values:
    if not v:
        print(f"  {v!r:<10} -> falsy (dianggap False)")

# Pola umum: nilai default
nama_dari_db = ""
nama = nama_dari_db or "Tanpa Nama"
print(f"\nnama = {nama!r}")

# ============================================================
print("\n=== Kondisi Bersarang (nested) ===")
umur = 20
punya_sim = True

if umur >= 17:
    if punya_sim:
        print("Boleh mengendarai mobil.")
    else:
        print("Cukup umur, tapi belum punya SIM.")
else:
    print("Belum cukup umur.")

# Lebih rapi: gabungkan dengan 'and'
if umur >= 17 and punya_sim:
    print("(versi ringkas) Boleh mengendarai mobil.")

# ============================================================
print("\n=== Ternary / Conditional Expression ===")
status = "dewasa" if umur >= 18 else "anak-anak"
print(f"Status: {status}")

# ============================================================
print("\n=== Match-Case (Python 3.10+) ===")
def jalankan_perintah(perintah: str) -> str:
    match perintah.split():
        case ["help"]:
            return "Menampilkan bantuan"
        case ["tambah", x, y]:
            return f"Hasil: {int(x) + int(y)}"
        case ["halo", nama]:
            return f"Halo {nama}!"
        case ["quit"] | ["exit"]:
            return "Keluar dari program"
        case _:
            return "Perintah tidak dikenal"

for cmd in ["help", "tambah 3 4", "halo Budi", "exit", "hapus semua"]:
    print(f"  {cmd!r:<18} -> {jalankan_perintah(cmd)}")

# match dengan guard (if) dan pattern nilai
print("\n=== Match dengan Guard ===")
def kategori_angka(n):
    match n:
        case 0:
            return "nol"
        case int(x) if x < 0:
            return "negatif"
        case int(x) if x % 2 == 0:
            return "genap positif"
        case int():
            return "ganjil positif"
        case _:
            return "bukan bilangan bulat"

for n in [0, -5, 4, 7, 3.5]:
    print(f"  {n!r:<5} -> {kategori_angka(n)}")

# ============================================================
print("\n=== Contoh Nyata: Validasi Login ===")
def login(username: str, password: str) -> str:
    if not username or not password:
        return "Username dan password wajib diisi"
    if len(password) < 8:
        return "Password minimal 8 karakter"
    if username == "admin" and password == "rahasia123":
        return "Login berhasil"
    return "Username atau password salah"

for u, p in [("", "x"), ("admin", "123"), ("admin", "rahasia123"), ("budi", "salahsalah")]:
    print(f"  {u!r}/{p!r} -> {login(u, p)}")
