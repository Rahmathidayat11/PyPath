"""
MODUL 04 - DATA & OTOMASI
File 12: Data Quality - Pemeriksaan Kualitas Data

Tujuan:
1. Menyediakan fungsi pemeriksaan: duplikat, missing value, tipe salah,
   outlier (IQR), dan rentang nilai tidak valid.
2. Menjalankan semua pemeriksaan pada dataset contoh yang sengaja bermasalah.
3. Menghasilkan laporan terstruktur (JSON) + skor kualitas data.

Cara menjalankan:
    python 12_data_quality.py
"""

import json
import statistics
from collections import Counter
from pathlib import Path

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)
FILE_LAPORAN = OUT / "laporan_kualitas.json"

# Dataset contoh dengan berbagai masalah kualitas data
DATA = [
    {"id": 1, "nama": "Budi",  "umur": 25,           "kota": "Jakarta",    "harga": 150000,    "qty": 2},
    {"id": 2, "nama": "Sari",  "umur": "28",         "kota": "Bandung",    "harga": 220000,    "qty": 1},
    {"id": 3, "nama": "Andi",  "umur": 32,           "kota": "Surabaya",   "harga": 175000,    "qty": 3},
    {"id": 4, "nama": None,    "umur": 29,           "kota": "Jakarta",    "harga": 300000,    "qty": 2},
    {"id": 5, "nama": "Rina",  "umur": 41,           "kota": "   ",        "harga": 250000,    "qty": 1},
    {"id": 6, "nama": "Joko",  "umur": 29,           "kota": "Medan",      "harga": 999999999, "qty": 1},
    {"id": 7, "nama": "Tono",  "umur": 200,          "kota": "Jakarta",    "harga": 150000,    "qty": 2},
    {"id": 8, "nama": "Lina",  "umur": 35,           "kota": "Bandung",    "harga": 180000,    "qty": -5},
    {"id": 9, "nama": "Budi",  "umur": 25,           "kota": "Jakarta",    "harga": 150000,    "qty": 2},
    {"id": 10, "nama": "Maya", "umur": "tiga puluh", "kota": "Jakarta",    "harga": 210000,    "qty": 1},
    {"id": 11, "nama": "Fajar", "umur": 27,          "kota": "Yogyakarta", "harga": 160000,    "qty": 2},
    {"id": 12, "nama": "Nia",  "umur": 31,           "kota": "Medan",      "harga": "",        "qty": 1},
    {"id": 13, "nama": "Andi", "umur": 32,           "kota": "Surabaya",   "harga": 175000,    "qty": 3},
    {"id": 14, "nama": "Citra", "umur": 24,          "kota": "Bandung",    "harga": 190000,    "qty": 0},
    {"id": 15, "nama": "Bayu", "umur": 45,           "kota": "Jakarta",    "harga": 250000,    "qty": 4},
    {"id": 16, "nama": None,   "umur": 38,           "kota": "Surabaya",   "harga": 230000,    "qty": 2},
]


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
# Fungsi-fungsi pemeriksaan kualitas data
# ============================================================

def cek_duplikat(baris, kolom_kunci=("id",)):
    """Mendeteksi kombinasi nilai kunci yang muncul lebih dari sekali.

    kolom_kunci boleh berupa satu nama kolom (str) atau beberapa kolom
    (list/tuple). Untuk mendeteksi duplikat ISI, pakai kolom bisnis tanpa
    'id', karena baris duplikat biasanya tetap punya id berbeda.
    """
    if isinstance(kolom_kunci, str):
        kolom_kunci = (kolom_kunci,)
    hitung = Counter(tuple(b.get(k) for k in kolom_kunci) for b in baris)
    duplikat = [
        {"nilai": " | ".join(str(v) for v in kunci), "jumlah": jumlah}
        for kunci, jumlah in sorted(hitung.items(), key=lambda kv: str(kv[0]))
        if jumlah > 1
    ]
    return {
        "nama": "duplikat",
        "deskripsi": "Kombinasi nilai " + ", ".join(kolom_kunci) + " yang muncul lebih dari sekali",
        "jumlah_temuan": sum(item["jumlah"] - 1 for item in duplikat),
        "lulus": not duplikat,
        "detail": duplikat,
    }


def cek_missing(baris, kolom_wajib):
    """Menghitung nilai kosong (None atau string kosong/spasi) per kolom."""
    rincian = {}
    total = 0
    for kolom in kolom_wajib:
        kosong = sum(1 for b in baris if b.get(kolom) is None or str(b.get(kolom)).strip() == "")
        rincian[kolom] = kosong
        total += kosong
    return {
        "nama": "missing value",
        "deskripsi": "Nilai kosong pada kolom wajib",
        "jumlah_temuan": total,
        "lulus": total == 0,
        "detail": rincian,
    }


def cek_tipe(baris, skema):
    """Memeriksa apakah tipe data sesuai skema. Nilai kosong dilewati."""
    temuan = []
    for indeks, b in enumerate(baris, start=1):
        for kolom, tipe in skema.items():
            nilai = b.get(kolom)
            if nilai is None or str(nilai).strip() == "":
                continue
            if isinstance(nilai, bool) or not isinstance(nilai, tipe):
                nama_tipe = "/".join(t.__name__ for t in tipe) if isinstance(tipe, tuple) else tipe.__name__
                temuan.append(
                    {
                        "baris": indeks,
                        "id": b.get("id"),
                        "kolom": kolom,
                        "nilai": repr(nilai),
                        "seharusnya": nama_tipe,
                    }
                )
    return {
        "nama": "tipe data salah",
        "deskripsi": "Nilai tidak sesuai tipe yang diharapkan",
        "jumlah_temuan": len(temuan),
        "lulus": not temuan,
        "detail": temuan,
    }


