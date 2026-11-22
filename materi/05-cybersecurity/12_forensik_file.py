"""
MODUL 05 - CYBER SECURITY
File 12: Forensik File - Magic Bytes, Entropi Shannon, dan String ASCII

Tujuan:
1. Mengidentifikasi tipe file sebenarnya dari magic bytes (bukan dari nama).
2. Menghitung entropi Shannon untuk menandai file terkompresi/terenkripsi.
3. Mengekstrak string ASCII yang bisa dibaca manusia.
4. Membandingkan ekstensi file dengan tipe aslinya (deteksi penyamaran).
5. Menyimpan laporan hasil analisis ke folder _output.

Peringatan:
Materi ini untuk EDUKASI FORENSIK DEFENSIF. Analisis hanya boleh dilakukan
pada file milik sendiri atau yang Anda punya izin tertulis. Memeriksa berkas
milik orang lain tanpa izin dapat melanggar hukum.

Cara menjalankan:
    python 12_forensik_file.py
"""

import gzip
import io
import json
import math
import os
import re
import struct
import zipfile
import zlib
from collections import Counter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "_output")
SAMPEL_DIR = os.path.join(OUTPUT_DIR, "12_sampel")

# (magic bytes, nama tipe, ekstensi wajar)
TANDA_TANGAN = [
    (b"\x89PNG\r\n\x1a\n", "PNG image", "png"),
    (b"\xff\xd8\xff", "JPEG image", "jpg"),
    (b"GIF87a", "GIF image", "gif"),
    (b"GIF89a", "GIF image", "gif"),
    (b"%PDF-", "PDF document", "pdf"),
    (b"PK\x03\x04", "ZIP archive (docx/xlsx/jar)", "zip"),
    (b"\x1f\x8b\x08", "GZIP compressed", "gz"),
    (b"7z\xbc\xaf\x27\x1c", "7z archive", "7z"),
    (b"Rar!\x1a\x07", "RAR archive", "rar"),
    (b"\x7fELF", "ELF executable", "elf"),
    (b"MZ", "Windows PE / EXE", "exe"),
    (b"SQLite format 3\x00", "SQLite database", "sqlite"),
    (b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1", "OLE2 (doc/xls lama)", "doc"),
    (b"%!PS", "PostScript", "ps"),
]


# ============================================================
print("PERINGATAN: materi edukasi forensik defensif. Hanya analisis file milik")
print("sendiri atau yang Anda punya izin tertulis.\n")


# ============================================================
print("=== 1. Membuat file sampel ===")


def buat_png_mini(lebar=16, tinggi=16):
    """Membuat file PNG asli (valid) tanpa library PIL."""

    def chunk(tipe, data):
        crc = zlib.crc32(tipe + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tipe + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", lebar, tinggi, 8, 2, 0, 0, 0)
    mentah = b""
    for y in range(tinggi):
        mentah += b"\x00"  # filter type 0
        for x in range(lebar):
            mentah += bytes(((x * 16) % 256, (y * 16) % 256, 128))
    idat = zlib.compress(mentah, 9)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", idat)
        + chunk(b"IEND", b"")
    )


def buat_zip_mini():
    """Membuat arsip ZIP berisi satu file teks."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("baca_aku.txt", "isi rahasia di dalam zip\n")
    return buffer.getvalue()


teks_rapat = (
    "Laporan Rapat Tim Keamanan\n"
    "Tanggal: 1 November 2026\n"
    "Peserta: budi, sari, andi\n"
    "Keputusan: rotasi password tiap 90 hari dan aktifkan MFA.\n"
) * 6

SAMPEL = {
    # nama file dibuat sengaja menipu pada beberapa kasus
    "catatan_rapat.txt": teks_rapat.encode("utf-8"),
    "foto_liburan.png": buat_png_mini(),
    "arsip.zip": buat_zip_mini(),
    "laporan_keuangan.txt": gzip.compress(teks_rapat.encode("utf-8")),
    "surat_tugas.txt": b"%PDF-1.4\n% dummy pdf untuk latihan\n%%EOF\n",
    "data_acak.bin": os.urandom(4096),
}

if not os.path.isdir(SAMPEL_DIR):
    os.makedirs(SAMPEL_DIR, exist_ok=True)

for nama, isi in SAMPEL.items():
    with open(os.path.join(SAMPEL_DIR, nama), "wb") as f:
        f.write(isi)
    print(f"  {nama:<24} {len(isi):>6} byte")


# ============================================================
print("\n=== 2. Identifikasi tipe file dari magic bytes ===")


def deteksi_tipe(data):
    """Mencocokkan awal file dengan daftar tanda tangan."""
    for magic, nama, ekstensi in TANDA_TANGAN:
        if data.startswith(magic):
            return nama, ekstensi
    if not data:
        return "File kosong", ""

    # Bukan tanda tangan dikenal: cek apakah isinya teks yang wajar
    cuplikan = data[:1024]
    if b"\x00" not in cuplikan:
        try:
            cuplikan.decode("utf-8")
            dapat_dicetak = sum(
                1 for b in cuplikan if 32 <= b <= 126 or b in (9, 10, 13)
            )
            if dapat_dicetak / len(cuplikan) > 0.90:
                return "Teks (ASCII/UTF-8)", "txt"
        except UnicodeDecodeError:
            pass
    return "Data biner tidak dikenal", ""


# ============================================================
print("\n=== 3. Entropi Shannon (0 = seragam, 8 = acak penuh) ===")


def entropi(data):
    """Menghitung entropi byte dalam bit per byte."""
    if not data:
        return 0.0
    frekuensi = Counter(data)
    total = len(data)
    hasil = 0.0
    for jumlah in frekuensi.values():
        p = jumlah / total
        hasil -= p * math.log2(p)
    return hasil


def klasifikasi_entropi(nilai):
    if nilai < 3.5:
        return "sangat rendah (teks/struktur berulang)"
    if nilai < 5.0:
        return "rendah (teks biasa)"
    if nilai < 6.5:
        return "sedang (kode/format terstruktur)"
    if nilai < 7.5:
        return "tinggi (terkompresi)"
    return "sangat tinggi (terkompresi / terenkripsi)"


# ============================================================
print("\n=== 4. Ekstraksi string ASCII yang terbaca ===")

POLA_STRING = re.compile(rb"[\x20-\x7e]{6,}")


def ekstrak_string(data, batas=6):
    """Mengambil potongan karakter yang bisa dicetak (panjang >= 6)."""
    return [m.group().decode("ascii", "ignore") for m in POLA_STRING.finditer(data)][
        :batas
    ]


# ============================================================
print("\n=== 5. Analisis seluruh sampel ===")

hasil_analisis = []
for nama in sorted(SAMPEL):
    path = os.path.join(SAMPEL_DIR, nama)
    with open(path, "rb") as f:
        data = f.read()

    tipe, ekstensi_asli = deteksi_tipe(data)
    ent = entropi(data)
    ekstensi_file = os.path.splitext(nama)[1].lstrip(".").lower()

    cocok = (
        ekstensi_file == ekstensi_asli
        or (ekstensi_file in ("jpeg",) and ekstensi_asli == "jpg")
    )
    if not ekstensi_asli:
        cocok = None  # tipe tidak dikenal, tidak bisa dibandingkan

    hasil_analisis.append(
        {
            "file": nama,
            "ekstensi": ekstensi_file,
            "ukuran": len(data),
            "tipe_terdeteksi": tipe,
            "ekstensi_wajar": ekstensi_asli,
            "ekstensi_cocok": cocok,
            "entropi": round(ent, 4),
            "klasifikasi_entropi": klasifikasi_entropi(ent),
            "string_contoh": ekstrak_string(data, 3),
        }
    )

print(f"{'File':<24}{'Ekstensi':<10}{'Tipe asli':<32}{'Entropi':>8}  Cocok?")
print("-" * 88)
for h in hasil_analisis:
    tanda = {True: "ya", False: "TIDAK", None: "n/a"}[h["ekstensi_cocok"]]
    print(
        f"{h['file']:<24}{h['ekstensi']:<10}{h['tipe_terdeteksi']:<32}"
        f"{h['entropi']:>8.3f}  {tanda}"
    )


# ============================================================
print("\n=== 6. Detail temuan ===")

penyamaran = [h for h in hasil_analisis if h["ekstensi_cocok"] is False]
for h in penyamaran:
    print(f"  [MENCURIGAKAN] {h['file']}")
    print(f"      ekstensi '.{h['ekstensi']}' tetapi isinya {h['tipe_terdeteksi']}")
    print(f"      entropi {h['entropi']:.3f} -> {h['klasifikasi_entropi']}")

if not penyamaran:
    print("  Tidak ada ketidakcocokan ekstensi.")

print("\nFile berentropi sangat tinggi (indikasi terenkripsi/terkompresi):")
for h in hasil_analisis:
    if h["entropi"] >= 7.5:
        print(f"  - {h['file']} (entropi {h['entropi']:.3f})")

print("\nString yang berhasil diekstrak:")
for h in hasil_analisis:
    if h["string_contoh"]:
        print(f"  {h['file']}:")
        for s in h["string_contoh"]:
            print(f"      \"{s[:70]}\"")
    else:
        print(f"  {h['file']}: (tidak ada string panjang yang terbaca)")


# ============================================================
print("\n=== 7. Menyimpan laporan forensik ===")

laporan = {
    "folder_sampel": os.path.basename(SAMPEL_DIR),
    "jumlah_file": len(hasil_analisis),
    "file_mencurigakan": [h["file"] for h in penyamaran],
    "file_entropi_tinggi": [
        h["file"] for h in hasil_analisis if h["entropi"] >= 7.5
    ],
    "detail": hasil_analisis,
}

PATH_LAPORAN = os.path.join(OUTPUT_DIR, "12_laporan_forensik.json")
with open(PATH_LAPORAN, "w", encoding="utf-8") as f:
    json.dump(laporan, f, indent=2, ensure_ascii=False)

print(f"Laporan disimpan: {PATH_LAPORAN}")
print(f"File mencurigakan: {laporan['file_mencurigakan']}")

print()
print("RINGKASAN PRAKTIK AMAN / FORENSIK:")
print("  - Jangan percaya ekstensi file; selalu cek magic bytes.")
print("  - Entropi mendekati 8 berarti data acak: curigai arsip/enkripsi/malware.")
print("  - Analisis pada SALINAN, jangan file asli (jaga bukti tetap utuh).")
print("  - Hitung hash bukti lebih dulu agar bisa dibuktikan tidak berubah.")
print("  - Buka file mencurigakan di lingkungan terisolasi (VM/sandbox).")
