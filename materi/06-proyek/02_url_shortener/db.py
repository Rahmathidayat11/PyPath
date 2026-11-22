"""
PROYEK AKHIR 02 - URL SHORTENER
Modul: db.py - validasi URL, generator kode, dan penyimpanan SQLite

Tujuan:
1. Memvalidasi URL (hanya http/https, ada domain, tanpa spasi).
2. Membuat kode pendek unik memakai modul secrets (bukan random biasa).
3. Menyimpan pemetaan kode -> URL asli beserta jumlah kunjungan di SQLite.

Cara menjalankan:
    Modul ini dipakai oleh app.py, main.py, dan test_app.py.
    python main.py --demo
"""

from __future__ import annotations

import secrets
import sqlite3
import string
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

ALFABET = string.ascii_letters + string.digits
PANJANG_KODE = 6
MAKS_URL = 2000


class URLTidakValid(ValueError):
    """Dilempar saat URL tidak lolos validasi."""


def validasi_url(url: str) -> str:
    """Mengembalikan URL yang sudah dirapikan atau melempar URLTidakValid."""
    url = (url or "").strip()
    if not url:
        raise URLTidakValid("URL tidak boleh kosong")
    if len(url) > MAKS_URL:
        raise URLTidakValid(f"URL terlalu panjang (maks {MAKS_URL} karakter)")
    if any(ch.isspace() for ch in url):
        raise URLTidakValid("URL tidak boleh mengandung spasi")
    hasil = urlparse(url)
    if hasil.scheme not in ("http", "https"):
        raise URLTidakValid("URL harus diawali http:// atau https://")
    if not hasil.netloc:
        raise URLTidakValid("URL harus memiliki domain")
    return url


def buat_kode(panjang: int = PANJANG_KODE) -> str:
    """Kode acak aman (memakai secrets.token) sepanjang `panjang` karakter."""
    return "".join(secrets.choice(ALFABET) for _ in range(panjang))


class LinkStore:
    """Akses SQLite. Satu koneksi per operasi supaya aman dipakai multi-thread."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._siapkan()

    @contextmanager
    def _koneksi(self):
        conn = sqlite3.connect(str(self.path), timeout=5)
        conn.row_factory = sqlite3.Row
        try:
            with conn:  # commit otomatis bila tidak ada exception
                yield conn
        finally:
            conn.close()

    def _siapkan(self) -> None:
        with self._koneksi() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS link (
                    kode      TEXT PRIMARY KEY,
                    url       TEXT NOT NULL,
                    dibuat    TEXT NOT NULL,
                    kunjungan INTEGER NOT NULL DEFAULT 0
                )
                """
            )

    def buat_link(self, url: str, kode: str | None = None) -> dict:
        url = validasi_url(url)
        with self._koneksi() as conn:
            if kode:
                kode = kode.strip()
                if not kode.isalnum():
                    raise URLTidakValid("Kode kustom hanya boleh huruf dan angka")
                ada = conn.execute("SELECT 1 FROM link WHERE kode = ?", (kode,)).fetchone()
                if ada:
                    raise ValueError(f"Kode '{kode}' sudah dipakai")
            else:
                for _ in range(20):
                    kandidat = buat_kode()
                    ada = conn.execute(
                        "SELECT 1 FROM link WHERE kode = ?", (kandidat,)
                    ).fetchone()
                    if not ada:
                        kode = kandidat
                        break
                else:
                    raise RuntimeError("Gagal membuat kode unik, coba lagi")
            dibuat = datetime.now().isoformat(timespec="seconds")
            conn.execute(
                "INSERT INTO link (kode, url, dibuat) VALUES (?, ?, ?)",
                (kode, url, dibuat),
            )
        hasil = self.ambil(kode)
        assert hasil is not None
        return hasil

    def ambil(self, kode: str) -> dict | None:
        with self._koneksi() as conn:
            baris = conn.execute(
                "SELECT kode, url, dibuat, kunjungan FROM link WHERE kode = ?", (kode,)
            ).fetchone()
        return dict(baris) if baris else None

    def catat_kunjungan(self, kode: str) -> bool:
        with self._koneksi() as conn:
            cursor = conn.execute(
                "UPDATE link SET kunjungan = kunjungan + 1 WHERE kode = ?", (kode,)
            )
        return cursor.rowcount > 0

    def semua(self) -> list[dict]:
        with self._koneksi() as conn:
            baris = conn.execute(
                "SELECT kode, url, dibuat, kunjungan FROM link "
                "ORDER BY kunjungan DESC, dibuat ASC"
            ).fetchall()
        return [dict(b) for b in baris]

    def statistik(self) -> dict:
        with self._koneksi() as conn:
            jumlah = conn.execute("SELECT COUNT(*) AS n FROM link").fetchone()["n"]
            total = conn.execute(
                "SELECT COALESCE(SUM(kunjungan), 0) AS n FROM link"
            ).fetchone()["n"]
        return {
            "total_link": jumlah,
            "total_kunjungan": total,
            "per_link": self.semua(),
        }
