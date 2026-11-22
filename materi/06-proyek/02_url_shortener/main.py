"""
PROYEK AKHIR 02 - URL SHORTENER
File: main.py - entry point (demo otomatis / server nyata)

Tujuan:
1. Menjalankan skenario end-to-end memakai server sungguhan di thread.
2. Membuktikan redirect & statistik bekerja, lalu menjalankan unit test.
3. Menyediakan mode --serve untuk mencoba manual di 127.0.0.1:8000.

Cara menjalankan (dari folder ini):
    python main.py            -> demo (default)
    python main.py --demo     -> demo eksplisit
    python main.py --serve    -> server nyata di http://127.0.0.1:8000

Data server nyata disimpan di data/links.db (dibuat otomatis).
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app import buat_server, jalankan_server  # noqa: E402
from db import LinkStore  # noqa: E402


class _TanpaRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


# ============================================================
# Helper HTTP untuk demo
# ============================================================
def kirim_post(basis: str, jalur: str, payload: dict) -> tuple[int, dict]:
    permintaan = urllib.request.Request(
        basis + jalur,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(permintaan, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


def ambil_json(basis: str, jalur: str) -> tuple[int, dict]:
    try:
        with urllib.request.urlopen(basis + jalur, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


def ikuti_tanpa_redirect(basis: str, kode: str) -> tuple[int, str | None]:
    pembuka = urllib.request.build_opener(_TanpaRedirect)
    try:
        with pembuka.open(f"{basis}/{kode}", timeout=5) as resp:
            return resp.status, None
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location")


# ============================================================
# Demo
# ============================================================
def jalankan_test() -> bool:
    suite = unittest.TestLoader().discover(str(BASE_DIR), pattern="test_*.py")
    hasil = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)
    return hasil.wasSuccessful()


def jalankan_demo() -> int:
    print("=== DEMO URL SHORTENER ===\n")
    with tempfile.TemporaryDirectory() as tmp:
        server, store = buat_server(port=0, db_path=Path(tmp) / "demo.db")
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        basis = f"http://127.0.0.1:{server.server_address[1]}"
        print("Server demo:", basis, "(thread latar, port acak)")
        print("Database   : sementara, dihapus setelah demo\n")

        try:
            print("1) POST /shorten tiga URL")
            kode_list: list[str] = []
            for url in (
                "https://www.python.org/doc/",
                "https://docs.python.org/3/library/http.server.html",
                "https://example.com/produk?kategori=buku",
            ):
                status, data = kirim_post(basis, "/shorten", {"url": url})
                kode_list.append(data["kode"])
                print(f"   {status} {data['short_url']}  <-  {url}")

            print("\n2) URL tidak valid ditolak")
            status, data = kirim_post(basis, "/shorten", {"url": "bukan-url"})
            print(f"   {status} {data['error']}")

            print("\n3) Kode kustom + duplikat")
            status, data = kirim_post(
                basis, "/shorten", {"url": "https://example.com/promo", "kode": "promo2026"}
            )
            print(f"   {status} kode={data.get('kode')}")
            status, data = kirim_post(
                basis, "/shorten", {"url": "https://example.com/lain", "kode": "promo2026"}
            )
            print(f"   {status} {data['error']}")

            print("\n4) GET /{kode} -> redirect 302")
            for _ in range(2):
                for kode in kode_list:
                    status, lokasi = ikuti_tanpa_redirect(basis, kode)
                    print(f"   {kode} -> {status} {lokasi}")

            print("\n5) GET /stats")
            _, stat = ambil_json(basis, "/stats")
            print(
                f"   total_link={stat['total_link']} "
                f"total_kunjungan={stat['total_kunjungan']}"
            )
            print("   kode      kunjungan  url")
            for link in stat["per_link"]:
                print(f"   {link['kode']:<9} {link['kunjungan']:>9}  {link['url'][:45]}")

            # Pastikan store benar-benar terisi sebelum server dimatikan
            assert store.statistik()["total_link"] == stat["total_link"]
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)

    print("\nServer demo sudah dimatikan (shutdown + server_close).")
    print("Menjalankan unit test proyek ini...\n")
    ok = jalankan_test()
    print("\nUnit test:", "LULUS" if ok else "GAGAL")
    print("Coba manual: python main.py --serve")
    return 0 if ok else 1


# ============================================================
# Entry point
# ============================================================
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="URL Shortener berbasis stdlib.")
    parser.add_argument("--demo", action="store_true", help="jalankan demo otomatis (default)")
    parser.add_argument("--serve", action="store_true", help="jalankan server nyata")
    parser.add_argument("--port", type=int, default=8000, help="port server (default: 8000)")
    args = parser.parse_args(argv)

    if args.serve:
        jalankan_server("127.0.0.1", args.port, BASE_DIR / "data" / "links.db")
        return 0

    return jalankan_demo()


if __name__ == "__main__":
    raise SystemExit(main())
