"""
MODUL 02 - MENENGAH PYTHON
File 09: Threading dan Concurrency

Tujuan:
1. Menjalankan beberapa pekerjaan sekaligus dengan threading.Thread.
2. Melindungi data bersama memakai threading.Lock.
3. Mengatur antrean pekerjaan dengan queue.Queue.
4. Memakai ThreadPoolExecutor untuk kumpulan tugas.
5. Memahami GIL dan kapan thread berguna.
6. Menjalankan simulasi unduhan paralel dengan time.sleep.

Cara menjalankan:
    python 09_threading_concurrency.py
"""
from __future__ import annotations

import queue
import threading
import time
from concurrent.futures import ThreadPoolExecutor

# ============================================================
print("=== simulasi unduhan: sequential vs thread ===")

BERKAS = ["profil.json", "pesanan.csv", "notifikasi.txt", "laporan.pdf"]


def unduh(nama: str, detik: float = 0.2) -> str:
    print(f"  mulai   {nama}")
    time.sleep(detik)
    print(f"  selesai {nama}")
    return f"{nama} ({int(detik * 1000)} ms)"


mulai = time.perf_counter()
hasil_sequential = [unduh(nama) for nama in BERKAS]
durasi_sequential = time.perf_counter() - mulai
print(f"sequential: {durasi_sequential:.2f} detik")

mulai = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as executor:
    hasil_paralel = list(executor.map(unduh, BERKAS))
durasi_paralel = time.perf_counter() - mulai
print(f"thread pool: {durasi_paralel:.2f} detik")
print("jumlah hasil sama:", len(hasil_sequential) == len(hasil_paralel))

# ============================================================
print("\n=== Lock: melindungi data bersama ===")

tanpa_lock = 0
dengan_lock = 0
kunci = threading.Lock()


def naik_tanpa_lock() -> None:
    global tanpa_lock
    for _ in range(300):
        nilai = tanpa_lock
        time.sleep(0.0001)  # memberi kesempatan thread lain membaca nilai lama
        tanpa_lock = nilai + 1


def naik_dengan_lock() -> None:
    global dengan_lock
    for _ in range(300):
        with kunci:
            nilai = dengan_lock
            time.sleep(0)
            dengan_lock = nilai + 1


def jalankan_thread(fungsi, jumlah: int) -> None:
    daftar = [threading.Thread(target=fungsi) for _ in range(jumlah)]
    for t in daftar:
        t.start()
    for t in daftar:
        t.join()


mulai = time.perf_counter()
jalankan_thread(naik_tanpa_lock, 4)
jalankan_thread(naik_dengan_lock, 4)
print("target          :", 4 * 300)
print("tanpa lock      :", tanpa_lock, "(bisa kurang karena race condition)")
print("dengan lock     :", dengan_lock, "(selalu tepat)")
print(f"durasi          : {time.perf_counter() - mulai:.2f} detik")

# ============================================================
print("\n=== queue.Queue: produsen dan konsumen ===")

antrean: queue.Queue[str | None] = queue.Queue()
hasil_pekerja: list[str] = []
kunci_hasil = threading.Lock()


def pekerja(nomor: int) -> None:
    while True:
        tugas = antrean.get()
        if tugas is None:
            antrean.task_done()
            break
        time.sleep(0.02)
        pesan = f"pekerja-{nomor} selesai {tugas}"
        print("  " + pesan)
        with kunci_hasil:
            hasil_pekerja.append(pesan)
        antrean.task_done()


threads = [threading.Thread(target=pekerja, args=(nomor,)) for nomor in (1, 2)]
for t in threads:
    t.start()

for nomor in range(1, 7):
    antrean.put(f"tugas-{nomor}")

for _ in threads:
    antrean.put(None)

for t in threads:
    t.join()

print("jumlah tugas selesai:", len(hasil_pekerja))

# ============================================================
print("\n=== catatan GIL ===")
print("GIL membuat bytecode Python hanya dieksekusi satu thread sekaligus.")
print("Thread tetap berguna untuk pekerjaan I/O seperti berkas, jaringan, dan sleep.")
print("Untuk pekerjaan CPU-bound murni, multiprocessing lebih tepat (lihat file 10).")
print("\nselesai")
