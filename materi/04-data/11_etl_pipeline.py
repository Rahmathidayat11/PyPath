"""
MODUL 04 - DATA & OTOMASI
File 11: ETL Pipeline - Extract, Transform, Load

Tujuan:
1. Extract: membuat data mentah yang sengaja kotor (whitespace, tanggal campur,
   duplikat, nilai kosong, angka negatif).
2. Transform: trim, normalisasi tanggal & kota, hapus duplikat, isi nilai kosong,
   validasi, dan hitung kolom turunan.
3. Load: menyimpan data bersih ke CSV + ringkasan ke JSON.
4. Mencetak metrik kualitas data sebelum dan sesudah proses.

Cara menjalankan:
    python 11_etl_pipeline.py
"""

import csv
import json
import random
import re
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "_output"
DIR_MENTAH = OUT / "mentah"
DIR_BERSIH = OUT / "bersih"
DIR_MENTAH.mkdir(parents=True, exist_ok=True)
DIR_BERSIH.mkdir(parents=True, exist_ok=True)

FILE_MENTAH = DIR_MENTAH / "transaksi_mentah.csv"
FILE_BERSIH = DIR_BERSIH / "transaksi_bersih.csv"
FILE_RINGKASAN = OUT / "ringkasan_etl.json"

HARGA_PRODUK = {
    "Laptop": 8500000,
    "Mouse": 150000,
    "Keyboard": 350000,
    "Monitor": 2200000,
    "Headset": 650000,
}
KOTA_ALIAS = {
    "jakarta": "Jakarta",
    "jkt": "Jakarta",
    "bandung": "Bandung",
    "bdg": "Bandung",
    "surabaya": "Surabaya",
    "sby": "Surabaya",
    "yogyakarta": "Yogyakarta",
    "jogja": "Yogyakarta",
    "medan": "Medan",
}
BULAN = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "mei": 5, "may": 5,
    "jun": 6, "jul": 7, "agu": 8, "aug": 8, "sep": 9, "okt": 10,
    "oct": 10, "nov": 11, "des": 12, "dec": 12,
}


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
print("=== 1. EXTRACT: membuat data mentah yang kotor ===")

rng = random.Random(2026)
produk_list = list(HARGA_PRODUK)
mentah = []

for i in range(34):
    produk = rng.choice(produk_list)
    mentah.append(
        {
            "id_transaksi": f"TRX-{i + 1:03d}",
            "tanggal": (date(2026, 1, 1) + timedelta(days=i)).isoformat(),
            "pelanggan": rng.choice(["Budi", "Sari", "Andi", "Dewi", "Rina"]),
            "produk": produk,
            "kota": rng.choice(["Jakarta", "Bandung", "Surabaya", "Yogyakarta", "Medan"]),
            "qty": str(rng.randint(1, 5)),
            "harga": str(HARGA_PRODUK[produk]),
        }
    )

# --- Suntikkan berbagai jenis "kotoran" ---
mentah[2]["kota"] = " bandung "          # spasi berlebih + huruf kecil
mentah[5]["kota"] = "JKT"                # alias tidak baku
mentah[8]["kota"] = "SURABAYA"           # huruf kapital semua
mentah[11]["pelanggan"] = "  Dewi  "     # spasi berlebih

mentah[3]["tanggal"] = "06/01/2026"      # dd/mm/yyyy
mentah[6]["tanggal"] = "09-01-2026"      # dd-mm-yyyy
mentah[9]["tanggal"] = "12 Jan 2026"     # nama bulan
mentah[14]["tanggal"] = "31/02/2026"     # tanggal mustahil
mentah[17]["tanggal"] = "kemarin"        # bukan tanggal

mentah[7]["qty"] = ""                    # kosong
mentah[13]["qty"] = "tiga"               # bukan angka
mentah[19]["harga"] = ""                 # kosong
mentah[21]["harga"] = "Rp 8.500.000"     # format mata uang
mentah[22]["qty"] = "-2"                 # qty negatif
mentah[24]["harga"] = "-150000"          # harga negatif
mentah[26]["produk"] = "   "             # produk kosong
mentah[28]["pelanggan"] = ""             # pelanggan kosong

# --- Duplikat persis ---
for indeks in (1, 9, 15):
    mentah.append(dict(mentah[indeks]))

KOLOM = ["id_transaksi", "tanggal", "pelanggan", "produk", "kota", "qty", "harga"]
with open(FILE_MENTAH, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=KOLOM)
    writer.writeheader()
    writer.writerows(mentah)

