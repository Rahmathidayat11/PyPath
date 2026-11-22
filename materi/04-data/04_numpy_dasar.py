"""
MODUL 04 - DATA & OTOMASI
File 04: Dasar NumPy - Array, Indexing, Broadcasting

Tujuan:
1. Membuat dan memeriksa array NumPy (shape, ndim, dtype).
2. Indexing dan slicing array 1D serta 2D.
3. Operasi vektor dan broadcasting tanpa loop manual.
4. Menghitung mean dan std dengan axis.
5. Jika numpy tidak terpasang: menjalankan fallback list murni + instruksi install.

Cara menjalankan:
    python 04_numpy_dasar.py

Install opsional:
    pip install numpy
"""

import json
from pathlib import Path

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)
FILE_RINGKASAN = OUT / "ringkasan_numpy.json"

try:
    import numpy as np
    ADA_NUMPY = True
except ImportError:
    np = None
    ADA_NUMPY = False

# Data penjualan 3 cabang x 4 bulan
DATA = [
    [120, 135, 140, 150],
    [90, 95, 110, 105],
    [200, 210, 205, 230],
]
LABEL_BARIS = ["Cabang A", "Cabang B", "Cabang C"]
LABEL_KOLOM = ["Jan", "Feb", "Mar", "Apr"]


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
print("numpy terpasang:", ADA_NUMPY)

if ADA_NUMPY:
    # ========================================================
    print("\n=== 1. Membuat array & atribut dasar ===")
    matriks = np.array(DATA)
    vektor = np.array([10, 20, 30, 40])

    print("matriks:\n", matriks)
    print("shape :", matriks.shape)
    print("ndim  :", matriks.ndim)
    print("size  :", matriks.size)
    print("dtype :", matriks.dtype)

    # ========================================================
    print("\n=== 2. Indexing & slicing ===")
    print("matriks[0, 0]      :", matriks[0, 0])
    print("matriks[-1, -1]    :", matriks[-1, -1])
    print("matriks[:, 1]      :", matriks[:, 1], "-> kolom Feb")
    print("matriks[0:2, 1:3]  :\n", matriks[0:2, 1:3])
    print("matriks[matriks > 200] :", matriks[matriks > 200], "(boolean indexing)")

    # ========================================================
    print("\n=== 3. Operasi vektor (element-wise) ===")
    print("vektor + 5      :", vektor + 5)
    print("vektor * 2      :", vektor * 2)
    print("vektor ** 2     :", vektor ** 2)
    print("vektor + vektor :", vektor + vektor)
    print("dot product     :", np.dot(vektor, vektor))

    # ========================================================
    print("\n=== 4. Broadcasting ===")
    # Vektor 1D panjang 4 otomatis "disiarkan" ke setiap baris matriks 3x4
    tambahan = np.array([1, 2, 3, 4])
    print("matriks + [1,2,3,4]:\n", matriks + tambahan)

    # Normalisasi per kolom: setiap nilai dibagi total kolomnya
    total_kolom = matriks.sum(axis=0)
    proporsi = matriks / total_kolom
    print("total per kolom :", total_kolom)
    print("proporsi per kolom (broadcasting):\n", np.round(proporsi, 4))

    # ========================================================
    print("\n=== 5. Statistik dengan axis ===")
    print(f"mean keseluruhan : {matriks.mean():.2f}")
    print(f"std keseluruhan  : {matriks.std():.2f}")
    print("mean per cabang (axis=1):", np.round(matriks.mean(axis=1), 2))
    print("mean per bulan  (axis=0):", np.round(matriks.mean(axis=0), 2))
    print("total per cabang        :", matriks.sum(axis=1))
    print("bulan terbaik cabang A  :", LABEL_KOLOM[int(np.argmax(matriks[0]))])

    baris_ringkasan = [
        [LABEL_BARIS[i], int(matriks[i].sum()), round(float(matriks[i].mean()), 2), int(matriks[i].max())]
        for i in range(len(DATA))
    ]
    cetak_tabel("\nRingkasan per cabang:", ["Cabang", "Total", "Mean", "Max"], baris_ringkasan)

    ringkasan = {
        "library": "numpy",
        "shape": list(matriks.shape),
        "mean_total": float(matriks.mean()),
        "std_total": float(matriks.std()),
        "mean_per_cabang": [float(x) for x in matriks.mean(axis=1)],
        "mean_per_bulan": [float(x) for x in matriks.mean(axis=0)],
        "total_per_cabang": [int(x) for x in matriks.sum(axis=1)],
        "normalisasi_per_kolom": [[round(float(x), 4) for x in baris] for baris in proporsi],
    }

