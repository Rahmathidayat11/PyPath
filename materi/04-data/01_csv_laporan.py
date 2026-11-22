"""
MODUL 04 - DATA & OTOMASI
File 01: CSV - Membuat dan Membaca Laporan Penjualan

Tujuan:
1. Membuat data penjualan contoh (36 baris) secara terprogram.
2. Membaca CSV memakai csv.DictReader.
3. Menghitung total omzet, produk terlaris, dan omzet per kota.
4. Menulis laporan ringkas ke CSV + JSON, lalu mencetak tabel rapi.

Cara menjalankan:
    python 01_csv_laporan.py
"""

import csv
import json
import random
from datetime import date, timedelta
from pathlib import Path

# Semua file output disimpan di folder _output di samping file ini
BASE = Path(__file__).parent
OUT = BASE / "_output"
OUT.mkdir(exist_ok=True)

FILE_PENJUALAN = OUT / "penjualan.csv"
FILE_LAPORAN_CSV = OUT / "laporan_ringkas.csv"
FILE_LAPORAN_JSON = OUT / "laporan_ringkas.json"

PRODUK = [
    ("Laptop", 8500000),
    ("Mouse", 150000),
    ("Keyboard", 350000),
    ("Monitor", 2200000),
    ("Headset", 650000),
    ("Webcam", 480000),
]
KOTA = ["Jakarta", "Bandung", "Surabaya", "Yogyakarta", "Medan"]


def rupiah(nilai):
    """Format angka menjadi Rupiah dengan pemisah ribuan titik."""
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def cetak_tabel(judul, headers, rows):
    """Mencetak tabel ASCII: kolom pertama rata kiri, kolom lain rata kanan."""
    data = [[str(sel) for sel in baris] for baris in rows]
    lebar = [len(h) for h in headers]
    for baris in data:
        for i, sel in enumerate(baris):
            lebar[i] = max(lebar[i], len(sel))

    garis = "+" + "+".join("-" * (w + 2) for w in lebar) + "+"
    print(judul)
    print(garis)
    print("| " + " | ".join(h.ljust(w) for h, w in zip(headers, lebar)) + " |")
    print(garis)
    for baris in data:
        isi = []
        for i, (sel, w) in enumerate(zip(baris, lebar)):
            isi.append(sel.ljust(w) if i == 0 else sel.rjust(w))
        print("| " + " | ".join(isi) + " |")
    print(garis)


# ============================================================
print("=== 1. Membuat data penjualan contoh ===")

# random.Random(seed) membuat data selalu sama setiap kali dijalankan (idempoten)
rng = random.Random(42)
tanggal_mulai = date(2026, 1, 5)

with open(FILE_PENJUALAN, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id_pesanan", "tanggal", "produk", "kota", "jumlah", "harga_satuan"])
    for i in range(36):
        nama_produk, harga = rng.choice(PRODUK)
        kota = rng.choice(KOTA)
        jumlah = rng.randint(1, 6)
        tanggal = (tanggal_mulai + timedelta(days=i // 2)).isoformat()
        writer.writerow([f"INV-{i + 1:04d}", tanggal, nama_produk, kota, jumlah, harga])

print("File ditulis :", FILE_PENJUALAN)
print("Jumlah baris :", 36)

# ============================================================
print("\n=== 2. Membaca CSV dengan csv.DictReader ===")

with open(FILE_PENJUALAN, newline="", encoding="utf-8") as f:
    pembaca = csv.DictReader(f)
    print("Kolom terdeteksi:", pembaca.fieldnames)
    data = list(pembaca)

# csv membaca semua nilai sebagai string, jadi angka harus dikonversi manual
for baris in data:
    baris["jumlah"] = int(baris["jumlah"])
    baris["harga_satuan"] = int(baris["harga_satuan"])
    baris["omzet"] = baris["jumlah"] * baris["harga_satuan"]

cetak_tabel(
    "\nContoh 5 baris pertama:",
    ["ID", "Tanggal", "Produk", "Kota", "Qty", "Omzet"],
    [
        [b["id_pesanan"], b["tanggal"], b["produk"], b["kota"], b["jumlah"], rupiah(b["omzet"])]
        for b in data[:5]
    ],
)

# ============================================================
print("\n=== 3. Menghitung ringkasan ===")

total_item = sum(b["jumlah"] for b in data)
total_omzet = sum(b["omzet"] for b in data)

per_kota = {}
per_produk = {}
for b in data:
    kota = per_kota.setdefault(b["kota"], {"transaksi": 0, "item": 0, "omzet": 0})
    kota["transaksi"] += 1
    kota["item"] += b["jumlah"]
    kota["omzet"] += b["omzet"]

    produk = per_produk.setdefault(b["produk"], {"transaksi": 0, "item": 0, "omzet": 0})
    produk["transaksi"] += 1
    produk["item"] += b["jumlah"]
    produk["omzet"] += b["omzet"]

terlaris_nama, terlaris = max(per_produk.items(), key=lambda kv: kv[1]["item"])

print(f"Total transaksi : {len(data)}")
print(f"Total item      : {total_item}")
print(f"Total omzet     : {rupiah(total_omzet)}")
print(f"Produk terlaris : {terlaris_nama} ({terlaris['item']} item, omzet {rupiah(terlaris['omzet'])})")

cetak_tabel(
    "\nOmzet per kota:",
    ["Kota", "Transaksi", "Item", "Omzet"],
    [
        [kota, v["transaksi"], v["item"], rupiah(v["omzet"])]
        for kota, v in sorted(per_kota.items(), key=lambda kv: kv[1]["omzet"], reverse=True)
    ],
)

cetak_tabel(
    "\nPerforma per produk:",
    ["Produk", "Transaksi", "Item", "Omzet"],
    [
        [nama, v["transaksi"], v["item"], rupiah(v["omzet"])]
        for nama, v in sorted(per_produk.items(), key=lambda kv: kv[1]["omzet"], reverse=True)
    ],
)

# ============================================================
print("\n=== 4. Menulis laporan ringkas ===")

# Laporan per kota dalam bentuk CSV
with open(FILE_LAPORAN_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["kota", "jumlah_transaksi", "total_item", "omzet"])
    for kota, v in sorted(per_kota.items(), key=lambda kv: kv[1]["omzet"], reverse=True):
        writer.writerow([kota, v["transaksi"], v["item"], v["omzet"]])

# Ringkasan keseluruhan dalam bentuk JSON
laporan = {
    "sumber": FILE_PENJUALAN.name,
    "jumlah_baris": len(data),
    "total_item": total_item,
    "total_omzet": total_omzet,
    "produk_terlaris": {"produk": terlaris_nama, **terlaris},
    "omzet_per_kota": {k: v["omzet"] for k, v in per_kota.items()},
    "omzet_per_produk": {k: v["omzet"] for k, v in per_produk.items()},
}
FILE_LAPORAN_JSON.write_text(json.dumps(laporan, indent=2, ensure_ascii=False), encoding="utf-8")

print("Laporan CSV  :", FILE_LAPORAN_CSV)
print("Laporan JSON :", FILE_LAPORAN_JSON)
print("\nCuplikan JSON:")
print(json.dumps({k: laporan[k] for k in ("jumlah_baris", "total_item", "total_omzet", "produk_terlaris")}, indent=2, ensure_ascii=False))
print("\nSelesai.")
