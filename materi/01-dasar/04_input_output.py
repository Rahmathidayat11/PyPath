"""
MODUL 01 - DASAR PYTHON
File 04: Input, Output & Formatting

Tujuan:
1. Membaca input dari pengguna dengan input().
2. Memformat output dengan f-string (lebar, perataan, angka).
3. Membaca argumen dari command line.

Cara menjalankan:
    python 04_input_output.py            -> mode interaktif
    python 04_input_output.py --demo     -> mode demo otomatis (untuk uji coba)
    python 04_input_output.py Budi 20    -> argumen command line
"""

import sys


def demo():
    """Menjalankan contoh tanpa perlu mengetik input."""
    print("=== MODE DEMO ===")
    nama = "Budi"
    umur = 20
    ipk = 3.756
    harga = 1250000

    print(f"Halo {nama}, umur kamu {umur} tahun.")
    print(f"IPK: {ipk:.2f} (dibulatkan 2 desimal)")
    print(f"Harga: Rp {harga:,} (pemisah ribuan)")
    print(f"Harga: Rp {harga:,.2f}")
    print(f"Persentase: {0.8734:.1%}")

    # Perataan teks: < kiri, > kanan, ^ tengah
    print("\n=== Tabel ===")
    print(f"{'Nama':<10}{'Umur':>6}{'Kota':^12}")
    print("-" * 28)
    for n, u, k in [("Budi", 20, "Bandung"), ("Sari", 22, "Jakarta"), ("Andi", 19, "Medan")]:
        print(f"{n:<10}{u:>6}{k:^12}")

    # Angka dengan leading zero dan biner/hex
    print(f"\n7 -> {7:03d} | bin: {7:08b} | hex: {7:#06x}")

    # Bilangan besar dengan format berbeda
    nilai = 0.000045
    print(f"Notasi ilmiah: {nilai:e}")
    print(f"Default      : {nilai}")


def interaktif():
    """Mode interaktif: meminta input dari pengguna."""
    print("=== MODE INTERAKTIF ===")
    nama = input("Nama kamu: ").strip()
    umur_teks = input("Umur kamu: ").strip()

    try:
        umur = int(umur_teks)
    except ValueError:
        print(f"'{umur_teks}' bukan angka yang valid. Pakai 0 sebagai default.")
        umur = 0

    print(f"\nHalo {nama}! Tahun depan umur kamu {umur + 1} tahun.")

    # input() SELALU mengembalikan string
    angka = input("Masukkan angka desimal: ")
    try:
        print(f"Dikali 2 = {float(angka) * 2}")
    except ValueError:
        print("Input bukan angka.")

    # Membaca beberapa nilai sekaligus
    data = input("Masukkan 3 angka dipisah spasi: ").split()
    try:
        total = sum(float(x) for x in data)
        print(f"Total = {total}")
    except ValueError:
        print("Ada nilai yang bukan angka.")


if __name__ == "__main__":
    argumen = sys.argv[1:]

    if argumen == ["--demo"] or not argumen:
        demo()
        print("\n(Tip: jalankan `python 04_input_output.py --interactive`")
        print(" untuk mencoba input dari keyboard.)")
    elif argumen == ["--interactive"]:
        interaktif()
    else:
        # Contoh membaca argumen: python 04_input_output.py Budi 20
        nama, umur = argumen[0], argumen[1]
        print(f"[argumen] Halo {nama}, umur {umur} tahun.")
        demo()
