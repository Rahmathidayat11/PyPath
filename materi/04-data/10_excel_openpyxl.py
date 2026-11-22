"""
MODUL 04 - DATA & OTOMASI
File 10: Excel - Menulis & Membaca File XLSX dengan openpyxl

Tujuan:
1. Menulis data ke file Excel (.xlsx) beserta header berwarna dan format angka.
2. Membuat sheet ringkasan agregasi per kota.
3. Membaca kembali file Excel untuk memverifikasi isinya.
4. Jika openpyxl tidak terpasang: fallback ke CSV + instruksi install.

Cara menjalankan:
    python 10_excel_openpyxl.py

Install opsional:
    pip install openpyxl
"""

import csv
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)

FILE_XLSX = OUT / "laporan_produk.xlsx"
FILE_CSV = OUT / "laporan_produk.csv"

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    ADA_OPENPYXL = True
except ImportError:
    ADA_OPENPYXL = False

HARGA = {
    "Laptop": 8500000,
    "Mouse": 150000,
    "Keyboard": 350000,
    "Monitor": 2200000,
    "Headset": 650000,
}

DATA = [
    ["INV-001", "Laptop", "Jakarta", 2, HARGA["Laptop"]],
    ["INV-002", "Mouse", "Bandung", 5, HARGA["Mouse"]],
    ["INV-003", "Keyboard", "Surabaya", 3, HARGA["Keyboard"]],
    ["INV-004", "Monitor", "Jakarta", 1, HARGA["Monitor"]],
    ["INV-005", "Headset", "Medan", 4, HARGA["Headset"]],
    ["INV-006", "Laptop", "Bandung", 1, HARGA["Laptop"]],
    ["INV-007", "Mouse", "Yogyakarta", 8, HARGA["Mouse"]],
    ["INV-008", "Monitor", "Surabaya", 2, HARGA["Monitor"]],
    ["INV-009", "Keyboard", "Jakarta", 4, HARGA["Keyboard"]],
    ["INV-010", "Headset", "Jakarta", 2, HARGA["Headset"]],
    ["INV-011", "Laptop", "Medan", 1, HARGA["Laptop"]],
    ["INV-012", "Mouse", "Jakarta", 10, HARGA["Mouse"]],
    ["INV-013", "Monitor", "Bandung", 1, HARGA["Monitor"]],
    ["INV-014", "Keyboard", "Yogyakarta", 2, HARGA["Keyboard"]],
]
for baris in DATA:
    baris.append(baris[3] * baris[4])   # kolom total

HEADERS = ["ID", "Produk", "Kota", "Qty", "Harga", "Total"]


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


print("=== Status library ===")
print("openpyxl terpasang:", ADA_OPENPYXL)

