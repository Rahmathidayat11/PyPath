"""
MODUL 04 - DATA & OTOMASI
File 09: Otomasi File - Merapikan Folder Berantakan

Tujuan:
1. Membuat folder berantakan berisi file dengan berbagai ekstensi.
2. Mengelompokkan file ke subfolder: gambar, dokumen, arsip, lainnya.
3. Mengganti nama file dengan pola konsisten (kategori_001.ext).
4. Menulis laporan hasil dan membersihkan folder kerja.

Cara menjalankan:
    python 09_otomasi_file.py

File yang dibuat hanyalah file dummy berisi teks, bukan gambar/arsip sungguhan.
"""

import csv
import json
import shutil
from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "_output"
OUT.mkdir(exist_ok=True)

KACAU = OUT / "kacau"
FILE_LAPORAN = OUT / "laporan_otomasi.json"

# nama file -> isi dummy
BERKAS = [
    "foto liburan.jpg",
    "screenshot_2026.png",
    "logo perusahaan.jpeg",
    "diagram.gif",
    "laporan akhir.docx",
    "catatan_rapat.pdf",
    "daftar_hadir.txt",
    "presentasi.pptx",
    "backup_2025.zip",
    "data_lama.7z",
    "paket.tar.gz",
    "arsip_lama.rar",
    "log_aplikasi.log",
    "konfigurasi.tmp",
    "tanpa_ekstensi",
    "data.bin",
]

KATEGORI = {
    "gambar": {".jpg", ".jpeg", ".png", ".gif", ".bmp"},
    "dokumen": {".docx", ".pdf", ".txt", ".pptx", ".xlsx"},
    "arsip": {".zip", ".7z", ".rar", ".tar", ".gz"},
}


def klasifikasi(nama):
    """Mengembalikan (kategori, ekstensi) berdasarkan nama file."""
    lower = nama.lower()
    if lower.endswith(".tar.gz"):
        return "arsip", ".tar.gz"
    ekstensi = Path(nama).suffix.lower()
    for kategori, kumpulan in KATEGORI.items():
        if ekstensi in kumpulan:
            return kategori, ekstensi
    return "lainnya", ekstensi


def cetak_tabel(judul, headers, rows):
    data_tabel = [[str(sel) for sel in baris] for baris in rows]
    lebar = [len(h) for h in headers]
    for baris in data_tabel:
        for i, sel in enumerate(baris):
            lebar[i] = max(lebar[i], len(sel))
    garis = "+" + "+".join("-" * (w + 2) for w in lebar) + "+"
    print(judul)
    print(garis)
    print("| " + " | ".join(h.ljust(w) for h, w in zip(headers, lebar)) + " |")
    print(garis)
    for baris in data_tabel:
        isi = [(sel.ljust(w) if i == 0 else sel.rjust(w)) for i, (sel, w) in enumerate(zip(baris, lebar))]
        print("| " + " | ".join(isi) + " |")
    print(garis)


# ============================================================
print("=== 1. Menyiapkan folder berantakan ===")

# Idempoten: hapus folder lama jika ada, lalu buat ulang
if KACAU.exists():
    shutil.rmtree(KACAU)
KACAU.mkdir(parents=True)

for nama in BERKAS:
    (KACAU / nama).write_text(f"File dummy: {nama}\n", encoding="utf-8")

print("Folder  :", KACAU)
print("Jumlah file:", len(BERKAS))
print("Isi folder:")
for p in sorted(KACAU.iterdir()):
    print("  -", p.name)

# ============================================================
print("\n=== 2. Merapikan file berdasarkan ekstensi ===")

semua_file = sorted([p for p in KACAU.iterdir() if p.is_file()], key=lambda p: p.name)
pemetaan = []
penghitung = {}

for berkas in semua_file:
    kategori, ekstensi = klasifikasi(berkas.name)
    penghitung[kategori] = penghitung.get(kategori, 0) + 1
    nomor = penghitung[kategori]

    folder_tujuan = KACAU / kategori
    folder_tujuan.mkdir(exist_ok=True)

    nama_baru = f"{kategori}_{nomor:03d}{ekstensi}"
    tujuan = folder_tujuan / nama_baru
    berkas.rename(tujuan)

    pemetaan.append(
        {
            "asal": berkas.name,
            "kategori": kategori,
            "tujuan": f"{kategori}/{nama_baru}",
        }
    )

cetak_tabel(
    "Hasil pemindahan & rename:",
    ["No", "Nama Asal", "Kategori", "Nama Baru"],
    [[i, p["asal"], p["kategori"], p["tujuan"]] for i, p in enumerate(pemetaan, start=1)],
)

# ============================================================
print("\n=== 3. Struktur folder setelah dirapikan ===")

ringkasan_kategori = []
for kategori in ["gambar", "dokumen", "arsip", "lainnya"]:
    folder = KACAU / kategori
    if folder.exists():
        isi = sorted(x.name for x in folder.iterdir() if x.is_file())
        ringkasan_kategori.append({"kategori": kategori, "jumlah": len(isi), "file": isi})
        print(f"  {kategori}/ ({len(isi)} file): {', '.join(isi)}")
    else:
        ringkasan_kategori.append({"kategori": kategori, "jumlah": 0, "file": []})
        print(f"  {kategori}/ (0 file)")

cetak_tabel(
    "\nRingkasan per kategori:",
    ["Kategori", "Jumlah", "Contoh File"],
    [[r["kategori"], r["jumlah"], r["file"][0] if r["file"] else "-"] for r in ringkasan_kategori],
)

# ============================================================
print("\n=== 4. Menulis laporan ===")

laporan = {
    "folder_asal": str(KACAU.name),
    "jumlah_file": len(pemetaan),
    "kategori": {r["kategori"]: r["jumlah"] for r in ringkasan_kategori},
    "pemetaan": pemetaan,
}
FILE_LAPORAN.write_text(json.dumps(laporan, indent=2, ensure_ascii=False), encoding="utf-8")
print("Laporan JSON:", FILE_LAPORAN)

# ============================================================
print("\n=== 5. Membersihkan folder kerja ===")
shutil.rmtree(KACAU)
print("Folder kacau dihapus :", not KACAU.exists())
print("File laporan tetap ada:", FILE_LAPORAN.exists())

print("\nSelesai.")
