"""
MODUL 01 - DASAR PYTHON
File 07: Struktur Data - list, tuple, set, dict

Tujuan:
1. Operasi dasar pada list, tuple, set, dan dict.
2. Memahami mutable vs immutable dan copy vs reference.
3. Studi kasus: mengelola data mahasiswa.

Cara menjalankan:
    python 07_struktur_data.py
"""

# ============================================================
print("=== LIST (mutable, berurutan) ===")
angka = [3, 1, 4, 1, 5, 9, 2, 6]
print("awal      :", angka)

angka.append(7)              # tambah di akhir
angka.insert(0, 0)           # tambah di index 0
angka.extend([8, 8])
print("setelah tambah:", angka)

angka.remove(1)              # hapus nilai pertama yang bernilai 1
terakhir = angka.pop()       # ambil & hapus elemen terakhir
del angka[0]                 # hapus berdasarkan index
print("setelah hapus:", angka, "| pop ->", terakhir)

angka.sort()
print("sort asc  :", angka)
angka.sort(reverse=True)
print("sort desc :", angka)

# Slicing: list[start:stop:step]
data = [10, 20, 30, 40, 50, 60]
print("\nslicing:")
print("  data[1:4]   =", data[1:4])
print("  data[:3]    =", data[:3])
print("  data[3:]    =", data[3:])
print("  data[::2]   =", data[::2])
print("  data[::-1]  =", data[::-1], "(reversed)")
print("  data[-2]    =", data[-2])

# List bersarang (matriks)
matriks = [[1, 2, 3], [4, 5, 6]]
print("\nmatriks:", matriks, "| elemen [1][2] =", matriks[1][2])

# ============================================================
print("\n=== TUPLE (immutable, berurutan) ===")
koordinat = (10, 20)
tunggal = (5,)        # koma wajib untuk tuple 1 elemen
print(koordinat, tunggal, type(tunggal).__name__)

x, y = koordinat       # unpacking
print(f"x={x}, y={y}")

# Tuple berguna untuk data yang tidak boleh berubah (konstanta, key dict)
try:
    koordinat[0] = 99
except TypeError as e:
    print("Tidak bisa diubah:", e)

# ============================================================
print("\n=== SET (unik, tidak berurutan) ===")
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("a =", a)
print("b =", b)
print("union (|)        :", a | b)
print("intersection (&) :", a & b)
print("difference (-)   :", a - b)
print("sym diff (^)     :", a ^ b)

# Menghapus duplikat dari list
duplikat = [1, 2, 2, 3, 3, 3, 4]
print("list unik:", list(dict.fromkeys(duplikat)), "(urutan terjaga)")
print("set unik :", set(duplikat))

# ============================================================
print("\n=== DICT (key-value) ===")
mahasiswa = {
    "nama": "Budi",
    "nim": "2024001",
    "jurusan": "Informatika",
    "nilai": [80, 90, 85],
}
print("nama     :", mahasiswa["nama"])
print("ipk?     :", mahasiswa.get("ipk", "belum ada"))  # aman jika key tidak ada

mahasiswa["angkatan"] = 2024        # tambah / ubah
mahasiswa.update({"kota": "Bandung"})
del mahasiswa["nim"]
print("setelah update:", mahasiswa)

print("\niterasi dict:")
for key, value in mahasiswa.items():
    print(f"  {key:<10}: {value}")

print("keys  :", list(mahasiswa.keys()))
print("values:", list(mahasiswa.values()))

# ============================================================
print("\n=== Mutable vs Immutable & Copy ===")
asli = [1, 2, 3]
referensi = asli            # menunjuk objek yang SAMA
salinan_dangkal = asli.copy()   # objek baru
referensi.append(4)

print("asli           :", asli)
print("referensi      :", referensi)
print("salinan_dangkal:", salinan_dangkal, "(tidak ikut berubah)")

# Untuk nested list, copy() hanya menyalin lapisan luar (shallow copy)
nested = [[1, 2], [3, 4]]
shallow = nested.copy()
import copy
deep = copy.deepcopy(nested)
nested[0][0] = 99
print("nested  :", nested)
print("shallow :", shallow, "-> ikut berubah!")
print("deep    :", deep, "-> aman")

# ============================================================
print("\n=== Studi Kasus: Rekap Nilai ===")
siswa = [
    {"nama": "Budi", "nilai": [80, 90, 85]},
    {"nama": "Sari", "nilai": [95, 92, 98]},
    {"nama": "Andi", "nilai": [70, 75, 72]},
]

for s in siswa:
    rata = sum(s["nilai"]) / len(s["nilai"])
    s["rata_rata"] = round(rata, 1)

ranking = sorted(siswa, key=lambda s: s["rata_rata"], reverse=True)
print(f"{'Peringkat':<10}{'Nama':<8}{'Rata-rata':>10}")
for i, s in enumerate(ranking, start=1):
    print(f"{i:<10}{s['nama']:<8}{s['rata_rata']:>10}")

print("Rata-rata kelas:", round(sum(s['rata_rata'] for s in siswa) / len(siswa), 1))
