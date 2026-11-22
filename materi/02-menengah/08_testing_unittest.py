"""
MODUL 02 - MENENGAH PYTHON
File 08: Unit Testing dengan unittest

Tujuan:
1. Menulis test case memakai unittest.TestCase.
2. Memakai assertEqual, assertTrue, assertAlmostEqual, assertRaises.
3. Memakai setUp dan tearDown untuk menyiapkan serta membersihkan fixture.
4. Menjalankan banyak kasus uji sekaligus dengan subTest.
5. Mengganti fungsi eksternal memakai unittest.mock.patch.
6. Menjalankan suite dengan unittest.main(exit=False) lalu mencetak ringkasan.

Cara menjalankan:
    python 08_testing_unittest.py
"""
from __future__ import annotations

import unittest
from unittest.mock import patch

# ============================================================
# KODE YANG DIUJI
# ============================================================


def tambah(a: int, b: int) -> int:
    return a + b


def bagi(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("pembagi tidak boleh nol")
    return a / b


def normalisasi_nama(nama: str) -> str:
    return " ".join(nama.strip().split()).title()


def ambil_tarif_pajak() -> float:
    """Di dunia nyata fungsi ini membaca konfigurasi atau layanan luar."""
    return 0.11


def hitung_pajak(nilai: int) -> int:
    return int(nilai * ambil_tarif_pajak())


class Keranjang:
    def __init__(self) -> None:
        self.isi: dict[str, tuple[int, int]] = {}

    def tambah(self, nama: str, jumlah: int, harga: int) -> None:
        if jumlah <= 0:
            raise ValueError("jumlah harus lebih dari nol")
        self.isi[nama] = (jumlah, harga)

    def total(self) -> int:
        return sum(jumlah * harga for jumlah, harga in self.isi.values())

    def kosongkan(self) -> None:
        self.isi.clear()


# ============================================================
# TEST CASE
# ============================================================


class UjiMatematika(unittest.TestCase):
    def test_tambah(self) -> None:
        self.assertEqual(tambah(2, 3), 5)

    def test_bagi(self) -> None:
        self.assertAlmostEqual(bagi(7, 2), 3.5, places=4)

    def test_bagi_dengan_nol(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            bagi(1, 0)

    def test_banyak_kasus_subtest(self) -> None:
        kasus = [(1, 2, 3), (0, 0, 0), (-1, 1, 0), (100, 200, 300)]
        for a, b, hasil in kasus:
            with self.subTest(a=a, b=b):
                self.assertEqual(tambah(a, b), hasil)


class UjiTeks(unittest.TestCase):
    def test_normalisasi(self) -> None:
        self.assertEqual(normalisasi_nama("  budi   santoso "), "Budi Santoso")

    def test_hasil_tidak_kosong(self) -> None:
        self.assertTrue(normalisasi_nama("sari"))


class UjiKeranjang(unittest.TestCase):
    def setUp(self) -> None:
        print("    setUp: menyiapkan keranjang baru")
        self.keranjang = Keranjang()
        self.keranjang.tambah("apel", 3, 2000)

    def tearDown(self) -> None:
        print("    tearDown: mengosongkan keranjang")
        self.keranjang.kosongkan()

    def test_total(self) -> None:
        self.assertEqual(self.keranjang.total(), 6000)

    def test_tambah_item_lain(self) -> None:
        self.keranjang.tambah("jeruk", 2, 1500)
        self.assertEqual(self.keranjang.total(), 9000)

    def test_jumlah_tidak_valid(self) -> None:
        with self.assertRaises(ValueError):
            self.keranjang.tambah("mangga", 0, 5000)


class UjiPajak(unittest.TestCase):
    @patch("__main__.ambil_tarif_pajak", return_value=0.10)
    def test_hitung_pajak_dengan_mock(self, mock_tarif) -> None:
        self.assertEqual(hitung_pajak(100_000), 10_000)
        mock_tarif.assert_called_once()


# ============================================================
if __name__ == "__main__":
    print("=== menjalankan suite unittest ===")
    program = unittest.main(argv=["08_testing_unittest.py"], exit=False, verbosity=2)
    hasil = program.result

    print("\n=== ringkasan ===")
    print(f"test dijalankan : {hasil.testsRun}")
    print(f"gagal           : {len(hasil.failures)}")
    print(f"error           : {len(hasil.errors)}")
    print(f"dilewati        : {len(hasil.skipped)}")

    if hasil.wasSuccessful():
        print("status          : semua test lulus")
    else:
        print("status          : ada test yang perlu diperbaiki")
