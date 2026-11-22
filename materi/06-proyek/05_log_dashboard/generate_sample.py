"""
PROYEK AKHIR 05 - LOG DASHBOARD
Modul: generate_sample.py - pembuat log akses contoh yang realistis

Tujuan:
1. Menyediakan data uji >= 200 baris tanpa perlu server web sungguhan.
2. Membuat pola yang masuk akal: endpoint populer, status error sesekali,
   metode GET/POST, ukuran respons, referer, dan user-agent.
3. Hasil bersifat deterministik (seed tetap) agar dashboard mudah dibandingkan.

Cara menjalankan (dari folder ini):
    python generate_sample.py                 -> data/access.log (240 baris)
    python generate_sample.py --jumlah 500    -> jumlah baris lain
"""

from __future__ import annotations

import argparse
import random
from datetime import date, datetime, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
BERKAS_LOG = BASE_DIR / "data" / "access.log"

BULAN_SINGKAT = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]

# (jalur, bobot, kemungkinan status)
ENDPOINT: list[tuple[str, int, list[int]]] = [
    ("/", 18, [200, 200, 200, 304]),
    ("/api/produk", 16, [200, 200, 200, 500]),
    ("/produk/detail", 12, [200, 200, 304]),
    ("/gambar/banner.png", 10, [200, 200, 304]),
    ("/keranjang", 9, [200, 200, 302]),
    ("/checkout", 8, [200, 201, 302, 500]),
    ("/login", 7, [200, 200, 302, 401]),
    ("/api/rekomendasi", 6, [200, 200, 500]),
    ("/daftar", 5, [200, 400]),
    ("/admin", 4, [401, 403]),
    ("/tidak-ada", 3, [404]),
    ("/logout", 2, [302]),
]

METODE_KHUSUS = {
    "/login": ["POST", "POST", "GET"],
    "/checkout": ["POST"],
    "/logout": ["GET", "POST"],
    "/daftar": ["GET", "POST"],
}

IP_CONTOH = [
    "10.0.0.12", "10.0.0.27", "10.0.0.31", "10.0.0.45",
    "10.0.0.58", "10.0.0.63", "10.0.0.77", "10.0.0.91",
    "192.168.1.14", "192.168.1.25",
]

USER_AGENT = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_4) Safari/605.1",
    "Mozilla/5.0 (X11; Linux x86_64) Firefox/125.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) Mobile/15E148",
    "curl/8.4.0",
    "Googlebot/2.1 (+http://www.google.com/bot.html)",
]

REFERER = [
    "-", "-", "-", "-",
    "https://example.com/",
    "https://example.com/daftar",
    "https://google.com/search?q=toko+online",
]


def _format_waktu(waktu: datetime) -> str:
    """Format tanggal gaya log web (bulan selalu Inggris, bukan locale mesin)."""
    return (
        f"{waktu.day:02d}/{BULAN_SINGKAT[waktu.month - 1]}/{waktu.year}:"
        f"{waktu.hour:02d}:{waktu.minute:02d}:{waktu.second:02d} +0700"
    )


def _pilih_endpoint(rnd: random.Random) -> tuple[str, list[int]]:
    jalur, _, status = rnd.choices(ENDPOINT, weights=[e[1] for e in ENDPOINT], k=1)[0]
    return jalur, status


def _ukuran(rnd: random.Random, status: int) -> int | None:
    if status == 304:
        return None  # respons tanpa body, gaya log "-"
    if status >= 500:
        return rnd.randint(180, 600)
    if status >= 400:
        return rnd.randint(120, 900)
    return rnd.randint(320, 9000)


def baris_log(rnd: random.Random, waktu: datetime) -> str:
    jalur, pilihan_status = _pilih_endpoint(rnd)
    status = rnd.choice(pilihan_status)
    metode = rnd.choice(METODE_KHUSUS.get(jalur, ["GET", "GET", "GET", "POST"]))
    ukuran = _ukuran(rnd, status)
    ukuran_teks = "-" if ukuran is None else str(ukuran)
    ip = rnd.choice(IP_CONTOH)
    referer = rnd.choice(REFERER)
    ua = rnd.choice(USER_AGENT)
    return (
        f'{ip} - - [{_format_waktu(waktu)}] "{metode} {jalur} HTTP/1.1" '
        f'{status} {ukuran_teks} "{referer}" "{ua}"'
    )


def tulis_log(
    path: str | Path | None = None,
    jumlah: int = 240,
    seed: int = 42,
) -> Path:
    """Tulis log contoh ke path (default data/access.log) lalu kembalikan path."""
    if jumlah < 1:
        raise ValueError("jumlah baris minimal 1")
    tujuan = Path(path) if path else BERKAS_LOG
    tujuan.parent.mkdir(parents=True, exist_ok=True)

    rnd = random.Random(seed)
    awal_hari = datetime.combine(date.today(), datetime.min.time())
    waktu_list = []
    for i in range(jumlah):
        # Jam dirotasi agar semua jam 00-23 terisi (grafik per jam tidak kosong).
        jam = i % 24
        waktu_list.append(
            awal_hari
            + timedelta(
                hours=jam,
                minutes=rnd.randint(0, 59),
                seconds=rnd.randint(0, 59),
            )
        )
    waktu_list.sort()

    baris = [baris_log(rnd, waktu) for waktu in waktu_list]
    tujuan.write_text("\n".join(baris) + "\n", encoding="utf-8")
    return tujuan


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pembuat log akses contoh.")
    parser.add_argument("--jumlah", type=int, default=240, help="jumlah baris (default: 240)")
    parser.add_argument("--keluaran", default=str(BERKAS_LOG), help="lokasi berkas log")
    args = parser.parse_args(argv)

    tujuan = tulis_log(args.keluaran, args.jumlah)
    print(f"Log contoh ditulis: {tujuan} ({args.jumlah} baris)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
