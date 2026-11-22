"""
MODUL 02 - MENENGAH PYTHON
File 11: Async dan Await

Tujuan:
1. Membuat coroutine dengan async def dan menjalankannya via asyncio.run.
2. Memakai await asyncio.sleep tanpa memblokir program.
3. Menjalankan banyak coroutine bersamaan dengan asyncio.gather.
4. Memakai asyncio.TaskGroup bila tersedia (Python 3.11+).
5. Membatasi waktu tunggu dengan asyncio.wait_for.
6. Mensimulasikan beberapa permintaan jaringan secara paralel.

Cara menjalankan:
    python 11_async_await.py
"""
from __future__ import annotations

import asyncio
import time


async def ambil_data(nama: str, detik: float) -> str:
    """Coroutine tiruan permintaan jaringan."""
    print(f"  mulai   {nama}")
    await asyncio.sleep(detik)  # menyerahkan kendali ke event loop
    print(f"  selesai {nama}")
    return f"{nama}: {int(detik * 1000)} ms"


async def main() -> None:
    print("=== satu coroutine dengan await ===")
    hasil = await ambil_data("profil", 0.1)
    print("hasil:", hasil)

    print("\n=== asyncio.gather: tiga permintaan bersamaan ===")
    mulai = time.perf_counter()
    semua = await asyncio.gather(
        ambil_data("profil", 0.2),
        ambil_data("pesanan", 0.2),
        ambil_data("notifikasi", 0.2),
    )
    durasi = time.perf_counter() - mulai
    for baris in semua:
        print(" -", baris)
    print(f"total waktu: {durasi:.2f} detik (seharusnya mendekati 0.2, bukan 0.6)")

    print("\n=== asyncio.TaskGroup ===")
    if hasattr(asyncio, "TaskGroup"):
        async with asyncio.TaskGroup() as grup:
            tugas_laporan = grup.create_task(ambil_data("laporan", 0.1))
            tugas_arsip = grup.create_task(ambil_data("arsip", 0.1))
        print("hasil:", tugas_laporan.result(), "|", tugas_arsip.result())
    else:
        print("TaskGroup tidak tersedia; butuh Python 3.11 atau lebih baru")

    print("\n=== wait_for: batas waktu ===")
    try:
        await asyncio.wait_for(ambil_data("server-lambat", 0.5), timeout=0.15)
    except asyncio.TimeoutError:
        print("permintaan dibatalkan karena melewati batas waktu 0.15 detik")

    print("\nselesai")


if __name__ == "__main__":
    asyncio.run(main())
