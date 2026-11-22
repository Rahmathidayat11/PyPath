"""
PROYEK AKHIR 03 - API MONITOR
File: test_monitor.py - unit test mesin pemantau + mock server

Tujuan:
1. Menguji validasi Target, logika cek_endpoint (status, isi, retry, threshold).
2. Menguji ringkasan dan penyimpanan laporan JSON.
3. Memakai mock server sungguhan di thread (tanpa internet), selalu dimatikan.

Cara menjalankan (dari folder ini):
    python test_monitor.py
    python -m unittest discover -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from mock_server import buat_server, reset_hitungan  # noqa: E402
from monitor import (  # noqa: E402
    HasilCek,
    Target,
    cek_endpoint,
    label_status,
    ringkasan,
    simpan_laporan,
)


class TestTarget(unittest.TestCase):
    def test_default_valid(self):
        t = Target("contoh", "http://127.0.0.1:1/x")
        self.assertEqual(t.status_diharapkan, 200)
        self.assertEqual(t.retry, 2)
        self.assertEqual(t.threshold_ms, 500.0)
        self.assertIsNone(t.harus_mengandung)

    def test_nama_kosong_ditolak(self):
        with self.assertRaises(ValueError):
            Target("   ", "http://127.0.0.1/x")

    def test_url_tanpa_skema_ditolak(self):
        with self.assertRaises(ValueError):
            Target("contoh", "127.0.0.1/x")

    def test_status_di_luar_rentang_ditolak(self):
        with self.assertRaises(ValueError):
            Target("contoh", "http://127.0.0.1/x", status_diharapkan=99)

    def test_timeout_retry_threshold_ditolak(self):
        with self.subTest(field="timeout"):
            with self.assertRaises(ValueError):
                Target("contoh", "http://127.0.0.1/x", timeout=0)
        with self.subTest(field="retry"):
            with self.assertRaises(ValueError):
                Target("contoh", "http://127.0.0.1/x", retry=-1)
        with self.subTest(field="threshold"):
            with self.assertRaises(ValueError):
                Target("contoh", "http://127.0.0.1/x", threshold_ms=0)


class TestCekEndpoint(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = buat_server(port=0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.basis = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def setUp(self):
        reset_hitungan()

    def test_endpoint_sehat(self):
        hasil = cek_endpoint(
            Target("sehat", f"{self.basis}/sehat", harus_mengandung="ok")
        )
        self.assertTrue(hasil.sehat)
        self.assertEqual(hasil.kode_status, 200)
        self.assertTrue(hasil.cocok_status)
        self.assertTrue(hasil.cocok_isi)
        self.assertFalse(hasil.lambat)
        self.assertEqual(hasil.percobaan, 1)
        self.assertGreaterEqual(hasil.latensi_ms, 0.0)
        self.assertEqual(hasil.pesan, "OK")

    def test_isi_tidak_cocok_gagal_setelah_retry(self):
        hasil = cek_endpoint(
            Target("isi", f"{self.basis}/sehat", harus_mengandung="kata-yang-tidak-ada", retry=1)
        )
        self.assertFalse(hasil.sehat)
        self.assertFalse(hasil.cocok_isi)
        self.assertEqual(hasil.percobaan, 2)
        self.assertIn("Isi tidak mengandung", hasil.pesan)

    def test_error_500_gagal(self):
        hasil = cek_endpoint(Target("error", f"{self.basis}/error", retry=0))
        self.assertFalse(hasil.sehat)
        self.assertEqual(hasil.kode_status, 500)
        self.assertFalse(hasil.cocok_status)
        self.assertIn("500", hasil.pesan)
        self.assertEqual(hasil.percobaan, 1)

    def test_flaky_berhasil_setelah_retry(self):
        hasil = cek_endpoint(Target("flaky", f"{self.basis}/flaky", retry=3))
        self.assertTrue(hasil.sehat)
        self.assertEqual(hasil.percobaan, 2)
        self.assertEqual(hasil.kode_status, 200)

    def test_lambat_melewati_threshold(self):
        hasil = cek_endpoint(
            Target("lambat", f"{self.basis}/lambat", threshold_ms=100.0)
        )
        self.assertTrue(hasil.sehat)
        self.assertTrue(hasil.lambat)
        self.assertEqual(label_status(hasil), "LAMBAT")
        self.assertIn("Lambat", hasil.pesan)

    def test_jalur_tidak_dikenal_404(self):
        hasil = cek_endpoint(Target("hilang", f"{self.basis}/tidak-ada", retry=0))
        self.assertFalse(hasil.sehat)
        self.assertEqual(hasil.kode_status, 404)

    def test_koneksi_ditolak(self):
        mati = buat_server(port=0)
        port = mati.server_address[1]
        mati.server_close()
        hasil = cek_endpoint(
            Target("mati", f"http://127.0.0.1:{port}/sehat", timeout=0.5, retry=0)
        )
        self.assertFalse(hasil.sehat)
        self.assertIsNone(hasil.kode_status)
        self.assertIn("Koneksi gagal", hasil.pesan)


class TestRingkasanDanLaporan(unittest.TestCase):
    def _contoh(self, nama: str, sehat: bool, lambat: bool, latensi: float) -> HasilCek:
        return HasilCek(
            nama=nama,
            url=f"http://127.0.0.1/{nama}",
            kode_status=200 if sehat else 500,
            sehat=sehat,
            cocok_status=sehat,
            cocok_isi=sehat,
            latensi_ms=latensi,
            percobaan=1,
            lambat=lambat,
            pesan="OK" if sehat else "gagal",
        )

    def test_ringkasan_menghitung_kondisi(self):
        hasil = [
            self._contoh("a", True, False, 10.0),
            self._contoh("b", True, True, 900.0),
            self._contoh("c", False, False, 50.0),
        ]
        angka = ringkasan(hasil)
        self.assertEqual(angka["total"], 3)
        self.assertEqual(angka["sehat"], 2)
        self.assertEqual(angka["gagal"], 1)
        self.assertEqual(angka["lambat"], 1)
        self.assertEqual(angka["rata_rata_ms"], 320.0)
        self.assertEqual(angka["maks_ms"], 900.0)

    def test_ringkasan_kosong(self):
        angka = ringkasan([])
        self.assertEqual(angka["total"], 0)
        self.assertEqual(angka["rata_rata_ms"], 0.0)

    def test_label_status(self):
        self.assertEqual(label_status(self._contoh("a", True, False, 1.0)), "SEHAT")
        self.assertEqual(label_status(self._contoh("b", True, True, 1.0)), "LAMBAT")
        self.assertEqual(label_status(self._contoh("c", False, False, 1.0)), "GAGAL")

    def test_simpan_laporan_json(self):
        hasil = [self._contoh("a", True, False, 12.5)]
        with tempfile.TemporaryDirectory() as tmp:
            tujuan = Path(tmp) / "sub" / "laporan.json"
            ditulis = simpan_laporan(hasil, tujuan)
            self.assertTrue(ditulis.exists())
            data = json.loads(tujuan.read_text(encoding="utf-8"))
        self.assertIn("dibuat", data)
        self.assertEqual(data["ringkasan"]["total"], 1)
        self.assertEqual(data["hasil"][0]["nama"], "a")
        self.assertTrue(data["hasil"][0]["sehat"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
