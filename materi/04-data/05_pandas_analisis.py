"""
MODUL 04 - DATA & OTOMASI
File 05: Analisis Data dengan pandas

Tujuan:
1. Membuat CSV contoh yang mengandung nilai kosong dan duplikat.
2. Membaca CSV menjadi DataFrame.
3. Menangani missing value, menghapus duplikat, dan menambah kolom turunan.
4. Groupby + agregasi, sorting, dan filtering.
5. Jika pandas tidak terpasang: hitung manual dengan csv + instruksi install.

Cara menjalankan:
    python 05_pandas_analisis.py

Install opsional:
    pip install pandas
"""

import csv
import random
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)

FILE_CSV = OUT / "penjualan_pandas.csv"
FILE_HASIL = OUT / "analisis_pandas.csv"

try:
    import pandas as pd
    ADA_PANDAS = True
except ImportError:
    pd = None
    ADA_PANDAS = False

HARGA = {
    "Laptop": 8500000,
    "Mouse": 150000,
    "Keyboard": 350000,
    "Monitor": 2200000,
    "Headset": 650000,
}
KOTA = ["Jakarta", "Bandung", "Surabaya", "Yogyakarta", "Medan"]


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
print("=== 1. Membuat CSV contoh (dengan data kotor) ===")

rng = random.Random(7)
baris_csv = []
for i in range(30):
    produk = rng.choice(list(HARGA))
    # Sebagian kota dan rating sengaja kosong
    kota = rng.choice(KOTA + ["", ""])
    rating = rng.choice(["4.0", "4.5", "5.0", "3.5", ""])
    baris_csv.append(
        {
            "id": f"INV-{i + 1:04d}",
            "produk": produk,
            "kota": kota,
            "qty": str(rng.randint(1, 5)),
            "harga": str(HARGA[produk]),
            "rating": rating,
        }
    )

# Tambah satu baris duplikat persis
baris_csv.append(dict(baris_csv[0]))

with open(FILE_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "produk", "kota", "qty", "harga", "rating"])
    writer.writeheader()
    writer.writerows(baris_csv)

print("CSV dibuat   :", FILE_CSV)
print("Jumlah baris :", len(baris_csv), "(termasuk 1 duplikat)")

# ============================================================
if ADA_PANDAS:
    print("\n=== 2. Membaca CSV dengan pandas ===")
    df = pd.read_csv(FILE_CSV)

    print(f"Shape : {df.shape[0]} baris x {df.shape[1]} kolom")
    print("\nTipe data:")
    print(df.dtypes.to_string())

    print("\n5 baris pertama:")
    print(df.head().to_string(index=False))

    print("\nJumlah nilai hilang per kolom:")
    print(df.isna().sum().to_string())

    # ========================================================
    print("\n=== 3. Membersihkan data ===")
    df_bersih = df.copy()

    # Isi kota kosong dengan label khusus
    df_bersih["kota"] = df_bersih["kota"].fillna("TIDAK DIKETAHUI")

    # Isi rating kosong dengan median rating
    median_rating = df_bersih["rating"].median()
    df_bersih["rating"] = df_bersih["rating"].fillna(median_rating)

    # Hapus duplikat
    sebelum = len(df_bersih)
    df_bersih = df_bersih.drop_duplicates()
    print(f"Duplikat dihapus : {sebelum - len(df_bersih)}")
    print(f"Median rating    : {median_rating:.2f}")
    print(f"Baris bersih     : {len(df_bersih)}")

    # Kolom turunan
    df_bersih["omzet"] = df_bersih["qty"] * df_bersih["harga"]

    # ========================================================
    print("\n=== 4. Groupby + agregasi per kota ===")
    grup = (
        df_bersih.groupby("kota")
        .agg(
            jumlah_transaksi=("id", "count"),
            total_item=("qty", "sum"),
            omzet=("omzet", "sum"),
            rating_rata=("rating", "mean"),
        )
        .reset_index()
        .sort_values("omzet", ascending=False)
    )
    print(grup.to_string(index=False, formatters={"omzet": lambda v: f"{v:,.0f}", "rating_rata": lambda v: f"{v:.2f}"}))

    # ========================================================
    print("\n=== 5. Filter: kota dengan omzet > Rp10.000.000 ===")
    besar = grup[grup["omzet"] > 10_000_000]
    print(f"Jumlah kota yang lolos: {len(besar)}")
    if len(besar):
        print(besar[["kota", "omzet"]].to_string(index=False, formatters={"omzet": lambda v: f"{v:,.0f}"}))

    # ========================================================
    print("\n=== 6. Sort + simpan hasil ===")
    grup.to_csv(FILE_HASIL, index=False)
    print("Hasil agregasi disimpan:", FILE_HASIL)

    print("\nTop 5 transaksi terbesar:")
    top = df_bersih.sort_values("omzet", ascending=False).head(5)
    print(top[["id", "produk", "kota", "qty", "omzet"]].to_string(index=False, formatters={"omzet": lambda v: f"{v:,.0f}"}))

