"""
PROYEK AKHIR 01 - CLI TASK MANAGER
Modul: task.py - model data dan validasi

Tujuan:
1. Mendefinisikan satu task memakai dataclass (id, judul, prioritas, status).
2. Memusatkan validasi di __post_init__ supaya data dari file/CLI selalu bersih.
3. Menyediakan to_dict/from_dict untuk penyimpanan JSON.

Cara menjalankan:
    Modul ini dipakai oleh service.py, main.py, dan test_task.py.
    python main.py --demo
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

PRIORITAS_VALID: tuple[str, ...] = ("rendah", "sedang", "tinggi")
BOBOT_PRIORITAS: dict[str, int] = {"rendah": 1, "sedang": 2, "tinggi": 3}
JUDUL_MAKS = 120


def waktu_sekarang() -> str:
    """Waktu lokal dalam format yang mudah dibaca dan diurutkan."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@dataclass
class Task:
    """Satu pekerjaan di dalam task manager."""

    id: int
    judul: str
    prioritas: str = "sedang"
    selesai: bool = False
    dibuat: str = field(default_factory=waktu_sekarang)
    diselesaikan: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.id, int) or isinstance(self.id, bool) or self.id < 1:
            raise ValueError("ID task harus bilangan bulat positif")

        self.judul = str(self.judul).strip()
        if not self.judul:
            raise ValueError("Judul task tidak boleh kosong")
        if len(self.judul) > JUDUL_MAKS:
            raise ValueError(f"Judul task maksimal {JUDUL_MAKS} karakter")

        self.prioritas = str(self.prioritas).strip().lower()
        if self.prioritas not in PRIORITAS_VALID:
            raise ValueError(
                "Prioritas tidak dikenal, pilih: " + ", ".join(PRIORITAS_VALID)
            )

        self.selesai = bool(self.selesai)
        if self.selesai and not self.diselesaikan:
            self.diselesaikan = waktu_sekarang()
        if not self.selesai:
            self.diselesaikan = None

    @property
    def bobot(self) -> int:
        """Angka pembanding prioritas (tinggi paling besar)."""
        return BOBOT_PRIORITAS[self.prioritas]

    def tandai_selesai(self) -> "Task":
        """Menandai task selesai (idempoten) dan mencatat waktunya."""
        if not self.selesai:
            self.selesai = True
            self.diselesaikan = waktu_sekarang()
        return self

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "judul": self.judul,
            "prioritas": self.prioritas,
            "selesai": self.selesai,
            "dibuat": self.dibuat,
            "diselesaikan": self.diselesaikan,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """Membuat Task dari dict JSON; nilai yang hilang memakai default."""
        return cls(
            id=int(data.get("id", 0)),
            judul=data.get("judul", ""),
            prioritas=data.get("prioritas", "sedang"),
            selesai=bool(data.get("selesai", False)),
            dibuat=data.get("dibuat") or waktu_sekarang(),
            diselesaikan=data.get("diselesaikan"),
        )

    def __str__(self) -> str:
        tanda = "x" if self.selesai else " "
        return f"[{tanda}] #{self.id:<2} [{self.prioritas:<6}] {self.judul}"
