"""
PROYEK AKHIR 05 - LOG DASHBOARD
Modul: log_parser.py - parser log akses format combined/common

Contoh baris yang didukung:
    127.0.0.1 - - [01/Nov/2026:10:23:45 +0700] "GET /index.html HTTP/1.1" 200 5123 "-" "curl/8.0"
    127.0.0.1 - - [01/Nov/2026:10:23:46 +0700] "GET /logo.png HTTP/1.1" 304 -

Tujuan:
1. Mengubah teks log menjadi objek EntriLog yang mudah dihitung.
2. Menghitung status code, top endpoint, error rate, dan aktivitas per jam.
3. Tetap berjalan walau ada baris rusak (baris dilewati, bukan crash).

Cara menjalankan:
    (modul ini dipakai oleh main.py dan app.py; lihat: python main.py)
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable

BULAN = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
    "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}

# Format combined; referer & user-agent opsional agar format common ikut terbaca.
POLA_LOG = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ '
    r'\[(?P<waktu>\d{2}/(?P<bulan>[A-Za-z]{3})/\d{4}:\d{2}:\d{2}:\d{2} [+-]\d{4})\] '
    r'"(?P<metode>[A-Z]+) (?P<jalur>\S+)(?: [^"]*)?" '
    r'(?P<status>\d{3}) (?P<ukuran>\d+|-)'
    r'(?: "(?P<referer>[^"]*)" "(?P<ua>[^"]*)")?'
)


@dataclass
class EntriLog:
    """Satu baris log yang berhasil diurai."""

    ip: str
    waktu: datetime
    metode: str
    jalur: str
    status: int
    ukuran: int | None
    referer: str = "-"
    user_agent: str = "-"

    @property
    def jam(self) -> str:
        return f"{self.waktu.hour:02d}"

    @property
    def gagal(self) -> bool:
        return self.status >= 400


def _parse_waktu(teks: str, bulan: str) -> datetime:
    """Urai '01/Nov/2026:10:23:45 +0700' tanpa bergantung pada locale sistem."""
    pola = re.match(
        r"(\d{2})/[A-Za-z]{3}/(\d{4}):(\d{2}):(\d{2}):(\d{2}) ([+-])(\d{2})(\d{2})",
        teks,
    )
    if not pola:
        raise ValueError(f"Format waktu tidak dikenal: {teks}")
    tanggal, tahun, jam, menit, detik, tanda, tz_jam, tz_menit = pola.groups()
    offset = timedelta(hours=int(tz_jam), minutes=int(tz_menit))
    if tanda == "-":
        offset = -offset
    return datetime(
        int(tahun),
        BULAN[bulan],
        int(tanggal),
        int(jam),
        int(menit),
        int(detik),
        tzinfo=timezone(offset),
    )


def parse_baris(baris: str) -> EntriLog | None:
    """Ubah satu baris menjadi EntriLog, atau None bila tidak cocok."""
    cocok = POLA_LOG.match(baris.strip())
    if not cocok:
        return None
    try:
        waktu = _parse_waktu(cocok.group("waktu"), cocok.group("bulan"))
        ukuran = None if cocok.group("ukuran") == "-" else int(cocok.group("ukuran"))
    except (ValueError, KeyError):
        return None
    return EntriLog(
        ip=cocok.group("ip"),
        waktu=waktu,
        metode=cocok.group("metode"),
        jalur=cocok.group("jalur"),
        status=int(cocok.group("status")),
        ukuran=ukuran,
        referer=cocok.group("referer") or "-",
        user_agent=cocok.group("ua") or "-",
    )


def parse_log(teks: str) -> list[EntriLog]:
    """Urai seluruh teks log; baris rusak/kosong dilewati."""
    hasil: list[EntriLog] = []
    for baris in teks.splitlines():
        entri = parse_baris(baris)
        if entri is not None:
            hasil.append(entri)
    return hasil


def parse_file(path: str | Path) -> list[EntriLog]:
    """Baca berkas log lalu uraikan isinya."""
    teks = Path(path).read_text(encoding="utf-8", errors="replace")
    return parse_log(teks)


def jalur_bersih(jalur: str) -> str:
    """Buang query string agar /produk?id=1 dan /produk?id=2 dihitung sama."""
    return jalur.split("?", 1)[0] or "/"


def ringkasan(entri: Iterable[EntriLog]) -> dict:
    """Hitung semua angka yang ditampilkan dashboard."""
    daftar = list(entri)
    total = len(daftar)
    per_status = Counter(str(e.status) for e in daftar)
    kelompok = Counter(f"{e.status // 100}xx" for e in daftar)
    jalur = Counter(jalur_bersih(e.jalur) for e in daftar)

    per_jam = {f"{jam:02d}": 0 for jam in range(24)}
    for e in daftar:
        per_jam[e.jam] += 1

    galat = sum(1 for e in daftar if e.gagal)
    return {
        "total": total,
        "per_status": dict(sorted(per_status.items(), key=lambda kv: int(kv[0]))),
        "kelompok_status": {k: kelompok.get(k, 0) for k in ("2xx", "3xx", "4xx", "5xx")},
        "top_endpoint": [
            {"jalur": nama, "jumlah": jumlah} for nama, jumlah in jalur.most_common(5)
        ],
        "error_rate": round(galat / total * 100, 2) if total else 0.0,
        "per_jam": per_jam,
        "metode": dict(Counter(e.metode for e in daftar).most_common()),
        "total_byte": sum(e.ukuran or 0 for e in daftar),
        "jumlah_ip": len({e.ip for e in daftar}),
    }
