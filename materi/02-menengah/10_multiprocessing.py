"""
MODUL 02 - MENENGAH PYTHON
File 10: Multiprocessing

Tujuan:
1. Menjalankan pekerjaan CPU-bound di beberapa proses sekaligus.
2. Memakai ProcessPoolExecutor dan executor.map.
3. Mewajibkan guard if __name__ == "__main__" karena Windows memakai spawn.
4. Membandingkan waktu sequential dengan paralel secara aman.
5. Mengenal os.cpu_count dan chunksize.

Cara menjalankan:
    python 10_multiprocessing.py
"""
from __future__ import annotations

import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor


def hitung_beban(batas: int) -> tuple[str, int]:
    """Pekerjaan CPU-bound kecil: menjumlahkan kuadrat dengan modulo."""
    total = 0
    for angka in range(batas):
        total = (total + angka * angka) % 1_000_000_007
    return multiprocessing.current_process().name, total


if __name__ == "__main__":
    print("=== informasi mesin ===")
    print("jumlah CPU          :", os.cpu_count())
    print("proses utama        :", multiprocessing.current_process().name)

    tugas = [800_000] * 6

    print("\n=== sequential ===")
    mulai = time.perf_counter()
    hasil_sequential = [hitung_beban(batas) for batas in tugas]
    durasi_sequential = time.perf_counter() - mulai
    print(f"durasi sequential   : {durasi_sequential:.2f} detik")

    print("\n=== ProcessPoolExecutor ===")
    jumlah_pekerja = min(4, os.cpu_count() or 1)
    mulai = time.perf_counter()
    with ProcessPoolExecutor(max_workers=jumlah_pekerja) as executor:
        hasil_paralel = list(executor.map(hitung_beban, tugas, chunksize=1))
    durasi_paralel = time.perf_counter() - mulai
    print(f"durasi paralel      : {durasi_paralel:.2f} detik")
    print(f"jumlah pekerja      : {jumlah_pekerja}")

    print("\n=== pemeriksaan hasil ===")
    total_sequential = [total for _, total in hasil_sequential]
    total_paralel = [total for _, total in hasil_paralel]
    print("nama proses dipakai :", sorted({nama for nama, _ in hasil_paralel}))
    print("hasil identik       :", total_sequential == total_paralel)

    if durasi_paralel < durasi_sequential:
        print(f"paralel lebih cepat sekitar {durasi_sequential / durasi_paralel:.1f} kali")
    else:
        print("paralel belum lebih cepat; overhead spawn di Windows cukup besar")
        print("untuk tugas sependek ini. Cobalah memperbesar beban kerja.")

    print("\nselesai")
