"""
MODUL 05 - CYBER SECURITY
File 09: File Integrity Checker (SHA-256 manifest)

Tujuan:
1. Menghitung hash SHA-256 setiap file sebagai sidik jari isi file.
2. Membuat manifest JSON berisi hash + ukuran seluruh file di sebuah folder.
3. Memverifikasi integritas: mendeteksi file BERUBAH, DITAMBAH, dan DIHAPUS.
4. Menunjukkan alur kerja nyata: baseline -> perubahan -> verifikasi.
5. Menyimpan laporan verifikasi ke folder _output.

Peringatan:
Materi ini untuk EDUKASI KEAMANAN DEFENSIF. Pemeriksaan integritas hanya
boleh dijalankan pada sistem/file milik sendiri atau yang Anda punya izin
tertulis. Memantau berkas milik orang lain tanpa izin adalah tindakan ilegal.

Cara menjalankan:
    python 09_file_integrity_checker.py
"""

import hashlib
import json
import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "_output")
DEMO_DIR = os.path.join(OUTPUT_DIR, "09_demo")
MANIFEST_PATH = os.path.join(OUTPUT_DIR, "09_manifest.json")
LAPORAN_PATH = os.path.join(OUTPUT_DIR, "09_laporan_verifikasi.json")

UKURAN_BLOK = 64 * 1024  # baca 64 KB per iterasi agar hemat memori


# ============================================================
print("PERINGATAN: materi edukasi defensif. Hanya untuk file milik sendiri")
print("atau yang Anda punya izin tertulis.\n")


# ============================================================
print("=== 1. Fungsi hash SHA-256 untuk file ===")


def hash_file(path, algoritma="sha256"):
    """Menghitung hash isi file secara streaming (tidak memuat file penuh)."""
    h = hashlib.new(algoritma)
    with open(path, "rb") as f:
        while True:
            blok = f.read(UKURAN_BLOK)
            if not blok:
                break
            h.update(blok)
    return h.hexdigest()


def hash_bytes(data, algoritma="sha256"):
    """Hash untuk data di memori (dipakai pada demonstrasi perbandingan)."""
    return hashlib.new(algoritma, data).hexdigest()


print("Kenapa streaming? File bisa berukuran GB. Dengan membaca per blok,")
print("kita hanya butuh memori beberapa KB saja.")
print()
print("Contoh: 'halo dunia' ->", hash_bytes(b"halo dunia")[:32] + "...")
print("Contoh: 'halo dunia!' ->", hash_bytes(b"halo dunia!")[:32] + "...")
print("Satu karakter berbeda menghasilkan hash yang sama sekali lain.")


# ============================================================
print("\n=== 2. Menyiapkan file sampel ===")

if os.path.isdir(DEMO_DIR):
    shutil.rmtree(DEMO_DIR)
os.makedirs(DEMO_DIR, exist_ok=True)

SAMPEL = {
    "catatan.txt": (
        "Catatan rapat tim keamanan\n"
        "Tanggal: 1 November 2026\n"
        "Agenda: review akses admin dan rotasi kredensial.\n"
    ),
    "konfigurasi.ini": (
        "[server]\nhost = 127.0.0.1\nport = 8080\ndebug = false\n"
    ),
    "data_pengguna.csv": (
        "id,nama,peran\n1,budi,admin\n2,sari,analis\n3,andi,operator\n"
    ),
}

for nama, isi in SAMPEL.items():
    path_sampel = os.path.join(DEMO_DIR, nama)
    with open(path_sampel, "w", encoding="utf-8") as f:
        f.write(isi)
    print(f"  dibuat: {nama:<20} {os.path.getsize(path_sampel):>4} byte")


# ============================================================
print("\n=== 3. Membuat manifest (baseline) ===")


def buat_manifest(folder):
    """Menelusuri folder dan menyimpan hash + ukuran setiap file."""
    daftar = {}
    for akar, _subdir, files in os.walk(folder):
        for nama in sorted(files):
            path = os.path.join(akar, nama)
            relatif = os.path.relpath(path, folder).replace("\\", "/")
            daftar[relatif] = {
                "sha256": hash_file(path),
                "ukuran": os.path.getsize(path),
            }
    return {
        "format": "manifest-integritas-v1",
        "algoritma": "sha256",
        "folder": os.path.basename(folder),
        "jumlah_file": len(daftar),
        "file": daftar,
    }


manifest = buat_manifest(DEMO_DIR)

with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)

print(f"Manifest disimpan: {MANIFEST_PATH}")
print(f"{'File':<24}{'Ukuran':>8}  SHA-256 (16 hex pertama)")
print("-" * 62)
for nama, info in manifest["file"].items():
    print(f"{nama:<24}{info['ukuran']:>8}  {info['sha256'][:16]}...")


# ============================================================
print("\n=== 4. Verifikasi pertama (kondisi masih utuh) ===")