def cek_outlier(baris, kolom):
    """Mendeteksi outlier dengan aturan 1.5 x IQR."""
    nilai = [
        b[kolom]
        for b in baris
        if isinstance(b.get(kolom), (int, float)) and not isinstance(b.get(kolom), bool)
    ]
    if len(nilai) < 4:
        return {
            "nama": f"outlier {kolom}",
            "deskripsi": "Data terlalu sedikit untuk analisis IQR",
            "jumlah_temuan": 0,
            "lulus": True,
            "detail": [],
        }

    q1, _, q3 = statistics.quantiles(nilai, n=4, method="inclusive")
    iqr = q3 - q1
    batas_bawah = q1 - 1.5 * iqr
    batas_atas = q3 + 1.5 * iqr

    temuan = [
        {"id": b.get("id"), kolom: b[kolom]}
        for b in baris
        if isinstance(b.get(kolom), (int, float))
        and not isinstance(b.get(kolom), bool)
        and (b[kolom] < batas_bawah or b[kolom] > batas_atas)
    ]
    return {
        "nama": f"outlier {kolom}",
        "deskripsi": f"Nilai di luar batas IQR ({batas_bawah:.0f} - {batas_atas:.0f})",
        "jumlah_temuan": len(temuan),
        "lulus": not temuan,
        "detail": temuan,
    }


def cek_rentang(baris, aturan):
    """Memeriksa nilai yang berada di luar rentang wajar."""
    temuan = []
    for b in baris:
        for kolom, (minimum, maksimum) in aturan.items():
            nilai = b.get(kolom)
            if isinstance(nilai, (int, float)) and not isinstance(nilai, bool):
                if nilai < minimum or nilai > maksimum:
                    temuan.append(
                        {
                            "id": b.get("id"),
                            "kolom": kolom,
                            "nilai": nilai,
                            "rentang_valid": f"{minimum} - {maksimum}",
                        }
                    )
    return {
        "nama": "rentang tidak valid",
        "deskripsi": "Nilai di luar rentang yang diizinkan",
        "jumlah_temuan": len(temuan),
        "lulus": not temuan,
        "detail": temuan,
    }


# ============================================================
print("=== 1. Dataset yang diperiksa ===")
print("Jumlah baris:", len(DATA))
cetak_tabel(
    "",
    ["ID", "Nama", "Umur", "Kota", "Harga", "Qty"],
    [[b["id"], b["nama"], b["umur"], b["kota"], b["harga"], b["qty"]] for b in DATA],
)

print("\n=== 2. Menjalankan pemeriksaan ===")

SKEMA = {"umur": int, "harga": (int, float), "qty": int}
ATURAN_RENTANG = {
    "umur": (0, 120),
    "qty": (1, 100),
    "harga": (1000, 100_000_000),
}

pemeriksaan = [
    # Duplikat isi: 'id' sengaja tidak diikutkan karena tiap baris punya id sendiri.
    cek_duplikat(DATA, ["nama", "umur", "kota", "harga", "qty"]),
    cek_missing(DATA, ["nama", "kota", "harga"]),
    cek_tipe(DATA, SKEMA),
    cek_outlier(DATA, "harga"),
    cek_rentang(DATA, ATURAN_RENTANG),
]

for hasil in pemeriksaan:
    print(f"\n- {hasil['nama']}: {hasil['jumlah_temuan']} temuan ({'LULUS' if hasil['lulus'] else 'GAGAL'})")
    if isinstance(hasil["detail"], dict):
        for kolom, jumlah in hasil["detail"].items():
            print(f"    {kolom}: {jumlah}")
    else:
        for item in hasil["detail"][:5]:
            print("   ", item)
        if len(hasil["detail"]) > 5:
            print(f"    ... dan {len(hasil['detail']) - 5} temuan lain")

# ============================================================
print("\n=== 3. Laporan terstruktur ===")

cetak_tabel(
    "",
    ["Pemeriksaan", "Temuan", "Status"],
    [[h["nama"], h["jumlah_temuan"], "LULUS" if h["lulus"] else "GAGAL"] for h in pemeriksaan],
)

gagal = [h for h in pemeriksaan if not h["lulus"]]
skor = max(0, 100 - 12 * len(gagal))
status_keseluruhan = "BAIK" if not gagal else "PERLU DIBERSIHKAN"

print(f"\nPemeriksaan gagal : {len(gagal)} dari {len(pemeriksaan)}")
print(f"Skor kualitas     : {skor}/100")
print(f"Status keseluruhan: {status_keseluruhan}")

laporan = {
    "jumlah_baris": len(DATA),
    "jumlah_kolom": len(DATA[0]),
    "pemeriksaan": pemeriksaan,
    "jumlah_pemeriksaan_gagal": len(gagal),
    "skor_kualitas": skor,
    "status_keseluruhan": status_keseluruhan,
}
FILE_LAPORAN.write_text(json.dumps(laporan, indent=2, ensure_ascii=False), encoding="utf-8")

print("\nLaporan disimpan:", FILE_LAPORAN)
print("\nSelesai.")
