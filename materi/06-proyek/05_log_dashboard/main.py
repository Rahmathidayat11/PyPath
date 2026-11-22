"""
PROYEK AKHIR 05 - LOG DASHBOARD
File: main.py - entry point (demo otomatis / server dashboard)

Tujuan:
1. Demo end-to-end: buat log contoh, urai, cetak ringkasan, render HTML.
2. Menunjukkan angka penting: status code, top endpoint, error rate, per jam.
3. Menyediakan mode --serve untuk melihat dashboard di browser.

Cara menjalankan (dari folder ini):
    python main.py            -> demo (default)
    python main.py --demo     -> demo eksplisit
    python main.py --serve    -> http://127.0.0.1:8000

Berkas yang dihasilkan:
    data/access.log          (log contoh, dibuat ulang oleh demo)
    output/dashboard.html    (hasil render dashboard)
"""

from __future__ import annotations

import argparse
import sys
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app import jalankan_server, render_html  # noqa: E402
from generate_sample import tulis_log  # noqa: E402
from log_parser import parse_file, ringkasan  # noqa: E402

LOG_FILE = BASE_DIR / "data" / "access.log"
HTML_FILE = BASE_DIR / "output" / "dashboard.html"


def jalankan_test() -> bool:
    suite = unittest.TestLoader().discover(str(BASE_DIR), pattern="test_*.py")
    hasil = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)
    return hasil.wasSuccessful()


def cetak_ringkasan(data: dict) -> None:
    print(f"   Total permintaan : {data['total']}")
    print(f"   Error rate       : {data['error_rate']:.2f}%")
    print(f"   Alamat IP unik   : {data['jumlah_ip']}")
    print(f"   Total byte       : {data['total_byte']:,}")

    print("\n   Status code:")
    for kode, jumlah in data["per_status"].items():
        print(f"     {kode}  {jumlah:>4}  {jumlah / data['total'] * 100:>5.1f}%")

    print("\n   Top endpoint:")
    for item in data["top_endpoint"]:
        print(f"     {item['jalur']:<24} {item['jumlah']:>4}")

    print("\n   Aktivitas per jam:")
    maks = max(data["per_jam"].values(), default=0) or 1
    for jam, jumlah in sorted(data["per_jam"].items()):
        batang = "#" * int(jumlah / maks * 30)
        print(f"     {jam}:00  {batang:<30} {jumlah}")


def jalankan_demo() -> int:
    print("=== DEMO LOG DASHBOARD ===\n")

    print("1) Membuat log contoh")
    path_log = tulis_log(LOG_FILE, jumlah=240)
    jumlah_baris = len(path_log.read_text(encoding="utf-8").splitlines())
    print(f"   {path_log.relative_to(BASE_DIR)}: {jumlah_baris} baris")

    print("\n2) Parsing log")
    entri = parse_file(path_log)
    print(f"   Baris valid: {len(entri)} / {jumlah_baris}")
    assert len(entri) == jumlah_baris, "ada baris log yang gagal diurai"

    print("\n3) Ringkasan")
    data = ringkasan(entri)
    cetak_ringkasan(data)

    print("\n4) Render dashboard HTML")
    halaman = render_html(data)
    HTML_FILE.parent.mkdir(parents=True, exist_ok=True)
    HTML_FILE.write_text(halaman, encoding="utf-8")
    ukuran = HTML_FILE.stat().st_size
    print(f"   {HTML_FILE.relative_to(BASE_DIR)}: {ukuran:,} byte")
    assert "Dashboard Log Akses" in halaman and ukuran > 1500

    print("\nBuka output/dashboard.html di browser, atau jalankan python main.py --serve.")
    print("\nMenjalankan unit test proyek ini...\n")
    ok = jalankan_test()
    print("\nUnit test:", "LULUS" if ok else "GAGAL")
    print("Coba manual: python main.py --serve")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dashboard log akses berbasis stdlib.")
    parser.add_argument("--demo", action="store_true", help="jalankan demo otomatis (default)")
    parser.add_argument("--serve", action="store_true", help="jalankan dashboard di browser")
    parser.add_argument("--port", type=int, default=8000, help="port server (default: 8000)")
    args = parser.parse_args(argv)

    if args.serve:
        if not LOG_FILE.exists():
            print("Log belum ada, membuat contoh terlebih dahulu...")
            tulis_log(LOG_FILE)
        jalankan_server("127.0.0.1", args.port, LOG_FILE)
        return 0
    return jalankan_demo()


if __name__ == "__main__":
    raise SystemExit(main())
