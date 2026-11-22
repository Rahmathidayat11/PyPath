"""
PROYEK AKHIR 01 - CLI TASK MANAGER
File: test_task.py - unit test untuk task, storage, dan service

Tujuan:
1. Menguji validasi Task dan konversi dict.
2. Menguji penyimpanan JSON (termasuk atomic write & file rusak).
3. Menguji CRUD, filter, dan statistik TaskService.

Cara menjalankan (dari folder ini):
    python -m unittest discover -v
    python test_task.py
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from service import TaskNotFoundError, TaskService  # noqa: E402
from storage import JsonStorage, StorageError  # noqa: E402
from task import Task  # noqa: E402


class TestTask(unittest.TestCase):
    def test_task_valid_memakai_default(self):
        task = Task(1, "Belajar Python")
        self.assertEqual(task.prioritas, "sedang")
        self.assertFalse(task.selesai)
        self.assertIsNone(task.diselesaikan)
        self.assertTrue(task.dibuat)

    def test_judul_kosong_ditolak(self):
        with self.assertRaises(ValueError):
            Task(1, "   ")

    def test_judul_terlalu_panjang_ditolak(self):
        with self.assertRaises(ValueError):
            Task(1, "x" * 121)

    def test_prioritas_tidak_dikenal_ditolak(self):
        with self.assertRaises(ValueError):
            Task(1, "Belajar", "sangat-tinggi")

    def test_id_harus_positif(self):
        with self.assertRaises(ValueError):
            Task(0, "Belajar")

    def test_tandai_selesai_mengisi_waktu(self):
        task = Task(1, "Belajar")
        task.tandai_selesai()
        self.assertTrue(task.selesai)
        self.assertIsNotNone(task.diselesaikan)

    def test_bolak_balik_dict(self):
        asli = Task(3, "  Menulis test  ", "tinggi")
        salinan = Task.from_dict(asli.to_dict())
        self.assertEqual(salinan.id, 3)
        self.assertEqual(salinan.judul, "Menulis test")
        self.assertEqual(salinan.prioritas, "tinggi")
        self.assertFalse(salinan.selesai)


class TestStorage(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.path = Path(self._tmp.name) / "data" / "tasks.json"
        self.storage = JsonStorage(self.path)

    def tearDown(self):
        self._tmp.cleanup()

    def test_file_belum_ada_mengembalikan_list_kosong(self):
        self.assertEqual(self.storage.muat(), [])

    def test_simpan_lalu_muat(self):
        data = [{"id": 1, "judul": "A"}, {"id": 2, "judul": "B"}]
        self.storage.simpan(data)
        self.assertEqual(self.storage.muat(), data)
        # tidak meninggalkan file sementara
        sisa = [p.name for p in self.path.parent.iterdir() if p.name.startswith(".tmp_")]
        self.assertEqual(sisa, [])

    def test_file_rusak_menghasilkan_storage_error(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text("{bukan json", encoding="utf-8")
        with self.assertRaises(StorageError):
            self.storage.muat()


class TestService(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.path = Path(self._tmp.name) / "tasks.json"
        self.service = TaskService(JsonStorage(self.path))

    def tearDown(self):
        self._tmp.cleanup()

    def test_tambah_memberi_id_berurutan(self):
        a = self.service.tambah("Tugas A")
        b = self.service.tambah("Tugas B", "tinggi")
        self.assertEqual((a.id, b.id), (1, 2))
        self.assertEqual(len(self.service.daftar()), 2)

    def test_selesai_dan_filter_status(self):
        self.service.tambah("A")
        self.service.tambah("B")
        self.service.selesai(1)
        belum = self.service.daftar(status="belum")
        sudah = self.service.daftar(status="selesai")
        self.assertEqual([t.id for t in belum], [2])
        self.assertEqual([t.id for t in sudah], [1])

    def test_filter_prioritas_dan_cari(self):
        self.service.tambah("Belajar Python", "tinggi")
        self.service.tambah("Belajar SQL", "rendah")
        self.service.tambah("Olahraga", "tinggi")
        tinggi = self.service.daftar(prioritas="tinggi")
        self.assertEqual(len(tinggi), 2)
        cari = self.service.daftar(cari="belajar")
        self.assertEqual({t.judul for t in cari}, {"Belajar Python", "Belajar SQL"})

    def test_urutan_belum_selesai_dan_prioritas(self):
        self.service.tambah("Rendah", "rendah")
        self.service.tambah("Tinggi", "tinggi")
        self.service.tambah("Sedang", "sedang")
        self.service.selesai(2)
        urutan = [t.judul for t in self.service.daftar()]
        self.assertEqual(urutan, ["Sedang", "Rendah", "Tinggi"])

    def test_hapus_task(self):
        self.service.tambah("A")
        dihapus = self.service.hapus(1)
        self.assertEqual(dihapus.judul, "A")
        self.assertEqual(self.service.daftar(), [])
        with self.assertRaises(TaskNotFoundError):
            self.service.hapus(99)

    def test_statistik(self):
        self.service.tambah("A", "tinggi")
        self.service.tambah("B", "tinggi")
        self.service.tambah("C", "rendah")
        self.service.selesai(1)
        stat = self.service.statistik()
        self.assertEqual(stat["total"], 3)
        self.assertEqual(stat["selesai"], 1)
        self.assertEqual(stat["belum"], 2)
        self.assertEqual(stat["per_prioritas"]["tinggi"]["belum"], 1)
        self.assertEqual(stat["prioritas_aktif_dominan"], "tinggi")

    def test_data_bertahan_setelah_service_baru(self):
        self.service.tambah("Persisten", "tinggi")
        self.service.selesai(1)
        service_baru = TaskService(JsonStorage(self.path))
        daftar = service_baru.daftar()
        self.assertEqual(len(daftar), 1)
        self.assertTrue(daftar[0].selesai)

    def test_selesai_id_tidak_ada(self):
        with self.assertRaises(TaskNotFoundError):
            self.service.selesai(42)


if __name__ == "__main__":
    unittest.main(verbosity=2)
