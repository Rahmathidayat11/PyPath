"""
MODUL 01 - DASAR PYTHON
File 10: File I/O & Exception Handling

Tujuan:
1. Membaca dan menulis file teks, JSON, dan CSV.
2. Menggunakan pathlib untuk mengelola path.
3. Menangani error dengan try/except/else/finally dan custom exception.

Cara menjalankan:
    python 10_file_dan_exception.py
"""

import csv
import json
from pathlib import Path

# Semua file output disimpan di folder sementara di samping file ini
BASE = Path(__file__).parent / "_output"
BASE.mkdir(exist_ok=True)

# ============================================================
print("=== Menulis & membaca file teks ===")
file_teks = BASE / "catatan.txt"

# Mode "w" menimpa, mode "a" menambah, mode "r" membaca
with open(file_teks, "w", encoding="utf-8") as f:
    f.write("Baris pertama\n")
    f.write("Baris kedua\n")

with open(file_teks, "a", encoding="utf-8") as f:
    f.write("Baris ketiga (append)\n")

print("isi file:")
with open(file_teks, "r", encoding="utf-8") as f:
    for nomor, baris in enumerate(f, start=1):
        print(f"  {nomor}: {baris.rstrip()}")

# Cara singkat (file kecil)
print("read_text:", repr(file_teks.read_text(encoding="utf-8")[:20]), "...")

# Menulis daftar baris sekaligus
baris_list = ["apel", "jeruk", "mangga"]
file_teks.write_text("\n".join(baris_list), encoding="utf-8")
print("baris:", file_teks.read_text(encoding="utf-8").splitlines())

# ============================================================
print("\n=== JSON ===")
data = {
    "nama": "Budi",
    "umur": 20,
    "hobi": ["coding", "membaca"],
    "aktif": True,
    "alamat": {"kota": "Bandung", "kode_pos": "40123"},
}
file_json = BASE / "profil.json"

# ensure_ascii=False agar karakter non-ASCII tidak jadi \uXXXX
file_json.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print(file_json.read_text(encoding="utf-8"))

dibaca = json.loads(file_json.read_text(encoding="utf-8"))
print("tipe hasil:", type(dibaca).__name__, "| nama:", dibaca["nama"])

# ============================================================
print("\n=== CSV ===")
file_csv = BASE / "siswa.csv"
with open(file_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["nama", "nilai"])
    writer.writerows([["Budi", 80], ["Sari", 95], ["Andi", 70]])

with open(file_csv, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"  {row['nama']}: {row['nilai']}")

# ============================================================
print("\n=== pathlib ===")
p = BASE / "subfolder" / "file.txt"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("contoh", encoding="utf-8")

print("name   :", p.name)
print("stem   :", p.stem)
print("suffix :", p.suffix)
print("parent :", p.parent.name)
print("exists :", p.exists(), "| is_file:", p.is_file())
print("files di _output:", sorted(f.name for f in BASE.iterdir()))

# ============================================================
print("\n=== Exception Handling ===")

# 1. Menangkap error spesifik
try:
    hasil = 10 / 0
except ZeroDivisionError as e:
    print("  ZeroDivisionError:", e)

# 2. Menangkap beberapa error sekaligus
def ubah_ke_int(nilai):
    try:
        return int(nilai)
    except (TypeError, ValueError) as e:
        return f"gagal ({type(e).__name__})"

print("  ", ubah_ke_int("42"), "|", ubah_ke_int("abc"), "|", ubah_ke_int(None))

# 3. else & finally
def baca_file(path):
    try:
        isi = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"  File tidak ditemukan: {path}")
        return None
    except PermissionError:
        print(f"  Tidak punya izin membaca: {path}")
        return None
    else:
        print("  File berhasil dibaca")
        return isi
    finally:
        print("  (finally selalu dijalankan)")

baca_file(BASE / "tidak_ada.txt")
baca_file(file_teks)

# 4. Custom exception
class SaldoTidakCukupError(Exception):
    """Dilempar ketika saldo tidak mencukupi."""
    def __init__(self, saldo, jumlah):
        self.saldo = saldo
        self.jumlah = jumlah
        super().__init__(f"Saldo Rp{saldo:,} tidak cukup untuk menarik Rp{jumlah:,}")

def tarik_saldo(saldo, jumlah):
    if jumlah > saldo:
        raise SaldoTidakCukupError(saldo, jumlah)
    return saldo - jumlah

try:
    tarik_saldo(50000, 100000)
except SaldoTidakCukupError as e:
    print("  ", e)
    print("  kekurangan:", e.jumlah - e.saldo)

# 5. raise ulang & chaining
def proses(data):
    try:
        return int(data)
    except ValueError as e:
        raise ValueError(f"Data '{data}' tidak bisa diproses") from e

try:
    proses("xyz")
except ValueError as e:
    print("  ", e, "| caused by:", e.__cause__)

# 6. EAFP vs LBYL
# EAFP (Easier to Ask Forgiveness than Permission) - cara Pythonic
try:
    print("  EAFP:", data["kunci_tidak_ada"])
except KeyError:
    print("  EAFP: key tidak ada, ditangani dengan except")

# Bersihkan folder output
import shutil
shutil.rmtree(BASE)
print("\nFolder sementara dihapus:", not BASE.exists())
