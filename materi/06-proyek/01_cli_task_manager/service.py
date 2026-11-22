"""
PROYEK AKHIR 01 - CLI TASK MANAGER
Modul: service.py - logika CRUD, filter, dan statistik

Tujuan:
1. Menyembunyikan detail penyimpanan dari CLI (main.py).
2. Menyediakan tambah/daftar/selesai/hapus yang selalu konsisten dengan file.
3. Menghitung statistik ringkas (selesai, belum, per prioritas).

Cara menjalankan:
    Modul ini dipakai oleh main.py dan test_task.py.
    python main.py --demo
"""

from __future__ import annotations

from task import BOBOT_PRIORITAS, PRIORITAS_VALID, Task
from storage import JsonStorage

STATUS_VALID = ("semua", "belum", "selesai")


class TaskNotFoundError(Exception):
    """Task dengan ID tertentu tidak ada."""


class TaskService:
    def __init__(self, storage: JsonStorage):
        self.storage = storage
        self.tasks: list[Task] = [Task.from_dict(d) for d in storage.muat()]

    # ---------------------------------------------------------- internal
    def _simpan(self) -> None:
        self.storage.simpan([t.to_dict() for t in self.tasks])

    def _cari(self, task_id: int) -> Task:
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise TaskNotFoundError(f"Task dengan ID {task_id} tidak ditemukan")

    def _id_berikutnya(self) -> int:
        return max((t.id for t in self.tasks), default=0) + 1

    # ---------------------------------------------------------- CRUD
    def tambah(self, judul: str, prioritas: str = "sedang") -> Task:
        baru = Task(id=self._id_berikutnya(), judul=judul, prioritas=prioritas)
        self.tasks.append(baru)
        self._simpan()
        return baru

    def daftar(
        self,
        status: str = "semua",
        prioritas: str | None = None,
        cari: str | None = None,
    ) -> list[Task]:
        """Mengembalikan task terurut: belum selesai dulu, prioritas tinggi, lalu ID."""
        if status not in STATUS_VALID:
            raise ValueError("Status harus: " + ", ".join(STATUS_VALID))
        if prioritas is not None and prioritas not in PRIORITAS_VALID:
            raise ValueError("Prioritas harus: " + ", ".join(PRIORITAS_VALID))

        hasil = list(self.tasks)
        if status == "belum":
            hasil = [t for t in hasil if not t.selesai]
        elif status == "selesai":
            hasil = [t for t in hasil if t.selesai]
        if prioritas is not None:
            hasil = [t for t in hasil if t.prioritas == prioritas]
        if cari:
            kata = cari.strip().lower()
            hasil = [t for t in hasil if kata in t.judul.lower()]

        hasil.sort(key=lambda t: (t.selesai, -t.bobot, t.id))
        return hasil

    def selesai(self, task_id: int) -> Task:
        task = self._cari(task_id)
        task.tandai_selesai()
        self._simpan()
        return task

    def hapus(self, task_id: int) -> Task:
        task = self._cari(task_id)
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self._simpan()
        return task

    # ---------------------------------------------------------- statistik
    def statistik(self) -> dict:
        total = len(self.tasks)
        selesai = sum(1 for t in self.tasks if t.selesai)
        per_prioritas = {}
        for p in PRIORITAS_VALID:
            kelompok = [t for t in self.tasks if t.prioritas == p]
            per_prioritas[p] = {
                "total": len(kelompok),
                "selesai": sum(1 for t in kelompok if t.selesai),
                "belum": sum(1 for t in kelompok if not t.selesai),
            }

        aktif = [t for t in self.tasks if not t.selesai]
        dominan = None
        if aktif:
            # Seri jumlah diselesaikan dengan bobot prioritas (tinggi menang)
            dominan = max(
                PRIORITAS_VALID,
                key=lambda p: (per_prioritas[p]["belum"], BOBOT_PRIORITAS[p]),
            )
            if per_prioritas[dominan]["belum"] == 0:
                dominan = None

        return {
            "total": total,
            "selesai": selesai,
            "belum": total - selesai,
            "persen_selesai": round(selesai / total * 100, 1) if total else 0.0,
            "per_prioritas": per_prioritas,
            "prioritas_aktif_dominan": dominan,
        }
