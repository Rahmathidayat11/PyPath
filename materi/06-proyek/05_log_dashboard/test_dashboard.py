"""
PROYEK AKHIR 05 - LOG DASHBOARD
File: test_dashboard.py - unit test untuk parser & renderer

Tujuan:
1. Menguji parsing format combined dan common.
2. Menguji ketahanan terhadap baris rusak.
3. Menguji perhitungan ringkasan (status, error rate, endpoint, per jam).
4. Menguji render HTML.

Cara menjalankan (dari folder ini):
    python test_dashboard.py
    python -m unittest discover -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app import render_html  # noqa: E402
from log_parser import (  # noqa: E402
    jalur_bersih,
    parse_baris,
    parse_log,
    ringkasan,
)

BARIS_COMBINED = (
    '127.0.0.1 - - [01/Nov/2026:10:23:45 +0700] '
    '"GET /index.html HTTP/1.1" 200 5123 "-" "curl/8.0"'
)
BARIS_COMMON = (
    '192.168.1.10 - - [01/Nov/2026:23:05:01 +0700] '
    '"POST /login HTTP/1.1" 401 128'
)


class TestParseBaris(unittest.TestCase):
    def test_combined_lengkap(self):
        entri = parse_baris(BARIS_COMBINED)
        self.assertIsNotNone(entri)
        self.assertEqual(entri.ip, "127.0.0.1")
        self.assertEqual(entri.metode, "GET")
        self.assertEqual(entri.jalur, "/index.html")
        self.assertEqual(entri.status, 200)
        self.assertEqual(entri.ukuran, 5123)
        self.assertEqual(entri.user_agent, "curl/8.0")
        self.assertEqual(entri.jam, "10")
        self.assertFalse(entri.gagal)

    def test_format_common_tanpa_user_agent(self):
        entri = parse_baris(BARIS_COMMON)
        self.assertIsNotNone(entri)
        self.assertEqual(entri.status, 401)
        self.assertEqual(entri.referer, "-")
        self.assertEqual(entri.user_agent, "-")
        self.assertTrue(entri.gagal)

    def test_baris_rusak_mengembalikan_none(self):
        for baris in ["", "bukan log", "127.0.0.1 - - [99/Zzz/2026:10:00:00 +0700] \"GET / HTTP/1.1\" 200 1"]:
            with self.subTest(baris=baris):
                self.assertIsNone(parse_baris(baris))

    def test_ukuran_strip_jadi_none(self):
        entri = parse_baris(
            '127.0.0.1 - - [01/Nov/2026:10:00:00 +0700] "GET /a HTTP/1.1" 304 -'
        )
        self.assertIsNotNone(entri)
        self.assertIsNone(entri.ukuran)


class TestParseLog(unittest.TestCase):
    def test_baris_rusak_dilewati(self):
        teks = "\n".join([BARIS_COMBINED, "", "sampah", BARIS_COMMON])
        entri = parse_log(teks)
        self.assertEqual(len(entri), 2)
        self.assertEqual([e.status for e in entri], [200, 401])

    def test_teks_kosong(self):
        self.assertEqual(parse_log(""), [])


class TestRingkasan(unittest.TestCase):
    def setUp(self):
        self.entri = parse_log("\n".join([
            BARIS_COMBINED,                                             # /index.html 200
            BARIS_COMMON,                                               # /login 401
            '1.1.1.1 - - [01/Nov/2026:10:59:00 +0700] "GET /login?x=1 HTTP/1.1" 500 10',
            '1.1.1.1 - - [01/Nov/2026:11:01:00 +0700] "GET /login?x=2 HTTP/1.1" 200 20',
        ]))
        self.data = ringkasan(self.entri)

    def test_total_dan_ip(self):
        self.assertEqual(self.data["total"], 4)
        self.assertEqual(self.data["jumlah_ip"], 3)

    def test_kelompok_status(self):
        self.assertEqual(self.data["kelompok_status"]["2xx"], 2)
        self.assertEqual(self.data["kelompok_status"]["4xx"], 1)
        self.assertEqual(self.data["kelompok_status"]["5xx"], 1)

    def test_error_rate(self):
        # 2 dari 4 = 50%
        self.assertAlmostEqual(self.data["error_rate"], 50.0)

    def test_endpoint_query_digabung(self):
        teratas = {item["jalur"]: item["jumlah"] for item in self.data["top_endpoint"]}
        self.assertEqual(teratas["/login"], 3)
        self.assertEqual(teratas["/index.html"], 1)

    def test_per_jam_selalu_24(self):
        self.assertEqual(len(self.data["per_jam"]), 24)
        self.assertEqual(sum(self.data["per_jam"].values()), 4)
        self.assertEqual(self.data["per_jam"]["10"], 2)   # 10:23 dan 10:59
        self.assertEqual(self.data["per_jam"]["11"], 1)
        self.assertEqual(self.data["per_jam"]["23"], 1)   # BARIS_COMMON 23:05

    def test_ringkasan_kosong_tidak_error(self):
        data = ringkasan([])
        self.assertEqual(data["total"], 0)
        self.assertEqual(data["error_rate"], 0.0)
        self.assertEqual(data["total_byte"], 0)


class TestJalurBersih(unittest.TestCase):
    def test_buang_query(self):
        self.assertEqual(jalur_bersih("/produk?id=1"), "/produk")
        self.assertEqual(jalur_bersih("/index.html"), "/index.html")
        self.assertEqual(jalur_bersih("?x=1"), "/")


class TestRenderHtml(unittest.TestCase):
    def test_render_mengandung_data(self):
        data = ringkasan(parse_log("\n".join([BARIS_COMBINED, BARIS_COMMON])))
        html = render_html(data)
        self.assertIn("Dashboard Log Akses", html)
        self.assertIn("50.00", html)          # error rate 1/2
        self.assertIn("/index.html", html)
        self.assertIn("<html", html.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
