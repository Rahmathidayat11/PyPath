"""
MODUL 04 - DATA & OTOMASI
File 02: JSON Bersarang - Flatten, Grouping, Agregasi, Filter

Tujuan:
1. Menyimpan dan membaca data JSON bersarang (pesanan berisi items).
2. Flatten struktur bersarang menjadi baris datar siap analisis.
3. Grouping + agregasi (per kota, per produk) dan filter.
4. Menangani key yang hilang dengan aman tanpa error.
5. Mengonversi hasil flatten ke CSV.

Cara menjalankan:
    python 02_json_transformasi.py
"""

import csv
import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "_output"
OUT.mkdir(exist_ok=True)

FILE_NESTED = OUT / "pesanan_nested.json"
FILE_FLAT = OUT / "pesanan_flat.csv"
FILE_RINGKASAN = OUT / "ringkasan_pesanan.json"

# Data mentah: sebagian sengaja tidak lengkap untuk latihan penanganan key hilang
PESANAN = [
    {
        "id": "ORD-001",
        "tanggal": "2026-01-05",
        "status": "selesai",
        "pelanggan": {"nama": "Budi Santoso", "kota": "Bandung"},
        "items": [
            {"produk": "Laptop", "qty": 1, "harga": 8500000},
            {"produk": "Mouse", "qty": 2, "harga": 150000},
        ],
    },
    {
        "id": "ORD-002",
        "tanggal": "2026-01-06",
        "status": "selesai",
        "pelanggan": {"nama": "Sari Dewi", "kota": "Jakarta"},
        "items": [{"produk": "Monitor", "qty": 2, "harga": 2200000}],
    },
    {
        "id": "ORD-003",
        "tanggal": "2026-01-08",
        "status": "selesai",
        "pelanggan": {"nama": "Andi", "kota": "Surabaya"},
        "items": [
            {"produk": "Keyboard", "qty": 1, "harga": 350000},
            {"produk": "Headset", "qty": 1, "harga": 650000},
            {"produk": "Webcam", "qty": 1, "harga": 480000},
        ],
    },
    {
        "id": "ORD-004",
        "tanggal": "2026-01-09",
        "status": "selesai",
        "pelanggan": {"nama": "Rina"},  # key "kota" hilang
        "items": [{"produk": "Mouse", "qty": 3, "harga": 150000}],
    },
    {
        "id": "ORD-005",
        "tanggal": "2026-01-11",
        "status": "dibatalkan",
        "pelanggan": {"nama": "Tono", "kota": "Medan"},
        "items": [],  # pesanan tanpa item
    },
    {
        "id": "ORD-006",
        "tanggal": "2026-01-12",
        "status": "selesai",
        "pelanggan": {"nama": "Lina", "kota": "Bandung"},
        "items": [{"produk": "Laptop", "qty": 2}],  # key "harga" hilang
    },
    {
        "id": "ORD-007",
        "tanggal": "2026-01-14",
        "status": "selesai",
        "pelanggan": None,  # seluruh objek pelanggan hilang
        "items": [{"produk": "Headset", "qty": 1, "harga": 650000}],
    },
    {
        "id": "ORD-008",
        "tanggal": "2026-01-15",
        "status": "diproses",
        "pelanggan": {"nama": "Maya", "kota": "Jakarta"},
        # key "items" hilang sama sekali
    },
    {
        "id": "ORD-009",
        "tanggal": "2026-01-17",
        "status": "selesai",
        "pelanggan": {"nama": "Fajar", "kota": "Yogyakarta"},
        "items": [
            {"produk": "Monitor", "qty": 1, "harga": 2200000},
            {"produk": "Keyboard", "qty": 2, "harga": 350000},
        ],
    },
]


def cetak_tabel(judul, headers, rows):
    """Tabel ASCII sederhana: kolom pertama rata kiri, sisanya rata kanan."""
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
        isi = [(sel.ljust(w) if i == 0 else sel.rjust(w)) for i, (sel, w) in enumerate(zip(baris, lebar))]
        print("| " + " | ".join(isi) + " |")
    print(garis)


# ============================================================
print("=== 1. Menulis data JSON bersarang ===")
FILE_NESTED.write_text(json.dumps(PESANAN, indent=2, ensure_ascii=False), encoding="utf-8")
print("File JSON :", FILE_NESTED)
print("Jumlah pesanan :", len(PESANAN))

pesanan = json.loads(FILE_NESTED.read_text(encoding="utf-8"))

# ============================================================
print("\n=== 2. Flatten: pesanan + items -> baris datar ===")


