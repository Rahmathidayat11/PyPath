"""Penyimpanan SQLite untuk paket mini_api."""

import sqlite3
import threading
from typing import List, Optional

try:
    from .models import Buku
except ImportError:  # dijalankan langsung sebagai skrip
    from models import Buku


SKEMA = """
CREATE TABLE IF NOT EXISTS buku (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    judul   TEXT    NOT NULL,
    penulis TEXT    NOT NULL,
    tahun   INTEGER NOT NULL CHECK (tahun BETWEEN 1000 AND 2100),
    stok    INTEGER NOT NULL DEFAULT 0 CHECK (stok >= 0)
);
"""


class StorageBuku:
    """Akses SQLite dengan koneksi tunggal yang dijaga lock.

    check_same_thread=False agar server multithread bisa memakai koneksi yang sama,
    sedangkan lock memastikan tidak ada dua operasi tulis yang bertabrakan.
    """

    def __init__(self, path: str = ":memory:"):
        self.path = path
        self._koneksi = sqlite3.connect(path, check_same_thread=False)
        self._koneksi.row_factory = sqlite3.Row
        self._kunci = threading.Lock()
        with self._koneksi:
            self._koneksi.execute(SKEMA)

    # ------------------------------------------------------------------ baca

    def semua(self, search: Optional[str] = None) -> List[Buku]:
        with self._kunci:
            if search:
                pola = f"%{search.lower()}%"
                baris = self._koneksi.execute(
                    "SELECT * FROM buku "
                    "WHERE lower(judul) LIKE ? OR lower(penulis) LIKE ? "
                    "ORDER BY id",
                    (pola, pola),
                ).fetchall()
            else:
                baris = self._koneksi.execute(
                    "SELECT * FROM buku ORDER BY id"
                ).fetchall()
        return [Buku.dari_baris(item) for item in baris]

    def cari(self, buku_id: int) -> Optional[Buku]:
        with self._kunci:
            baris = self._koneksi.execute(
                "SELECT * FROM buku WHERE id = ?", (buku_id,)
            ).fetchone()
        return Buku.dari_baris(baris)

    def cari_judul(self, judul: str) -> Optional[Buku]:
        with self._kunci:
            baris = self._koneksi.execute(
                "SELECT * FROM buku WHERE judul = ? COLLATE NOCASE", (judul,)
            ).fetchone()
        return Buku.dari_baris(baris)

    # ------------------------------------------------------------------ tulis

    def tambah(self, judul: str, penulis: str, tahun: int, stok: int = 0) -> Buku:
        with self._kunci, self._koneksi:
            kursor = self._koneksi.execute(
                "INSERT INTO buku (judul, penulis, tahun, stok) VALUES (?, ?, ?, ?)",
                (judul, penulis, tahun, stok),
            )
            buku_id = kursor.lastrowid
        return self.cari(buku_id)

    def perbarui(self, buku_id: int, perubahan: dict) -> Optional[Buku]:
        kolom_diizinkan = {"judul", "penulis", "tahun", "stok"}
        dipakai = {kunci: nilai for kunci, nilai in perubahan.items() if kunci in kolom_diizinkan}
        if not dipakai:
            return self.cari(buku_id)

        potongan = ", ".join(f"{kunci} = ?" for kunci in dipakai)
        nilai = list(dipakai.values()) + [buku_id]
        with self._kunci, self._koneksi:
            kursor = self._koneksi.execute(
                f"UPDATE buku SET {potongan} WHERE id = ?", nilai
            )
        if kursor.rowcount == 0:
            return None
        return self.cari(buku_id)

    def hapus(self, buku_id: int) -> bool:
        with self._kunci, self._koneksi:
            kursor = self._koneksi.execute("DELETE FROM buku WHERE id = ?", (buku_id,))
        return kursor.rowcount > 0

    # ------------------------------------------------------------------ siklus

    def tutup(self):
        with self._kunci:
            self._koneksi.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.tutup()
        return False