else:
    # ========================================================
    print("\n[!] pandas tidak terpasang.")
    print("    Install dengan: pip install pandas")
    print("    Sementara itu, analisis dihitung manual memakai modul csv.\n")

    with open(FILE_CSV, newline="", encoding="utf-8") as f:
        data = list(csv.DictReader(f))

    print("=== 2. Data mentah (manual) ===")
    print(f"Jumlah baris : {len(data)}")
    print("Kolom        :", list(data[0].keys()))

    missing = {
        kolom: sum(1 for b in data if not (b.get(kolom) or "").strip())
        for kolom in ("kota", "rating")
    }
    print("Nilai hilang :", missing)

    print("\n=== 3. Membersihkan data ===")
    penghitung_duplikat = {}
    bersih = []
    for b in data:
        kunci = tuple(b.items())
        if kunci in penghitung_duplikat:
            continue
        penghitung_duplikat[kunci] = True
        bersih.append(dict(b))

    rating_angka = [float(b["rating"]) for b in bersih if b["rating"].strip()]
    rating_angka.sort()
    n = len(rating_angka)
    median_rating = (rating_angka[n // 2] if n % 2 else (rating_angka[n // 2 - 1] + rating_angka[n // 2]) / 2)

    for b in bersih:
        b["qty"] = int(b["qty"])
        b["harga"] = int(b["harga"])
        if not b["kota"].strip():
            b["kota"] = "TIDAK DIKETAHUI"
        b["rating"] = float(b["rating"]) if b["rating"].strip() else median_rating
        b["omzet"] = b["qty"] * b["harga"]

    print(f"Duplikat dihapus : {len(data) - len(bersih)}")
    print(f"Median rating    : {median_rating:.2f}")
    print(f"Baris bersih     : {len(bersih)}")

    print("\n=== 4. Agregasi per kota (manual) ===")
    grup = defaultdict(lambda: {"transaksi": 0, "item": 0, "omzet": 0, "rating": []})
    for b in bersih:
        g = grup[b["kota"]]
        g["transaksi"] += 1
        g["item"] += b["qty"]
        g["omzet"] += b["omzet"]
        g["rating"].append(b["rating"])

    urut = sorted(grup.items(), key=lambda kv: kv[1]["omzet"], reverse=True)
    cetak_tabel(
        "",
        ["Kota", "Transaksi", "Item", "Omzet", "Rating"],
        [
            [kota, v["transaksi"], v["item"], f"{v['omzet']:,.0f}", f"{sum(v['rating']) / len(v['rating']):.2f}"]
            for kota, v in urut
        ],
    )

    print("\n=== 5. Filter omzet > Rp10.000.000 ===")
    besar = [(kota, v) for kota, v in urut if v["omzet"] > 10_000_000]
    for kota, v in besar:
        print(f"  {kota}: Rp{v['omzet']:,.0f}")
    print("Jumlah kota yang lolos:", len(besar))

    print("\n=== 6. Simpan hasil ===")
    with open(FILE_HASIL, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["kota", "jumlah_transaksi", "total_item", "omzet", "rating_rata"])
        for kota, v in urut:
            writer.writerow([kota, v["transaksi"], v["item"], v["omzet"], round(sum(v["rating"]) / len(v["rating"]), 2)])
    print("Hasil agregasi disimpan:", FILE_HASIL)

print("\nSelesai.")