def flatten(pesanan):
    """Mengubah struktur bersarang menjadi list of dict satu baris per item."""
    hasil = []
    for p in pesanan:
        pesanan_id = p.get("id", "TANPA-ID")
        tanggal = p.get("tanggal", "")
        status = p.get("status", "tidak diketahui")

        pelanggan = p.get("pelanggan") or {}
        nama = (pelanggan.get("nama") or "Tanpa Nama").strip()
        kota = (pelanggan.get("kota") or "TIDAK DIKETAHUI").strip()

        catatan_umum = []
        items = p.get("items")
        if items is None:
            catatan_umum.append("key items hilang")
            items = []

        if not items:
            catatan_umum.append("tanpa item")
            hasil.append(
                {
                    "id_pesanan": pesanan_id,
                    "tanggal": tanggal,
                    "nama_pelanggan": nama,
                    "kota": kota,
                    "status": status,
                    "produk": "-",
                    "qty": 0,
                    "harga": 0,
                    "subtotal": 0,
                    "catatan": "; ".join(catatan_umum),
                }
            )
            continue

        for item in items:
            catatan = list(catatan_umum)
            produk = (item.get("produk") or "(tanpa nama)").strip()

            qty = item.get("qty")
            if qty is None:
                qty = 0
                catatan.append("qty hilang")

            harga = item.get("harga")
            if harga is None:
                harga = 0
                catatan.append("harga hilang")

            hasil.append(
                {
                    "id_pesanan": pesanan_id,
                    "tanggal": tanggal,
                    "nama_pelanggan": nama,
                    "kota": kota,
                    "status": status,
                    "produk": produk,
                    "qty": qty,
                    "harga": harga,
                    "subtotal": qty * harga,
                    "catatan": "; ".join(catatan),
                }
            )
    return hasil


baris = flatten(pesanan)
print("Baris hasil flatten :", len(baris))
print("Baris dengan catatan (key hilang):", sum(1 for b in baris if b["catatan"]))

cetak_tabel(
    "\nSeluruh baris hasil flatten:",
    ["ID", "Kota", "Status", "Produk", "Qty", "Subtotal", "Catatan"],
    [
        [b["id_pesanan"], b["kota"], b["status"], b["produk"], b["qty"], f"{b['subtotal']:,}", b["catatan"] or "-"]
        for b in baris
    ],
)

# ============================================================
print("\n=== 3. Grouping & agregasi (hanya status selesai) ===")

selesai = [b for b in baris if b["status"] == "selesai"]

per_kota = {}
for b in selesai:
    agg = per_kota.setdefault(b["kota"], {"transaksi": set(), "item": 0, "omzet": 0})
    agg["transaksi"].add(b["id_pesanan"])
    agg["item"] += b["qty"]
    agg["omzet"] += b["subtotal"]

cetak_tabel(
    "\nAgregasi per kota:",
    ["Kota", "Transaksi", "Item", "Omzet"],
    [
        [kota, len(v["transaksi"]), v["item"], f"{v['omzet']:,}"]
        for kota, v in sorted(per_kota.items(), key=lambda kv: kv[1]["omzet"], reverse=True)
    ],
)

per_produk = {}
for b in selesai:
    if b["produk"] == "-":
        continue
    agg = per_produk.setdefault(b["produk"], {"qty": 0, "omzet": 0})
    agg["qty"] += b["qty"]
    agg["omzet"] += b["subtotal"]

cetak_tabel(
    "\nAgregasi per produk:",
    ["Produk", "Qty", "Omzet"],
    [
        [produk, v["qty"], f"{v['omzet']:,}"]
        for produk, v in sorted(per_produk.items(), key=lambda kv: kv[1]["omzet"], reverse=True)
    ],
)

# ============================================================
print("\n=== 4. Filter: item dengan subtotal >= Rp2.000.000 ===")

filtered = [b for b in selesai if b["subtotal"] >= 2_000_000]
print(f"Jumlah baris lolos filter: {len(filtered)} dari {len(selesai)} baris selesai")
cetak_tabel(
    "",
    ["ID", "Produk", "Qty", "Subtotal"],
    [[b["id_pesanan"], b["produk"], b["qty"], f"{b['subtotal']:,}"] for b in filtered[:8]],
)

# ============================================================
print("\n=== 5. Konversi ke CSV & ringkasan JSON ===")

with open(FILE_FLAT, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "id_pesanan", "tanggal", "nama_pelanggan", "kota", "status",
            "produk", "qty", "harga", "subtotal", "catatan",
        ],
    )
    writer.writeheader()
    writer.writerows(baris)

status_count = Counter(p.get("status", "tidak diketahui") for p in pesanan)

ringkasan = {
    "jumlah_pesanan": len(pesanan),
    "jumlah_baris_flatten": len(baris),
    "jumlah_baris_bermasalah": sum(1 for b in baris if b["catatan"]),
    "status_pesanan": dict(status_count),
    "omzet_selesai": sum(b["subtotal"] for b in selesai),
    "omzet_per_kota": {kota: v["omzet"] for kota, v in per_kota.items()},
    "omzet_per_produk": {produk: v["omzet"] for produk, v in per_produk.items()},
    "contoh_baris_bermasalah": [
        {"id": b["id_pesanan"], "catatan": b["catatan"]}
        for b in baris
        if b["catatan"]
    ][:5],
}
FILE_RINGKASAN.write_text(json.dumps(ringkasan, indent=2, ensure_ascii=False), encoding="utf-8")

print("CSV hasil flatten :", FILE_FLAT)
print("Ringkasan JSON    :", FILE_RINGKASAN)
print("\nCuplikan ringkasan:")
print(json.dumps({k: ringkasan[k] for k in ("jumlah_pesanan", "jumlah_baris_flatten", "jumlah_baris_bermasalah")}, indent=2))
print("\nSelesai.")