print("File mentah :", FILE_MENTAH)
print("Jumlah baris:", len(mentah))
cetak_tabel(
    "\nContoh 6 baris mentah:",
    ["ID", "Tanggal", "Pelanggan", "Produk", "Kota", "Qty", "Harga"],
    [[m["id_transaksi"], m["tanggal"], m["pelanggan"], m["produk"], m["kota"], m["qty"], m["harga"]] for m in mentah[:6]],
)

# ============================================================
print("\n=== 2. TRANSFORM: membersihkan & memvalidasi ===")


def parse_tanggal(teks):
    """Menerima beberapa format tanggal dan mengembalikan ISO YYYY-MM-DD."""
    if teks is None:
        return None
    t = str(teks).strip()
    if not t:
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(t, fmt).date().isoformat()
        except ValueError:
            continue
    cocok = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", t)
    if cocok and cocok.group(2).lower() in BULAN:
        try:
            return date(int(cocok.group(3)), BULAN[cocok.group(2).lower()], int(cocok.group(1))).isoformat()
        except ValueError:
            return None
    return None


def parse_angka(teks):
    """Mengubah 'Rp 8.500.000', '150000', '-2' menjadi angka; gagal -> None."""
    if teks is None:
        return None
    t = str(teks).strip().lower().replace("rp", "").replace(" ", "")
    if not t:
        return None
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    elif "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        angka = float(t)
    except ValueError:
        return None
    return int(angka) if angka.is_integer() else angka


def normalisasi_kota(teks):
    k = (teks or "").strip()
    if not k:
        return None
    return KOTA_ALIAS.get(k.lower(), k.title())


def transformasi(baris_mentah):
    bersih = []
    ditolak = []
    terlihat = set()
    jumlah_duplikat = 0

    for b in baris_mentah:
        baris = {
            "id_transaksi": (b.get("id_transaksi") or "").strip(),
            "tanggal": parse_tanggal(b.get("tanggal")),
            "pelanggan": (b.get("pelanggan") or "").strip().title() or "Tanpa Nama",
            "produk": (b.get("produk") or "").strip().title(),
            "kota": normalisasi_kota(b.get("kota")),
            "qty": parse_angka(b.get("qty")),
            "harga": parse_angka(b.get("harga")),
        }

        if not baris["kota"]:
            baris["kota"] = "TIDAK DIKETAHUI"

        # Deduplikasi berdasarkan seluruh nilai yang sudah dinormalisasi
        kunci = tuple(baris.values())
        if kunci in terlihat:
            jumlah_duplikat += 1
            continue
        terlihat.add(kunci)

        alasan = []
        if not baris["tanggal"]:
            alasan.append("tanggal tidak valid")
        if not baris["produk"]:
            alasan.append("produk kosong")
        if baris["qty"] is None or baris["qty"] <= 0:
            alasan.append("qty tidak valid")
        if baris["harga"] is None or baris["harga"] <= 0:
            alasan.append("harga tidak valid")

        if alasan:
            ditolak.append({"id": baris["id_transaksi"], "alasan": ", ".join(alasan)})
            continue

        baris["total"] = baris["qty"] * baris["harga"]
        bersih.append(baris)

    return bersih, ditolak, jumlah_duplikat


bersih, ditolak, jumlah_duplikat = transformasi(mentah)
bersih.sort(key=lambda b: b["id_transaksi"])

print(f"Duplikat dibuang : {jumlah_duplikat}")
print(f"Baris ditolak    : {len(ditolak)}")
if ditolak:
    print("Alasan penolakan:")
    for item in ditolak[:10]:
        print(f"  - {item['id']}: {item['alasan']}")

print(f"Baris bersih     : {len(bersih)}")
cetak_tabel(
    "\nContoh 6 baris bersih:",
    ["ID", "Tanggal", "Pelanggan", "Produk", "Kota", "Qty", "Harga", "Total"],
    [
        [b["id_transaksi"], b["tanggal"], b["pelanggan"], b["produk"], b["kota"], b["qty"], f"{b['harga']:,}", f"{b['total']:,}"]
        for b in bersih[:6]
    ],
)


