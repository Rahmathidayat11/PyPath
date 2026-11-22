"""
MODUL 04 - DATA & OTOMASI
File 03: Statistika Dasar dengan Modul statistics (Standard Library)

Tujuan:
1. Menghitung mean, median, modus, standar deviasi, dan varians.
2. Menghitung korelasi sederhana antara dua variabel.
3. Mendeteksi outlier memakai metode IQR (Interquartile Range).
4. Memahami arti tiap ukuran dan kapan ukuran itu menyesatkan.

Cara menjalankan:
    python 03_statistika_stdlib.py
"""

import json
import random
import statistics
from pathlib import Path

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)
FILE_LAPORAN = OUT / "laporan_statistika.json"

# Data penjualan harian dalam ribuan rupiah.
# Nilai 1300 sengaja muncul paling sering agar modus punya arti.
penjualan = [
    1200, 1350, 1400, 1250, 1300, 1450,
    1500, 1300, 1250, 1350, 1400, 1550,
    1300, 1200, 1450, 1500, 1350, 1400,
    1250, 1300, 1600, 1550, 1450, 1350,
    1400, 1300, 1500, 1650, 1250, 1300,
]

# Dua hari dengan penjualan sangat tinggi (calon outlier)
data = penjualan + [4200, 4800]

# Biaya iklan harian (juta rupiah), dibuat berkorelasi dengan penjualan
rng = random.Random(11)
iklan = [round(p / 100 + rng.uniform(-1.5, 1.5), 2) for p in penjualan]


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
print("=== 1. Data ===")
print("Jumlah observasi :", len(data))
print("Data penjualan   :", data)
print("Biaya iklan      :", iklan)

# ============================================================
print("\n=== 2. Ukuran pemusatan (central tendency) ===")

rata_rata = statistics.mean(data)
median = statistics.median(data)
modus = statistics.mode(data)
semua_modus = statistics.multimode(data)

print(f"mean   = {rata_rata:.2f}  -> rata-rata aritmetika; mudah terpengaruh outlier")
print(f"median = {median:.2f}  -> nilai tengah setelah diurutkan; tahan outlier")
print(f"modus  = {modus}  -> nilai yang paling sering muncul")
print(f"multimode = {semua_modus}")

# Membuktikan mean sensitif terhadap outlier
tanpa_outlier = [x for x in data if x < 3000]
print(f"\nmean tanpa outlier = {statistics.mean(tanpa_outlier):.2f}")
print(f"median tanpa outlier = {statistics.median(tanpa_outlier):.2f}")
print("Selisih mean cukup besar, sedangkan median hampir tidak berubah.")

# ============================================================
print("\n=== 3. Ukuran penyebaran (dispersion) ===")

stdev = statistics.stdev(data)          # sampel (n-1)
varians = statistics.variance(data)     # sampel
stdev_populasi = statistics.pstdev(data)

print(f"stdev (sampel)    = {stdev:.2f}  -> rata-rata jarak nilai dari mean")
print(f"varians (sampel)  = {varians:.2f}  -> kuadrat dari stdev")
print(f"stdev (populasi)  = {stdev_populasi:.2f}")
print(f"rentang           = {max(data) - min(data)} (max - min)")
print("Semakin besar stdev, semakin lebar sebaran datanya.")

# ============================================================
print("\n=== 4. Korelasi sederhana ===")

korelasi = statistics.correlation(iklan, penjualan)
print(f"korelasi(iklan, penjualan) = {korelasi:.4f}")

if korelasi > 0.7:
    kesimpulan = "korelasi positif kuat"
elif korelasi > 0.3:
    kesimpulan = "korelasi positif sedang"
elif korelasi > -0.3:
    kesimpulan = "korelasi lemah / tidak jelas"
else:
    kesimpulan = "korelasi negatif"
print("Interpretasi:", kesimpulan)
print("Catatan: korelasi bukan bukti sebab-akibat.")

# ============================================================
print("\n=== 5. Deteksi outlier dengan IQR ===")

q1, q2, q3 = statistics.quantiles(data, n=4, method="inclusive")
iqr = q3 - q1
batas_bawah = q1 - 1.5 * iqr
batas_atas = q3 + 1.5 * iqr
outlier = sorted(x for x in data if x < batas_bawah or x > batas_atas)

print(f"Q1          = {q1:.2f}")
print(f"Q2 (median) = {q2:.2f}")
print(f"Q3          = {q3:.2f}")
print(f"IQR         = {iqr:.2f}")
print(f"Batas bawah = Q1 - 1.5*IQR = {batas_bawah:.2f}")
print(f"Batas atas  = Q3 + 1.5*IQR = {batas_atas:.2f}")
print("Outlier     =", outlier)

# ============================================================
print("\n=== 6. Ringkasan dalam tabel ===")

cetak_tabel(
    "Ukuran statistik:",
    ["Ukuran", "Nilai", "Keterangan"],
    [
        ["mean", f"{rata_rata:.2f}", "rata-rata, sensitif outlier"],
        ["median", f"{median:.2f}", "nilai tengah, tahan outlier"],
        ["modus", f"{modus}", "paling sering muncul"],
        ["stdev", f"{stdev:.2f}", "sebaran data (sampel)"],
        ["varians", f"{varians:.2f}", "kuadrat stdev"],
        ["min", f"{min(data)}", "nilai terkecil"],
        ["max", f"{max(data)}", "nilai terbesar"],
        ["Q1", f"{q1:.2f}", "kuartil pertama"],
        ["Q3", f"{q3:.2f}", "kuartil ketiga"],
        ["IQR", f"{iqr:.2f}", "Q3 - Q1"],
        ["korelasi", f"{korelasi:.4f}", "iklan vs penjualan"],
        ["outlier", f"{len(outlier)}", ", ".join(str(x) for x in outlier)],
    ],
)

laporan = {
    "jumlah_observasi": len(data),
    "mean": rata_rata,
    "median": median,
    "modus": modus,
    "stdev_sampel": stdev,
    "varians_sampel": varians,
    "min": min(data),
    "max": max(data),
    "q1": q1,
    "q3": q3,
    "iqr": iqr,
    "batas_bawah": batas_bawah,
    "batas_atas": batas_atas,
    "outlier": outlier,
    "korelasi_iklan_penjualan": korelasi,
}
FILE_LAPORAN.write_text(json.dumps(laporan, indent=2, ensure_ascii=False), encoding="utf-8")

print("\nLaporan disimpan:", FILE_LAPORAN)
print("Selesai.")
