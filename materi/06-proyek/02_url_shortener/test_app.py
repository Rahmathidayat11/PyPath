"""
PROYEK AKHIR 02 - URL SHORTENER
File: test_app.py - unit test HTTP end-to-end

Tujuan:
1. Menyalakan server sungguhan di thread (port 0 = port acak).
2. Menguji POST /shorten, redirect 302, 404, validasi, dan /stats via urllib.
3. Memastikan server selalu shutdown + server_close di tearDownClass.

Cara menjalankan (dari folder ini):
    python -m unittest discover -v
    python test_app.py
"""

from __future__ import annotations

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

from app import buat_server  # noqa: E402


class _TanpaRedirect(urllib.request.HTTPRedirectHandler):
    """Membuat urllib melaporkan 302 sebagai HTTPError, bukan mengikutinya."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class TestURLShortener(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.server, cls.store = buat_server(
            host="127.0.0.1", port=0, db_path=Path(cls._tmp.name) / "test.db"
        )
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.basis = f"http://127.0.0.1:{cls.server.server_address[1]}"
        cls.pembuka = urllib.request.build_opener(_TanpaRedirect)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)
        cls._tmp.cleanup()

    # ---------------------------------------------------------- helper
    def _post(self, payload: dict) -> tuple[int, dict]:
        permintaan = urllib.request.Request(
            self.basis + "/shorten",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(permintaan, timeout=5) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode("utf-8"))

    def _get(self, jalur: str) -> tuple[int, bytes]:
        try:
            with urllib.request.urlopen(self.basis + jalur, timeout=5) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def _kunjungi(self, kode: str) -> tuple[int, str | None]:
        try:
            with self.pembuka.open(self.basis + "/" + kode, timeout=5) as resp:
                return resp.status, None
        except urllib.error.HTTPError as e:
            return e.code, e.headers.get("Location")

    # ---------------------------------------------------------- test
    def test_shorten_mengembalikan_201(self):
        status, data = self._post({"url": "https://example.com/halaman"})
        self.assertEqual(status, 201)
        self.assertEqual(data["url"], "https://example.com/halaman")
        self.assertEqual(len(data["kode"]), 6)
        self.assertTrue(data["short_url"].endswith("/" + data["kode"]))

    def test_redirect_302_ke_url_asli(self):
        _, data = self._post({"url": "https://python.org/doc"})
        status, lokasi = self._kunjungi(data["kode"])
        self.assertEqual(status, 302)
        self.assertEqual(lokasi, "https://python.org/doc")

    def test_kode_tidak_dikenal_404(self):
        status, isi = self._get("/tidakada")
        self.assertEqual(status, 404)
        self.assertIn("tidak ditemukan", json.loads(isi)["error"])

    def test_url_tidak_valid_400(self):
        for url in ("", "ftp://example.com", "example.com", "https://", "http://a b.com"):
            with self.subTest(url=url):
                status, data = self._post({"url": url})
                self.assertEqual(status, 400)
                self.assertIn("error", data)

    def test_json_rusak_400(self):
        permintaan = urllib.request.Request(
            self.basis + "/shorten",
            data=b"bukan json",
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(permintaan, timeout=5)
        self.assertEqual(ctx.exception.code, 400)

    def test_stats_menghitung_kunjungan(self):
        _, sebelum = self._get("/stats")
        awal = json.loads(sebelum)["total_kunjungan"]

        _, data = self._post({"url": "https://example.org/statistik"})
        kode = data["kode"]
        self._kunjungi(kode)
        self._kunjungi(kode)

        _, sesudah = self._get("/stats")
        stat = json.loads(sesudah)
        self.assertEqual(stat["total_kunjungan"], awal + 2)
        entri = next(l for l in stat["per_link"] if l["kode"] == kode)
        self.assertEqual(entri["kunjungan"], 2)

    def test_kode_kustom_dan_duplikat(self):
        status, data = self._post({"url": "https://example.net/promo", "kode": "promo2026"})
        self.assertEqual(status, 201)
        self.assertEqual(data["kode"], "promo2026")

        status, data = self._post({"url": "https://example.net/lain", "kode": "promo2026"})
        self.assertEqual(status, 409)
        self.assertIn("sudah dipakai", data["error"])

    def test_halaman_utama_status_ok(self):
        status, isi = self._get("/")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(isi)["status"], "ok")


if __name__ == "__main__":
    unittest.main(verbosity=2)
