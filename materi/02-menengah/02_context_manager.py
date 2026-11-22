"""
MODUL 02 - MENENGAH PYTHON
File 02: Context Manager

Tujuan:
1. Memakai with dan memahami urutan __enter__ / __exit__.
2. Membuat context manager berbasis class.
3. Membuat context manager dengan contextlib.contextmanager.
4. Menangani exception di dalam __exit__ (ditelan atau diteruskan).
5. Memakai contextlib.suppress dan with bertingkat.

Cara menjalankan:
    python 02_context_manager.py
"""
from __future__ import annotations

import os
import tempfile
import time
from contextlib import contextmanager, suppress
from pathlib import Path

# ============================================================
print("=== with dan urutan eksekusi ===")


class Pelacak:
    def __init__(self, nama: str) -> None:
        self.nama = nama

    def __enter__(self) -> "Pelacak":
        print(f"  [enter] {self.nama}")
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        print(f"  [exit ] {self.nama}")
        return False        # False = exception (jika ada) diteruskan


with Pelacak("blok pertama"):
    print("  sedang di dalam blok")

# ============================================================
print("\n=== Timer ===")


class Timer:
    """Mengukur durasi blok with, hasilnya disimpan di atribut .durasi."""

    def __init__(self, label: str) -> None:
        self.label = label
        self.durasi = 0.0
        self._mulai = 0.0

    def __enter__(self) -> "Timer":
        self._mulai = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.durasi = time.perf_counter() - self._mulai
        print(f"  {self.label}: {self.durasi * 1000:.2f} ms")
        return False


with Timer("jumlah 1 juta angka") as timer:
    total = sum(range(1_000_000))
print("total           :", total)
print("durasi tersimpan:", f"{timer.durasi:.3f} detik")

# ============================================================
print("\n=== Resource dengan exception di __exit__ ===")


class Koneksi:
    """Resource palsu: selalu ditutup, exception bisa ditelan atau diteruskan."""

    def __init__(self, nama: str, telan_error: bool = False) -> None:
        self.nama = nama
        self.telan_error = telan_error
        self.terbuka = False

    def __enter__(self) -> "Koneksi":
        self.terbuka = True
        print(f"  buka  {self.nama}")
        return self

    def ambil(self, kunci: str) -> str:
        if not self.terbuka:
            raise RuntimeError("koneksi sudah tertutup")
        return f"data-{kunci}"

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.terbuka = False
        print(f"  tutup {self.nama}")
        if exc_type is not None:
            print(f"  exception terdeteksi: {exc_type.__name__}: {exc}")
            return self.telan_error
        return False


with Koneksi("db-utama", telan_error=True) as db:
    print("  ambil:", db.ambil("user-1"))
    raise ConnectionError("jaringan putus")

print("baris ini tetap jalan karena exception ditelan __exit__")
print("koneksi sudah tertutup:", not db.terbuka)

try:
    with Koneksi("db-kedua", telan_error=False) as db2:
        raise TimeoutError("query terlalu lama")
except TimeoutError as err:
    print("exception diteruskan ke luar:", err)
print("koneksi kedua tetap ditutup:", not db2.terbuka)

# ============================================================
print("\n=== contextlib.contextmanager ===")


@contextmanager
def transaksi(nama: str):
    print(f"  BEGIN {nama}")
    try:
        yield nama
    except Exception as err:
        print(f"  ROLLBACK {nama}: {err}")
        raise
    else:
        print(f"  COMMIT {nama}")


with transaksi("pesanan-1") as tx:
    print("  proses", tx)

try:
    with transaksi("pesanan-2"):
        raise ValueError("stok habis")
except ValueError as err:
    print("  ditangkap di luar:", err)

# ============================================================
print("\n=== with untuk resource nyata ===")


@contextmanager
def ubah_direktori(tujuan: Path):
    asal = Path.cwd()
    os.chdir(tujuan)
    try:
        yield Path.cwd()
    finally:
        os.chdir(asal)          # selalu kembali walau ada error


with tempfile.TemporaryDirectory() as folder:
    lokasi = Path(folder)
    berkas = lokasi / "catatan.txt"
    berkas.write_text("halo dari context manager\n", encoding="utf-8")

    print("  folder sementara:", lokasi.name)
    print("  isi berkas      :", berkas.read_text(encoding="utf-8").strip())
    print("  ada saat with   :", berkas.exists())

    with ubah_direktori(lokasi) as sekarang:
        print("  cwd di dalam with:", sekarang.name)
    print("  cwd setelah with :", Path.cwd().name)

print("  setelah with    :", lokasi.exists(), "(folder otomatis dihapus)")

# ============================================================
print("\n=== contextlib.suppress ===")

with suppress(ZeroDivisionError):
    hasil = 1 / 0
print("  ZeroDivisionError ditelan, program lanjut")

with suppress(FileNotFoundError):
    Path("berkas_tidak_ada_12345.txt").read_text(encoding="utf-8")
print("  FileNotFoundError ditelan juga")

# ============================================================
print("\n=== with bertingkat & banyak context ===")

with Koneksi("db-a") as a, Koneksi("db-b") as b:
    print("  memakai", a.nama, "dan", b.nama)
    print("  keduanya terbuka:", a.terbuka and b.terbuka)
print("  keduanya tertutup:", not a.terbuka and not b.terbuka)

# ============================================================
print("\nRingkasan: context manager menjamin resource dibersihkan walau terjadi error.")
print("Gunakan class bila butuh state, contextmanager bila cukup generator singkat.")