# ============================================================
def metrik_mentah(rows):
    """Menghitung metrik kualitas pada data mentah (sebelum transformasi)."""
    total = len(rows)
    duplikat = total - len({tuple(sorted(r.items())) for r in rows})
    tanggal_buruk = qty_buruk = harga_buruk = 0
    produk_kosong = pelanggan_kosong = kota_kosong = 0

    for r in rows:
        qty = parse_angka(r.get("qty"))
        harga = parse_angka(r.get("harga"))
        if parse_tanggal(r.get("tanggal")) is None:
            tanggal_buruk += 1
        if not (isinstance(qty, (int, float)) and qty > 0):
            qty_buruk += 1
        if not (isinstance(harga, (int, float)) and harga > 0):
            harga_buruk += 1
        if not (r.get("produk") or "").strip():
            produk_kosong += 1
        if not (r.get("pelanggan") or "").strip():
            pelanggan_kosong += 1
        if not (r.get("kota") or "").strip():
            kota_kosong += 1

    return {
        "total_baris": total,
        "duplikat": duplikat,
        "tanggal_tidak_valid": tanggal_buruk,
        "qty_tidak_valid": qty_buruk,
        "harga_tidak_valid": harga_buruk,
        "produk_kosong": produk_kosong,
        "pelanggan_kosong": pelanggan_kosong,
        "kota_kosong": kota_kosong,
        "kota_unik": len({(r.get("kota") or "").strip() for r in rows}),
    }


def metrik_bersih(rows):
    return {
        "total_baris": len(rows),
        "duplikat": 0,
        "tanggal_tidak_valid": 0,
        "qty_tidak_valid": 0,
        "harga_tidak_valid": 0,
        "produk_kosong": 0,
        "pelanggan_kosong": 0,
        "kota_kosong": 0,
        "kota_unik": len({r["kota"] for r in rows}),
    }


sebelum = metrik_mentah(mentah)
sesudah = metrik_bersih(bersih)

label = {
    "total_baris": "Total baris",
    "duplikat": "Duplikat persis",
    "tanggal_tidak_valid": "Tanggal tidak valid",
    "qty_tidak_valid": "Qty tidak valid",
    "harga_tidak_valid": "Harga tidak valid",
    "produk_kosong": "Produk kosong",
    "pelanggan_kosong": "Pelanggan kosong",
    "kota_kosong": "Kota kosong",
    "kota_unik": "Kota unik",
}
cetak_tabel(
    "\n=== 3. METRIK KUALITAS DATA ===",
    ["Metrik", "Sebelum", "Sesudah"],
    [[teks, sebelum[kunci], sesudah[kunci]] for kunci, teks in label.items()],
)

# ============================================================
print("\n=== 4. LOAD: menyimpan hasil ===")

KOLOM_BERSIH = ["id_transaksi", "tanggal", "pelanggan", "produk", "kota", "qty", "harga", "total"]
with open(FILE_BERSIH, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=KOLOM_BERSIH)
    writer.writeheader()
    writer.writerows(bersih)

per_kota = {}
for b in bersih:
    agg = per_kota.setdefault(b["kota"], {"transaksi": 0, "item": 0, "omzet": 0})
    agg["transaksi"] += 1
    agg["item"] += b["qty"]
    agg["omzet"] += b["total"]

ringkasan = {
    "sumber_mentah": str(FILE_MENTAH.relative_to(BASE)),
    "hasil_bersih": str(FILE_BERSIH.relative_to(BASE)),
    "metrik_sebelum": sebelum,
    "metrik_sesudah": sesudah,
    "duplikat_dibuang": jumlah_duplikat,
    "baris_ditolak": ditolak,
    "alasan_penolakan": dict(Counter(item["alasan"] for item in ditolak)),
    "total_omzet": sum(b["total"] for b in bersih),
    "omzet_per_kota": {k: v["omzet"] for k, v in per_kota.items()},
}
FILE_RINGKASAN.write_text(json.dumps(ringkasan, indent=2, ensure_ascii=False), encoding="utf-8")

cetak_tabel(
    "\nOmzet per kota (setelah bersih):",
    ["Kota", "Transaksi", "Item", "Omzet"],
    [
        [kota, v["transaksi"], v["item"], f"Rp{v['omzet']:,}"]
        for kota, v in sorted(per_kota.items(), key=lambda kv: kv[1]["omzet"], reverse=True)
    ],
)

print("\nCSV bersih   :", FILE_BERSIH)
print("Ringkasan JSON:", FILE_RINGKASAN)
print(f"Total omzet  : Rp{ringkasan['total_omzet']:,}")
print("\nSelesai.")
