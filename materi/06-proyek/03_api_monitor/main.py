"""
PROYEK AKHIR 03 - API MONITOR
File: main.py - entry point (demo otomatis / mode nyata)

Tujuan:
1. Menjalankan demo end-to-end: nyalakan mock server, periksa 5 endpoint,
   cetak tabel status, lalu simpan laporan JSON.
2. Membuktikan retry, deteksi error, dan deteksi latensi bekerja tanpa internet.
3. Menyediakan mode --serve (mock server manual) dan --cek URL (endpoint nyata).

Cara menjalankan (dari folder ini):
    python main.py                          -> demo (default)
    python main.py --demo                   -> demo eksplisit
    python main.py --serve                  -> mock server di http://127.0.0.1:8050
    python main.py --cek https://example.com

Laporan demo ditulis ke output/laporan_monitor.json.
"""

from __future__ import annotations

import argparse
import sys
import threading
import unittest
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from mock_server import buat_server, jalankan_server, reset_hitungan  # noqa: E402
from monitor import (  # noqa: E402
    HasilCek,
    Target,
    cek_semua,
    label_status,
    ringkasan,
    simpan_laporan,
)

LAPORAN_DEMO = BASE_DIR / "output" / "laporan_monitor.json"


@contextmanager
def server_mock_berjalan() -> Iterator[str]:
    """Nyalakan mock server di thread latar, matikan otomatis setelah selesai."""
    server = buat_server(port=0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def cetak_tabel(hasil: list[HasilCek]) -> None:
    """Cetak hasil pemeriksaan sebagai tabel rata kolom."""
    lebar_nama = max([len("target")] + [len(h.nama) for h in hasil])
    print(
        f"   {'target':<{lebar_nama}}  {'status':<6}  {'kode':>4}  "
        f"{'latensi':>8}  {'coba':>4}  keterangan"
    )
    print(f"   {'-' * lebar_nama}  {'-' * 6}  {'-' * 4}  {'-' * 8}  {'-' * 4}  {'-' * 20}")
    for h in hasil:
        kode = "-" if h.kode_status is None else str(h.kode_status)
        print(
            f"   {h.nama:<{lebar_nama}}  {label_status(h):<6}  {kode:>4}  "
            f"{h.latensi_ms:>6.1f}ms  {h.percobaan:>4}  {h.pesan}"
        )


def target_demo(basis: str) -> list[Target]:
    return [
        Target("sehat", f"{basis}/sehat", harus_mengandung="ok"),
        Target("beranda", f"{basis}/", harus_mengandung="endpoint"),
        Target("lambat", f"{basis}/lambat", threshold_ms=300.0),
        Target("flaky", f"{basis}/flaky", retry=3),
        Target("error", f"{basis}/error"),
        Target("hilang", f"{basis}/tidak-ada"),
    ]


def jalankan_test() -> bool:
    suite = unittest.TestLoader().discover(str(BASE_DIR), pattern="test_*.py")
    hasil = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)
    return hasil.wasSuccessful()


def jalankan_demo() -> int:
    print("=== DEMO API MONITOR ===\n")
    reset_hitungan()
    with server_mock_berjalan() as basis:
        print("Mock server :", basis, "(thread latar, port acak)")
        print("Target      : campuran sehat, lambat, gagal sesaat, dan error\n")

        hasil = cek_semua(target_demo(basis))
        cetak_tabel(hasil)

        angka = ringkasan(hasil)
        print(
            f"\nRingkasan: total={angka['total']} sehat={angka['sehat']} "
            f"gagal={angka['gagal']} lambat={angka['lambat']} "
            f"rata-rata={angka['rata_rata_ms']}ms maks={angka['maks_ms']}ms"
        )

        # Cek cepat bahwa mesin benar-benar membedakan kondisi.
        assert next(h for h in hasil if h.nama == "sehat").sehat
        assert not next(h for h in hasil if h.nama == "error").sehat
        assert next(h for h in hasil if h.nama == "lambat").lambat
        assert next(h for h in hasil if h.nama == "flaky").percobaan > 1

        tujuan = simpan_laporan(hasil, LAPORAN_DEMO)
        print("\nLaporan JSON:", tujuan.relative_to(BASE_DIR))

    print("Mock server sudah dimatikan (shutdown + server_close).")
    print("\nMenjalankan unit test proyek ini...\n")
    ok = jalankan_test()
    print("\nUnit test:", "LULUS" if ok else "GAGAL")
    print("Coba manual: python main.py --serve")
    return 0 if ok else 1


def jalankan_cek(urls: list[str]) -> int:
    """Mode nyata: periksa endpoint yang diberikan pengguna."""
    targets = [Target(nama=f"cek-{i}", url=url) for i, url in enumerate(urls, start=1)]
    hasil = cek_semua(targets)
    cetak_tabel(hasil)
    angka = ringkasan(hasil)
    print(
        f"\nRingkasan: total={angka['total']} sehat={angka['sehat']} "
        f"gagal={angka['gagal']} lambat={angka['lambat']}"
    )
    tujuan = simpan_laporan(hasil, LAPORAN_DEMO)
    print("Laporan JSON:", tujuan.relative_to(BASE_DIR))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pemantau endpoint HTTP berbasis stdlib.")
    parser.add_argument("--demo", action="store_true", help="jalankan demo otomatis (default)")
    parser.add_argument("--serve", action="store_true", help="jalankan mock server manual")
    parser.add_argument("--port", type=int, default=8050, help="port mock server (default: 8050)")
    parser.add_argument(
        "--cek", nargs="+", metavar="URL", help="periksa satu atau beberapa URL nyata"
    )
    args = parser.parse_args(argv)

    if args.serve:
        jalankan_server("127.0.0.1", args.port)
        return 0
    if args.cek:
        return jalankan_cek(args.cek)
    return jalankan_demo()


if __name__ == "__main__":
    raise SystemExit(main())
