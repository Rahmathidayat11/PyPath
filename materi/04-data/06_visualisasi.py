"""
MODUL 04 - DATA & OTOMASI
File 06: Visualisasi Data - Grafik Garis & Batang

Tujuan:
1. Membuat grafik garis (tren penjualan vs biaya) dan grafik batang (omzet produk).
2. Menyimpan hasil sebagai PNG di folder _output.
3. Jika matplotlib tidak terpasang: membuat grafik ASCII di terminal.

Cara menjalankan:
    python 06_visualisasi.py

Install opsional:
    pip install matplotlib
"""

from pathlib import Path

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)
FILE_GRAFIK = OUT / "grafik.png"

try:
    import matplotlib
    matplotlib.use("Agg")  # backend tanpa jendela, aman untuk skrip/CI
    import matplotlib.pyplot as plt
    ADA_MATPLOTLIB = True
except ImportError:
    plt = None
    ADA_MATPLOTLIB = False

BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun"]
PENJUALAN = [120, 135, 150, 145, 170, 190]   # juta rupiah
BIAYA = [80, 85, 90, 95, 100, 110]           # juta rupiah

PRODUK = ["Laptop", "Monitor", "Headset", "Keyboard", "Mouse"]
OMZET_PRODUK = [320, 180, 95, 60, 45]        # juta rupiah

print("=== Data yang akan digambarkan ===")
print("Bulan    :", BULAN)
print("Penjualan:", PENJUALAN)
print("Biaya    :", BIAYA)
print("Omzet produk:", dict(zip(PRODUK, OMZET_PRODUK)))

if ADA_MATPLOTLIB:
    print("\n=== Membuat grafik dengan matplotlib ===")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

    # Grafik garis: tren penjualan dan biaya
    ax1.plot(BULAN, PENJUALAN, marker="o", color="#1f77b4", label="Penjualan")
    ax1.plot(BULAN, BIAYA, marker="s", color="#d62728", linestyle="--", label="Biaya")
    ax1.set_title("Tren Penjualan vs Biaya")
    ax1.set_xlabel("Bulan")
    ax1.set_ylabel("Juta Rupiah")
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # Grafik batang: omzet per produk
    bars = ax2.bar(PRODUK, OMZET_PRODUK, color="#2ca02c")
    ax2.set_title("Omzet per Produk")
    ax2.set_xlabel("Produk")
    ax2.set_ylabel("Juta Rupiah")
    ax2.grid(True, axis="y", alpha=0.3)
    ax2.bar_label(bars, fmt="%d")

    fig.suptitle("Laporan Visual - Modul 04 Data & Otomasi")
    fig.tight_layout()
    fig.savefig(FILE_GRAFIK, dpi=120)
    plt.close(fig)

    ukuran_kb = FILE_GRAFIK.stat().st_size / 1024
    print("Grafik disimpan:", FILE_GRAFIK)
    print(f"Ukuran file    : {ukuran_kb:.1f} KB")
    print("Isi: 1 grafik garis (penjualan & biaya) + 1 grafik batang (omzet produk)")

else:
    print("\n[!] matplotlib tidak terpasang.")
    print("    Install dengan: pip install matplotlib")
    print("    Sementara itu, grafik ditampilkan dalam bentuk ASCII.\n")

    def grafik_batang_ascii(labels, values, lebar=45, satuan="juta"):
        maks = max(values)
        print(f"  (skala 0 - {maks} {satuan})")
        for label, nilai in zip(labels, values):
            panjang = max(1, int(nilai / maks * lebar))
            print(f"  {label:<10} | {'#' * panjang} {nilai}")

    def grafik_garis_ascii(labels, values, tinggi=8, satuan="juta"):
        minimum, maks = min(values), max(values)
        jarak = (maks - minimum) / tinggi if maks != minimum else 1
        print(f"  (skala {minimum} - {maks} {satuan})")
        for level in range(tinggi, -1, -1):
            ambang = minimum + jarak * level
            titik = "".join("*" if v >= ambang - 0.01 else " " for v in values)
            print(f"  {ambang:>7.1f} | {titik}")
        print("          +" + "-" * len(values))
        print("           " + " ".join(labels))

    print("=== Grafik garis: penjualan ===")
    grafik_garis_ascii(BULAN, PENJUALAN)
    print("\n=== Grafik garis: biaya ===")
    grafik_garis_ascii(BULAN, BIAYA)
    print("\n=== Grafik batang: omzet per produk ===")
    grafik_batang_ascii(PRODUK, OMZET_PRODUK)

print("\nSelesai.")
