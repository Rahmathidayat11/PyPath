"""
Package paket_matematika
Contoh package Python sederhana. File __init__.py menandai folder sebagai package
dan bisa dipakai untuk mengekspor nama-nama penting (re-export).
"""

from .geometri import luas_persegi, luas_lingkaran, keliling_persegi
from .statistik import rata_rata, median, modus

__version__ = "1.0.0"

__all__ = [
    "luas_persegi",
    "luas_lingkaran",
    "keliling_persegi",
    "rata_rata",
    "median",
    "modus",
]