def verifikasi(folder, manifest_data):
    """Membandingkan kondisi folder saat ini dengan manifest baseline."""
    sekarang = {}
    for akar, _subdir, files in os.walk(folder):
        for nama in files:
            path = os.path.join(akar, nama)
            relatif = os.path.relpath(path, folder).replace("\\", "/")
            sekarang[relatif] = hash_file(path)

    lama = {nama: info["sha256"] for nama, info in manifest_data["file"].items()}

    diubah = []
    for nama in sorted(set(lama) & set(sekarang)):
        if lama[nama] != sekarang[nama]:
            diubah.append(
                {
                    "file": nama,
                    "sha256_lama": lama[nama],
                    "sha256_baru": sekarang[nama],
                }
            )

    dihapus = sorted(set(lama) - set(sekarang))
    ditambah = sorted(set(sekarang) - set(lama))
    utuh = sorted(
        nama for nama in set(lama) & set(sekarang) if lama[nama] == sekarang[nama]
    )

    return {
        "utuh": utuh,
        "diubah": diubah,
        "dihapus": dihapus,
        "ditambah": ditambah,
        "status": "BERSIH" if not (diubah or dihapus or ditambah) else "BERMASALAH",
    }


def cetak_hasil(hasil):
    print(f"  File utuh    : {len(hasil['utuh'])} {hasil['utuh']}")
    print(f"  File diubah  : {len(hasil['diubah'])}")
    for item in hasil["diubah"]:
        print(
            f"      - {item['file']}: {item['sha256_lama'][:12]}... -> "
            f"{item['sha256_baru'][:12]}..."
        )
    print(f"  File dihapus : {len(hasil['dihapus'])} {hasil['dihapus']}")
    print(f"  File ditambah: {len(hasil['ditambah'])} {hasil['ditambah']}")
    print(f"  Status       : {hasil['status']}")


hasil_awal = verifikasi(DEMO_DIR, manifest)
cetak_hasil(hasil_awal)


# ============================================================
print("\n=== 5. Simulasi gangguan (seperti serangan / perubahan tak sah) ===")

# (a) Ubah isi satu file: tambahkan satu baris -> hash berubah total
path_catatan = os.path.join(DEMO_DIR, "catatan.txt")
with open(path_catatan, "a", encoding="utf-8") as f:
    f.write("Baris tambahan dari pihak tak dikenal.\n")
print("  [1] 'catatan.txt' dimodifikasi (ditambah 1 baris).")

# (b) Hapus satu file
os.remove(os.path.join(DEMO_DIR, "data_pengguna.csv"))
print("  [2] 'data_pengguna.csv' dihapus.")

# (c) Tambah file baru yang tidak ada di baseline
with open(os.path.join(DEMO_DIR, "backdoor.sh"), "w", encoding="utf-8") as f:
    f.write("# file asing yang tidak ada di manifest\n")
print("  [3] 'backdoor.sh' ditambahkan.")


# ============================================================
print("\n=== 6. Verifikasi kedua (setelah gangguan) ===")

hasil_akhir = verifikasi(DEMO_DIR, manifest)
cetak_hasil(hasil_akhir)

print()
print("Catatan penting: hash hanya membuktikan ISI berubah, bukan SIAPA yang")
print("mengubah. Karena itu manifest sebaiknya disimpan di tempat terpisah")
print("(read-only / server lain) agar penyerang tidak bisa memperbaruinya.")


# ============================================================
print("\n=== 7. Menyimpan laporan verifikasi ===")

laporan = {
    "manifest": os.path.basename(MANIFEST_PATH),
    "folder_diperiksa": os.path.basename(DEMO_DIR),
    "verifikasi_awal": {
        "status": hasil_awal["status"],
        "utuh": len(hasil_awal["utuh"]),
        "diubah": len(hasil_awal["diubah"]),
        "dihapus": len(hasil_awal["dihapus"]),
        "ditambah": len(hasil_awal["ditambah"]),
    },
    "verifikasi_akhir": hasil_akhir,
}

with open(LAPORAN_PATH, "w", encoding="utf-8") as f:
    json.dump(laporan, f, indent=2, ensure_ascii=False)

print(f"Laporan disimpan: {LAPORAN_PATH}")
print(
    f"Temuan akhir: {len(hasil_akhir['diubah'])} diubah, "
    f"{len(hasil_akhir['dihapus'])} dihapus, "
    f"{len(hasil_akhir['ditambah'])} ditambah."
)

print()
print("RINGKASAN PRAKTIK AMAN:")
print("  - Simpan manifest di lokasi terpisah dan read-only.")
print("  - Jadwalkan verifikasi berkala (cron / task scheduler).")
print("  - Pakai SHA-256 atau lebih kuat; jangan MD5 untuk integritas.")
print("  - Tanda tangani manifest (HMAC/kunci publik) agar tidak bisa dipalsukan.")
print("  - Pantau file sensitif: /etc/passwd, konfigurasi server, kode aplikasi.")
