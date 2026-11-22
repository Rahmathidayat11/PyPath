"""Modul geometri: perhitungan luas dan keliling bangun datar."""

import math


def luas_persegi(panjang: float, lebar: float) -> float:
    """Luas persegi panjang = panjang * lebar."""
    return panjang * lebar


def keliling_persegi(panjang: float, lebar: float) -> float:
    """Keliling persegi panjang = 2 * (panjang + lebar)."""
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari: float) -> float:
    """Luas lingkaran = pi * r^2."""
    return math.pi * jari_jari ** 2


def luas_segitiga(alas: float, tinggi: float) -> float:
    """Luas segitiga = 0.5 * alas * tinggi."""
    return 0.5 * alas * tinggi


if __name__ == "__main__":
    # Blok demo: hanya jalan bila file ini dieksekusi langsung
    print("Demo geometri:")
    print("  luas_persegi(4, 5)   =", luas_persegi(4, 5))
    print("  luas_lingkaran(7)    =", round(luas_lingkaran(7), 2))
    print("  luas_segitiga(6, 4)  =", luas_segitiga(6, 4))
