"""Unit test untuk paket mini_api.

Server dinyalakan di thread pada port acak, setiap test memakai HTTP sungguhan,
lalu server dimatikan di tearDownClass sehingga tidak ada proses yang menggantung.

Jalankan dari folder 03-backend:
  python -m unittest mini_api.test_api -v
"""

import json
import threading
import unittest
import urllib.error
import urllib.request

from mini_api.app import buat_server


class TestMiniAPI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = buat_server(port=0)
        cls.benang = threading.Thread(
            target=cls.server.serve_forever,
            kwargs={"poll_interval": 0.05},
            daemon=True,
        )
        cls.benang.start()
        host, port = cls.server.server_address
        cls.basis = f"http://{host}:{port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.benang.join(timeout=5)

    # ------------------------------------------------------------------ helper

    def minta(self, metode, jalur, payload=None):
        data = None
        header = {}
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            header["Content-Type"] = "application/json"
        permintaan = urllib.request.Request(
            self.basis + jalur, data=data, headers=header, method=metode
        )
        try:
            with urllib.request.urlopen(permintaan, timeout=5) as respons:
                teks = respons.read().decode("utf-8")
                return respons.status, json.loads(teks) if teks else None
        except urllib.error.HTTPError as galat:
            teks = galat.read().decode("utf-8")
            return galat.code, json.loads(teks) if teks else None

    def setUp(self):
        """Mulai setiap test dengan database kosong."""
        status, body = self.minta("GET", "/buku")
        self.assertEqual(status, 200)
        for item in body["data"]:
            self.minta("DELETE", f"/buku/{item['id']}")

    def buat_contoh(self, judul="Belajar Backend", penulis="Rani", tahun=2024, stok=3):
        status, body = self.minta(
            "POST",
            "/buku",
            {"judul": judul, "penulis": penulis, "tahun": tahun, "stok": stok},
        )
        self.assertEqual(status, 201, body)
        return body["data"]

    # -------------------------------------------------------------------- test

    def test_health(self):
        status, body = self.minta("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(body["status"], "sehat")

    def test_daftar_awal_kosong(self):
        status, body = self.minta("GET", "/buku")
        self.assertEqual(status, 200)
        self.assertEqual(body["data"], [])
        self.assertEqual(body["total"], 0)

    def test_buat_buku(self):
        buku = self.buat_contoh()
        self.assertEqual(buku["judul"], "Belajar Backend")
        self.assertEqual(buku["penulis"], "Rani")
        self.assertEqual(buku["tahun"], 2024)
        self.assertEqual(buku["stok"], 3)
        self.assertIsInstance(buku["id"], int)

    def test_detail_buku(self):
        buku = self.buat_contoh()
        status, body = self.minta("GET", f"/buku/{buku['id']}")
        self.assertEqual(status, 200)
        self.assertEqual(body["data"], buku)

    def test_validasi_body_gagal(self):
        status, body = self.minta(
            "POST", "/buku", {"judul": "", "penulis": 123, "tahun": "dua ribu", "stok": -1}
        )
        self.assertEqual(status, 400)
        self.assertEqual(body["error"]["kode"], "data_tidak_valid")
        self.assertGreaterEqual(len(body["error"]["detail"]), 3)

    def test_judul_duplikat(self):
        self.buat_contoh(judul="Unik Sekali")
        status, body = self.minta(
            "POST", "/buku", {"judul": "unik sekali", "penulis": "Lain", "tahun": 2020}
        )
        self.assertEqual(status, 409)
        self.assertEqual(body["error"]["kode"], "konflik")

    def test_put_dan_patch(self):
        buku = self.buat_contoh()

        status, body = self.minta(
            "PUT",
            f"/buku/{buku['id']}",
            {"judul": "Judul Baru", "penulis": "Dimas", "tahun": 2025, "stok": 1},
        )
        self.assertEqual(status, 200)
        self.assertEqual(body["data"]["judul"], "Judul Baru")
        self.assertEqual(body["data"]["penulis"], "Dimas")

        status, body = self.minta("PATCH", f"/buku/{buku['id']}", {"stok": 9})
        self.assertEqual(status, 200)
        self.assertEqual(body["data"]["stok"], 9)
        self.assertEqual(body["data"]["judul"], "Judul Baru")
        self.assertEqual(body["data"]["penulis"], "Dimas")

    def test_hapus_buku(self):
        buku = self.buat_contoh()
        status, body = self.minta("DELETE", f"/buku/{buku['id']}")
        self.assertEqual(status, 204)
        self.assertIsNone(body)

        status, body = self.minta("GET", f"/buku/{buku['id']}")
        self.assertEqual(status, 404)
        self.assertEqual(body["error"]["kode"], "tidak_ditemukan")

    def test_hapus_buku_tidak_ada(self):
        status, body = self.minta("DELETE", "/buku/999")
        self.assertEqual(status, 404)

    def test_pencarian(self):
        self.buat_contoh(judul="Python untuk Backend", penulis="Rani")
        self.buat_contoh(judul="Jaringan Komputer", penulis="Dimas")

        status, body = self.minta("GET", "/buku?search=python")
        self.assertEqual(status, 200)
        self.assertEqual(body["total"], 1)
        self.assertEqual(body["data"][0]["judul"], "Python untuk Backend")

        status, body = self.minta("GET", "/buku?search=dimas")
        self.assertEqual(body["total"], 1)
        self.assertEqual(body["data"][0]["penulis"], "Dimas")

    def test_jalur_tidak_dikenal(self):
        status, body = self.minta("GET", "/penulis")
        self.assertEqual(status, 404)
        self.assertEqual(body["error"]["kode"], "tidak_ditemukan")

    def test_metode_tidak_diizinkan(self):
        status, body = self.minta("PATCH", "/buku")
        self.assertEqual(status, 405)
        self.assertEqual(body["error"]["kode"], "metode_tidak_diizinkan")

    def test_body_bukan_json(self):
        permintaan = urllib.request.Request(
            self.basis + "/buku",
            data=b"ini bukan json",
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            urllib.request.urlopen(permintaan, timeout=5)
            self.fail("Seharusnya mendapat HTTPError 400")
        except urllib.error.HTTPError as galat:
            body = json.loads(galat.read().decode("utf-8"))
            self.assertEqual(galat.code, 400)
            self.assertEqual(body["error"]["kode"], "data_tidak_valid")

    def test_koneksi_masih_hidup_setelah_error(self):
        self.minta("POST", "/buku", {"judul": ""})
        status, body = self.minta("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(body["status"], "sehat")


if __name__ == "__main__":
    unittest.main(verbosity=2)
