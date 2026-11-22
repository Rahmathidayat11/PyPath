"""
MODUL 01 - DASAR PYTHON
File 09: Fungsi

Tujuan:
1. Membuat fungsi dengan parameter, default, *args, **kwargs.
2. Memahami return, scope, dan rekursi.
3. Menulis docstring dan type hint.

Cara menjalankan:
    python 09_fungsi.py
"""

# ============================================================
print("=== Fungsi dasar ===")

def sapa(nama: str) -> str:
    """Mengembalikan sapaan untuk nama tertentu."""
    return f"Halo, {nama}!"

print(sapa("Budi"))
print("docstring:", sapa.__doc__)

def tanpa_return(x):
    hasil = x * 2   # hanya disimpan lokal, tidak dikembalikan
print("tanpa return ->", tanpa_return(5))  # None

# ============================================================
print("\n=== Parameter default ===")

def buat_profil(nama, umur=18, kota="Jakarta"):
    return f"{nama} ({umur}) - {kota}"

print(buat_profil("Budi"))
print(buat_profil("Sari", 22))
print(buat_profil("Andi", kota="Medan"))
print(buat_profil(nama="Rina", umur=25, kota="Bali"))

# JANGAN pakai list/dict sebagai default argument (dibuat sekali saja)
def salah_append(item, daftar=[]):
    daftar.append(item)
    return daftar

def benar_append(item, daftar=None):
    if daftar is None:
        daftar = []
    daftar.append(item)
    return daftar

print("bug default:", salah_append(1), salah_append(2), salah_append(3))
print("benar      :", benar_append(1), benar_append(2), benar_append(3))

# ============================================================
print("\n=== *args dan **kwargs ===")

def total(*angka):
    """*args menampung argumen posisional tak terbatas sebagai tuple."""
    return sum(angka)

print("total(1,2,3,4,5) =", total(1, 2, 3, 4, 5))

def cetak_info(**kwargs):
    """**kwargs menampung argumen keyword sebagai dict."""
    for k, v in kwargs.items():
        print(f"  {k}: {v}")

cetak_info(nama="Budi", umur=20, kota="Bandung")

def gabungan(wajib, *args, keyword_wajib, **kwargs):
    print(f"  wajib={wajib}, args={args}, keyword_wajib={keyword_wajib}, kwargs={kwargs}")

gabungan(1, 2, 3, keyword_wajib="x", lain="y")

# Unpacking saat memanggil fungsi
data = [10, 20, 30]
print("unpack list:", total(*data))
profil = {"nama": "Sari", "umur": 22}
print("unpack dict:", buat_profil(**profil))

# ============================================================
print("\n=== Return banyak nilai ===")

def min_max(numbers):
    return min(numbers), max(numbers)   # sebenarnya mengembalikan tuple

low, high = min_max([4, 8, 1, 9])
print(f"min={low}, max={high}")

# ============================================================
print("\n=== Scope variabel ===")
global_var = "global"

def contoh_scope():
    global global_var           # deklarasi global harus di awal fungsi
    lokal = "lokal"
    print("  di dalam:", lokal, global_var)
    global_var = "diubah dari fungsi"

contoh_scope()
print("  global_var sekarang:", global_var)

# ============================================================
print("\n=== Rekursi ===")

def faktorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * faktorial(n - 1)

def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("5! =", faktorial(5))
print("fibonacci(10) =", fibonacci(10))

# Rekursi dengan memoization
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_cepat(n: int) -> int:
    if n <= 1:
        return n
    return fib_cepat(n - 1) + fib_cepat(n - 2)

print("fib_cepat(50) =", fib_cepat(50))

# ============================================================
print("\n=== Fungsi sebagai nilai (first-class) ===")

def kali_dua(x):
    return x * 2

def terapkan(fungsi, nilai):
    return fungsi(nilai)

print("terapkan(kali_dua, 21) =", terapkan(kali_dua, 21))

operasi = {
    "tambah": lambda a, b: a + b,
    "kali": lambda a, b: a * b,
}
print("tambah(3,4) =", operasi["tambah"](3, 4))

# ============================================================
print("\n=== Studi kasus: fungsi validasi ===")

def validasi_email(email: str) -> tuple[bool, str]:
    """Mengembalikan (valid, pesan)."""
    if "@" not in email:
        return False, "Email harus mengandung @"
    user, domain = email.rsplit("@", 1)
    if not user:
        return False, "Bagian sebelum @ kosong"
    if "." not in domain:
        return False, "Domain harus mengandung titik"
    return True, "Email valid"

for e in ["budi@mail.com", "budi", "@mail.com", "budi@mail"]:
    valid, pesan = validasi_email(e)
    print(f"  {e!r:<18} -> {pesan}")
