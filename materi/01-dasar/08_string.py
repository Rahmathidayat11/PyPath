"""
MODUL 01 - DASAR PYTHON
File 08: String (Teks)

Tujuan:
1. Method penting pada string.
2. Slicing, pencarian, penggantian, dan pemisahan teks.
3. Encoding dan operasi teks sehari-hari.

Cara menjalankan:
    python 08_string.py
"""

teks = "  Belajar Python Itu Menyenangkan  "
print("asli       :", repr(teks))

# ============================================================
print("\n=== Pembersihan & huruf ===")
print("strip      :", repr(teks.strip()))
print("lstrip     :", repr(teks.lstrip()))
print("rstrip     :", repr(teks.rstrip()))
print("lower      :", teks.strip().lower())
print("upper      :", teks.strip().upper())
print("title      :", teks.strip().title())
print("capitalize :", teks.strip().capitalize())
print("swapcase   :", "PyThOn".swapcase())

# ============================================================
print("\n=== Pencarian & pengecekan ===")
s = "python adalah bahasa pemrograman"
print("len          :", len(s))
print("find('bahasa'):", s.find("bahasa"))
print("find('java')  :", s.find("java"), "(-1 = tidak ditemukan)")
print("index? gunakan find agar aman dari ValueError")
print("count('a')    :", s.count("a"))
print("startswith('py'):", s.startswith("py"))
print("endswith('an') :", s.endswith("an"))
print("'adalah' in s  :", "adalah" in s)
print("isalpha/isalnum/isdigit:",
      "abc".isalpha(), "abc123".isalnum(), "123".isdigit())
print("isspace('   '):", "   ".isspace())

# ============================================================
print("\n=== Mengubah teks ===")
print("replace:", s.replace("python", "PYTHON"))
print("split  :", s.split())
print("split  :", "a,b,c".split(","))
print("rsplit :", "a.b.c.d".rsplit(".", 1))
print("join   :", " - ".join(["apel", "jeruk", "mangga"]))
print("zfill  :", "42".zfill(5))
print("center :", "Judul".center(20, "="))
print("ljust  :", "kiri".ljust(10, "."))
print("rjust  :", "kanan".rjust(10, "."))

# ============================================================
print("\n=== Slicing ===")
kata = "PYTHON"
print("kata      :", kata)
print("kata[0]   :", kata[0])
print("kata[-1]  :", kata[-1])
print("kata[0:3] :", kata[0:3])
print("kata[:3]  :", kata[:3])
print("kata[3:]  :", kata[3:])
print("kata[::-1]:", kata[::-1])
print("kata[::2] :", kata[::2])

# String tidak bisa diubah langsung (immutable)
try:
    kata[0] = "J"
except TypeError as e:
    print("String immutable:", e)
kata_baru = "J" + kata[1:]
print("hasil ubah:", kata_baru)

# ============================================================
print("\n=== Format angka & mata uang ===")
harga = 1234567.891
print(f"Rp {harga:,.2f}")
print(f"persen: {0.756:.1%}")
print(f"padding: |{42:>8}|{42:<8}|{42:^8}|")
print(f"float  : {3.14159:.3f}")

# ============================================================
print("\n=== Format lama (%-style & str.format) ===")
print("Halo %s, umur %d" % ("Budi", 20))
print("Halo {}, umur {}".format("Budi", 20))
print("Halo {nama}, umur {umur}".format(nama="Budi", umur=20))

# ============================================================
print("\n=== Studi kasus: validasi & normalisasi ===")
def normalisasi_nama(nama: str) -> str:
    return " ".join(nama.strip().split()).title()

def buat_slug(judul: str) -> str:
    import re
    slug = judul.lower().strip()
    slug = re.sub(r"[^a-z0-9\s-]", "", slug)
    slug = re.sub(r"[\s-]+", "-", slug)
    return slug.strip("-")

for n in ["  budi   santoso ", "SARI  DEWI", "  andi "]:
    print(f"  {n!r:<20} -> {normalisasi_nama(n)!r}")

for j in ["Belajar Python dari Nol!", "10 Tips Cepat & Mudah", "  Halo   Dunia  "]:
    print(f"  {j!r:<30} -> {buat_slug(j)!r}")

# ============================================================
print("\n=== Encoding ===")
teks_unicode = "Halo, dunia! 日本語 é"
print("asli      :", teks_unicode)
print("utf-8     :", teks_unicode.encode("utf-8"))
print("bytes back:", teks_unicode.encode("utf-8").decode("utf-8"))
print("hex       :", "ABC".encode().hex())
