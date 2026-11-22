"""
PROYEK AKHIR 01 - CLI TASK MANAGER
Modul: storage.py - persistensi JSON dengan atomic write

Tujuan:
1. Membaca/menulis daftar task sebagai JSON.
2. Menulis lewat file sementara + os.replace supaya file tidak pernah setengah jadi.
3. Mengubah error format menjadi StorageError yang mudah ditangani pemanggil.

Cara menjalankan:
    Modul ini dipakai oleh service.py dan test_task.py.
    python main.py --demo
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path


class StorageError(Exception):
    """Gagal membaca atau menulis file data."""


class JsonStorage:
    """Penyimpanan list-of-dict sederhana di satu file JSON."""

    def __init__(self, path: str | Path):
        self.path = Path(path)

    def muat(self) -> list[dict]:
        if not self.path.exists():
            return []
        try:
            teks = self.path.read_text(encoding="utf-8").strip()
            if not teks:
                return []
            data = json.loads(teks)
        except (OSError, json.JSONDecodeError) as e:
            raise StorageError(f"Gagal membaca {self.path.name}: {e}") from e
        if not isinstance(data, list):
            raise StorageError(f"Isi {self.path.name} harus berupa list task")
        return data

    def simpan(self, data: list[dict]) -> None:
        """Menulis atomik: tulis ke file sementara, lalu os.replace()."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        teks = json.dumps(data, indent=2, ensure_ascii=False)
        fd, nama_sementara = tempfile.mkstemp(
            dir=str(self.path.parent), prefix=".tmp_tasks_", suffix=".json"
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as berkas:
                berkas.write(teks)
                berkas.flush()
                os.fsync(berkas.fileno())
            os.replace(nama_sementara, self.path)
        except BaseException:
            Path(nama_sementara).unlink(missing_ok=True)
            raise