else:
    # ========================================================
    print("\n[!] numpy tidak terpasang.")
    print("    Install dengan: pip install numpy")
    print("    Sementara itu, contoh di bawah memakai list Python murni.\n")

    def shape(m):
        return (len(m), len(m[0]) if m else 0)

    def semua_nilai(m):
        return [x for baris in m for x in baris]

    def mean(m):
        nilai = semua_nilai(m)
        return sum(nilai) / len(nilai)

    def std_populasi(m):
        nilai = semua_nilai(m)
        r = mean(m)
        return (sum((x - r) ** 2 for x in nilai) / len(nilai)) ** 0.5

    def mean_per_baris(m):
        return [sum(baris) / len(baris) for baris in m]

    def mean_per_kolom(m):
        n = len(m[0])
        return [sum(baris[j] for baris in m) / len(m) for j in range(n)]

    def tambah_broadcast(m, v):
        return [[baris[j] + v[j] for j in range(len(v))] for baris in m]

    def normalisasi_kolom(m):
        total = [sum(baris[j] for baris in m) for j in range(len(m[0]))]
        return [[round(baris[j] / total[j], 4) for j in range(len(m[0]))] for baris in m]

    print("=== 1. Atribut dasar (manual) ===")
    print("matriks:", DATA)
    print("shape  :", shape(DATA))
    print("ndim   :", 2)
    print("size   :", len(DATA) * len(DATA[0]))

    print("\n=== 2. Indexing & slicing ===")
    print("DATA[0][0]        :", DATA[0][0])
    print("DATA[-1][-1]      :", DATA[-1][-1])
    print("kolom Feb         :", [baris[1] for baris in DATA])
    print("submatriks 2x2    :", [baris[1:3] for baris in DATA[:2]])
    print("nilai > 200       :", [x for x in semua_nilai(DATA) if x > 200])

    print("\n=== 3. Operasi vektor ===")
    vektor = [10, 20, 30, 40]
    print("vektor + 5      :", [x + 5 for x in vektor])
    print("vektor * 2      :", [x * 2 for x in vektor])
    print("vektor ** 2     :", [x ** 2 for x in vektor])
    print("dot product     :", sum(x * y for x, y in zip(vektor, vektor)))

    print("\n=== 4. Broadcasting ===")
    print("matriks + [1,2,3,4]:", tambah_broadcast(DATA, [1, 2, 3, 4]))
    print("proporsi per kolom :", normalisasi_kolom(DATA))

    print("\n=== 5. Statistik ===")
    print(f"mean keseluruhan : {mean(DATA):.2f}")
    print(f"std keseluruhan  : {std_populasi(DATA):.2f}")
    print("mean per cabang  :", [round(x, 2) for x in mean_per_baris(DATA)])
    print("mean per bulan   :", [round(x, 2) for x in mean_per_kolom(DATA)])
    print("total per cabang :", [sum(baris) for baris in DATA])

    baris_ringkasan = [
        [LABEL_BARIS[i], sum(DATA[i]), round(mean_per_baris(DATA)[i], 2), max(DATA[i])]
        for i in range(len(DATA))
    ]
    cetak_tabel("\nRingkasan per cabang:", ["Cabang", "Total", "Mean", "Max"], baris_ringkasan)

    ringkasan = {
        "library": "list (fallback)",
        "shape": list(shape(DATA)),
        "mean_total": round(mean(DATA), 2),
        "std_total": round(std_populasi(DATA), 2),
        "mean_per_cabang": [round(x, 2) for x in mean_per_baris(DATA)],
        "mean_per_bulan": [round(x, 2) for x in mean_per_kolom(DATA)],
        "total_per_cabang": [sum(baris) for baris in DATA],
        "normalisasi_per_kolom": normalisasi_kolom(DATA),
    }

FILE_RINGKASAN.write_text(json.dumps(ringkasan, indent=2, ensure_ascii=False), encoding="utf-8")
print("\nRingkasan disimpan:", FILE_RINGKASAN)
print("Selesai.")