if ADA_OPENPYXL:
    # ========================================================
    print("\n=== 1. Menulis file XLSX ===")
    wb = Workbook()
    ws = wb.active
    ws.title = "Penjualan"

    ws.append(HEADERS)
    for baris in DATA:
        ws.append(baris)

    # Total keseluruhan
    total_qty = sum(b[3] for b in DATA)
    total_omzet = sum(b[5] for b in DATA)
    ws.append(["TOTAL", "", "", total_qty, "", total_omzet])

    # Styling header
    header_fill = PatternFill("solid", fgColor="1F4E78")
    header_font = Font(bold=True, color="FFFFFF")
    tipis = Side(style="thin", color="BFBFBF")
    border = Border(left=tipis, right=tipis, top=tipis, bottom=tipis)

    for sel in ws[1]:
        sel.fill = header_fill
        sel.font = header_font
        sel.alignment = Alignment(horizontal="center", vertical="center")
        sel.border = border

    # Format angka & border untuk data
    for baris in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=6):
        for sel in baris:
            sel.border = border
            if sel.column_letter in ("E", "F"):
                sel.number_format = "#,##0"

    for sel in ws[ws.max_row]:
        sel.font = Font(bold=True)

    # Lebar kolom agar nyaman dibaca
    for kolom, lebar in {"A": 12, "B": 12, "C": 14, "D": 8, "E": 14, "F": 16}.items():
        ws.column_dimensions[kolom].width = lebar

    ws.freeze_panes = "A2"

    # Sheet ringkasan per kota
    ws_ringkasan = wb.create_sheet("Ringkasan")
    ws_ringkasan.append(["Kota", "Transaksi", "Total Qty", "Omzet"])

    per_kota = defaultdict(lambda: {"transaksi": 0, "qty": 0, "omzet": 0})
    for b in DATA:
        agg = per_kota[b[2]]
        agg["transaksi"] += 1
        agg["qty"] += b[3]
        agg["omzet"] += b[5]

    for kota, agg in sorted(per_kota.items(), key=lambda kv: kv[1]["omzet"], reverse=True):
        ws_ringkasan.append([kota, agg["transaksi"], agg["qty"], agg["omzet"]])

    for sel in ws_ringkasan[1]:
        sel.fill = header_fill
        sel.font = header_font
    for baris in ws_ringkasan.iter_rows(min_row=2, min_col=4, max_col=4):
        for sel in baris:
            sel.number_format = "#,##0"
    ws_ringkasan.column_dimensions["A"].width = 16
    ws_ringkasan.column_dimensions["D"].width = 16

    wb.save(FILE_XLSX)

    ukuran_kb = FILE_XLSX.stat().st_size / 1024
    print("File XLSX disimpan:", FILE_XLSX)
    print(f"Ukuran file        : {ukuran_kb:.1f} KB")
    print("Sheet              :", wb.sheetnames)

    # ========================================================
    print("\n=== 2. Membaca kembali file XLSX ===")
    wb_baca = load_workbook(FILE_XLSX, read_only=True, data_only=True)
    ws_baca = wb_baca["Penjualan"]
    print("Sheet terbaca :", wb_baca.sheetnames)
    print(f"Dimensi       : {ws_baca.max_row} baris x {ws_baca.max_column} kolom")

    baris_baca = list(ws_baca.iter_rows(values_only=True))
    cetak_tabel(
        "\n5 baris pertama:",
        list(baris_baca[0]),
        [list(r) for r in baris_baca[1:6]],
    )
    print("\nBaris terakhir (total):", baris_baca[-1])

    # Baca sheet Ringkasan SEBELUM workbook ditutup
    baris_ringkasan = [
        [r[0], r[1], r[2], f"Rp{r[3]:,}"]
        for r in wb_baca["Ringkasan"].iter_rows(min_row=2, values_only=True)
    ]
    wb_baca.close()

    cetak_tabel(
        "\nRingkasan per kota (dari file):",
        ["Kota", "Transaksi", "Qty", "Omzet"],
        baris_ringkasan,
    )

else:
    # ========================================================
    print("\n[!] openpyxl tidak terpasang.")
    print("    Install dengan: pip install openpyxl")
    print("    Sementara itu, data disimpan sebagai CSV.\n")

    with open(FILE_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS)
        writer.writerows(DATA)

    print("File CSV disimpan:", FILE_CSV)
    print("Jumlah baris     :", len(DATA))

    print("\n=== 2. Membaca kembali file CSV ===")
    with open(FILE_CSV, newline="", encoding="utf-8") as f:
        pembaca = csv.DictReader(f)
        print("Kolom:", pembaca.fieldnames)
        isi = list(pembaca)

    cetak_tabel(
        "\n5 baris pertama:",
        HEADERS,
        [
            [r["ID"], r["Produk"], r["Kota"], r["Qty"], f"Rp{int(r['Harga']):,}", f"Rp{int(r['Total']):,}"]
            for r in isi[:5]
        ],
    )
    total = sum(int(r["Total"]) for r in isi)
    print(f"\nTotal omzet: Rp{total:,}")

print("\nSelesai.")
