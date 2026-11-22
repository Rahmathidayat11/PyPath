"""
MODUL 03 - BACKEND PYTHON
File 09: Pagination, Pencarian, dan Pengurutan pada Endpoint Daftar

Tujuan:
  1. Menerima query parameter page, limit, search, sort, dan arah.
  2. Memvalidasi parameter sebelum dipakai (jangan percaya input klien).
  3. Mengembalikan metadata pagination yang lengkap dan konsisten.
  4. Memakai fungsi inti yang sama untuk demo langsung maupun server HTTP.

Cara menjalankan:
  python 09_api_pagination_filter.py            # demo fungsi (default)
  python 09_api_pagination_filter.py --serve    # server manual di port 8030

Contoh URL saat mode server:
  http://127.0.0.1:8030/buku?page=2&limit=5&search=python&sort=tahun&arah=desc
"""

import argparse
import json
import math
import threading
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

KOLOM_BOLEH_URUT = ("id", "judul", "penulis", "tahun", "stok")
ARAH_BOLEH = ("asc", "desc")
LIMIT_MAKSIMAL = 100


# =============================================================================
# BAGIAN 1: Data contoh
# =============================================================================

JUDUL_CONTOH = [
    "Dasar Python untuk Pemula",
    "Jaringan Komputer Praktis",
    "Basis Data Relasional",
    "Keamanan Aplikasi Web",
    "Algoritma dan Struktur Data",
    "Pemrograman Berorientasi Objek",
    "REST API dari Nol",
    "Docker untuk Pemula",
    "Linux untuk Pengembang",
    "Pengujian Otomatis dengan Python",
    "Pola Desain Perangkat Lunak",
    "Sistem Operasi Modern",
    "Komputasi Awan",
    "Analisis Data dengan Pandas",
    "Pemrograman Jaringan dengan Socket",
    "Arsitektur Aplikasi Berlapis",
    "Manajemen Konfigurasi",
    "Dokumentasi Teknis yang Baik",
    "Refactoring Kode Legacy",
    "Pemantauan dan Logging",
    "Mikroservis Tanpa Drama",
    "SQL Lanjutan",
    "Etika Profesi Teknologi",
]

PENULIS_CONTOH = [
    "Rani Pratama",
    "Dimas Saputra",
    "Sari Wulandari",
    "Bagus Nugroho",
    "Intan Permata",
    "Yoga Hidayat",
]


def buat_data(jumlah=23):
    """Buat data contoh yang deterministik (tidak berubah tiap dijalankan)."""
    data = []
    for i in range(jumlah):
        data.append(
            {
                "id": i + 1,
                "judul": JUDUL_CONTOH[i % len(JUDUL_CONTOH)],
                "penulis": PENULIS_CONTOH[i % len(PENULIS_CONTOH)],
                "tahun": 2005 + (i * 7) % 20,
                "stok": (i * 5 + 3) % 17,
            }
        )
    return data


# =============================================================================
# BAGIAN 2: Validasi parameter
# =============================================================================


class ParameterTidakValid(ValueError):
    """Berisi daftar masalah agar bisa ditampilkan ke klien sekaligus."""

    def __init__(self, masalah):
        self.masalah = masalah
        super().__init__("; ".join(masalah))


def _ke_int(nilai, nama, bawaan, minimum, maksimum, masalah):
    if nilai is None or nilai == "":
        return bawaan
    try:
        angka = int(str(nilai))
    except (TypeError, ValueError):
        masalah.append(f"{nama} harus berupa angka bulat (diterima: {nilai!r}).")
        return bawaan
    if angka < minimum:
        masalah.append(f"{nama} minimal {minimum} (diterima: {angka}).")
    if angka > maksimum:
        masalah.append(f"{nama} maksimal {maksimum} (diterima: {angka}).")
    return angka


def baca_parameter(kueri, defaults=None):
    """Validasi seluruh query parameter. Kueri berupa dict str -> str."""
    defaults = defaults or {}
    masalah = []

    page = _ke_int(kueri.get("page"), "page", defaults.get("page", 1), 1, 1_000_000, masalah)
    limit = _ke_int(
        kueri.get("limit"), "limit", defaults.get("limit", 5), 1, LIMIT_MAKSIMAL, masalah
    )

    sort = (kueri.get("sort") or defaults.get("sort") or "id").strip().lower()
    if sort not in KOLOM_BOLEH_URUT:
        masalah.append(
            f"sort harus salah satu dari {', '.join(KOLOM_BOLEH_URUT)} (diterima: {sort!r})."
        )

    arah = (kueri.get("arah") or defaults.get("arah") or "asc").strip().lower()
    if arah not in ARAH_BOLEH:
        masalah.append(f"arah harus 'asc' atau 'desc' (diterima: {arah!r}).")

    search = kueri.get("search")
    search = search.strip() if isinstance(search, str) else None
    if search and len(search) > 100:
        masalah.append("search maksimal 100 karakter.")
    if search == "":
        search = None

    if masalah:
        raise ParameterTidakValid(masalah)

    return {"page": page, "limit": limit, "sort": sort, "arah": arah, "search": search}


# =============================================================================
# BAGIAN 3: Inti pagination dan filter
# =============================================================================


def ambil_daftar(data, page=1, limit=5, search=None, sort="id", arah="asc"):
    """Kembalikan (daftar_halaman, metadata) dari data penuh."""
    if sort not in KOLOM_BOLEH_URUT:
        raise ParameterTidakValid([f"sort tidak dikenal: {sort}"])
    if arah not in ARAH_BOLEH:
        raise ParameterTidakValid([f"arah tidak dikenal: {arah}"])
    if page < 1:
        raise ParameterTidakValid(["page minimal 1"])
    if not 1 <= limit <= LIMIT_MAKSIMAL:
        raise ParameterTidakValid([f"limit harus di antara 1 dan {LIMIT_MAKSIMAL}"])

    hasil = list(data)
    if search:
        kata = search.lower()
        hasil = [
            item
            for item in hasil
            if kata in str(item["judul"]).lower() or kata in str(item["penulis"]).lower()
        ]

    # Urutkan dengan kunci yang aman untuk tipe campuran.
    def kunci(item):
        nilai = item[sort]
        return (0, nilai) if isinstance(nilai, (int, float)) else (1, str(nilai).lower())

    hasil.sort(key=kunci, reverse=(arah == "desc"))

    total = len(hasil)
    total_halaman = math.ceil(total / limit) if total else 0
    mulai = (page - 1) * limit
    selesai = mulai + limit
    halaman = hasil[mulai:selesai]

    meta = {
        "page": page,
        "limit": limit,
        "total": total,
        "total_halaman": total_halaman,
        "jumlah_di_halaman_ini": len(halaman),
        "ada_sebelumnya": page > 1,
        "ada_berikutnya": page < total_halaman,
        "sort": sort,
        "arah": arah,
        "search": search,
    }
    return halaman, meta


def tangani_daftar(data, kueri):
    """Bungkus validasi + pagination menjadi (status, body) siap dikirim."""
    try:
        parameter = baca_parameter(kueri)
    except ParameterTidakValid as galat:
        return 400, {
            "error": {
                "kode": "parameter_tidak_valid",
                "pesan": "Query parameter tidak valid.",
                "detail": galat.masalah,
            }
        }

    halaman, meta = ambil_daftar(
        data,
        page=parameter["page"],
        limit=parameter["limit"],
        search=parameter["search"],
        sort=parameter["sort"],
        arah=parameter["arah"],
    )
    return 200, {"data": halaman, "meta": meta}


# =============================================================================
# BAGIAN 4: Tampilan demo
# =============================================================================


def cetak_tabel(baris, judul):
    print(f"\n--- {judul} ---")
    print(f"{'ID':>3}  {'JUDUL':<36}{'PENULIS':<18}{'TAHUN':>6}{'STOK':>6}")
    print("-" * 72)
    for item in baris:
        judul_pendek = item["judul"] if len(item["judul"]) <= 34 else item["judul"][:31] + "..."
        print(
            f"{item['id']:>3}  {judul_pendek:<36}{item['penulis']:<18}"
            f"{item['tahun']:>6}{item['stok']:>6}"
        )


def cetak_meta(meta):
    print("meta  :", json.dumps(meta, ensure_ascii=False))


def jalankan_demo():
    data = buat_data()
    print("=== DEMO PAGINATION, SEARCH, DAN SORT ===")
    print("Total data tersedia:", len(data))

    skenario = [
        ("Halaman 1 (default)", {}),
        ("Halaman 2, limit 5", {"page": "2", "limit": "5"}),
        ("Cari kata 'python'", {"search": "python"}),
        ("Urut tahun terbaru", {"sort": "tahun", "arah": "desc"}),
        ("Cari 'jaringan' + urut stok desc", {"search": "jaringan", "sort": "stok", "arah": "desc"}),
        ("Halaman di luar jangkauan", {"page": "99", "limit": "5"}),
    ]

    for judul, kueri in skenario:
        status, body = tangani_daftar(data, kueri)
        url_contoh = "/buku?" + urllib.parse.urlencode(kueri) if kueri else "/buku"
        print(f"\n[status {status}] {url_contoh}")
        if status != 200:
            print(json.dumps(body, ensure_ascii=False, indent=2))
            continue
        cetak_tabel(body["data"], judul)
        cetak_meta(body["meta"])

    # Validasi parameter gagal
    print("\n--- Contoh parameter tidak valid ---")
    kueri_buruk = {"page": "0", "limit": "999", "sort": "warna", "arah": "naik"}
    status, body = tangani_daftar(data, kueri_buruk)
    print("status :", status)
    print(json.dumps(body, ensure_ascii=False, indent=2))

    print("\n=== RINGKASAN ===")
    print("Flatten data -> filter -> urutkan -> potong per halaman")
    print("Metadata memberi tahu klien posisi halaman dan total data")
    print("Parameter divalidasi lebih dulu; error dikirim sebagai 400 dengan detail")


# =============================================================================
# BAGIAN 5: Server opsional
# =============================================================================


def buat_handler(data):
    class HandlerDaftar(BaseHTTPRequestHandler):
        server_version = "ServerDaftar/1.0"

        def log_message(self, format, *args):  # noqa: A002
            pass

        def do_GET(self):
            bagian = urllib.parse.urlsplit(self.path)
            jalur = bagian.path.rstrip("/") or "/"
            if jalur == "/health":
                status, body = 200, {"status": "sehat", "total_data": len(data)}
            elif jalur == "/buku":
                kueri = {k: v[0] for k, v in urllib.parse.parse_qs(bagian.query).items()}
                status, body = tangani_daftar(data, kueri)
            else:
                status, body = 404, {
                    "error": {"kode": "tidak_ditemukan", "pesan": f"Jalur {jalur} tidak dikenal."}
                }

            badan = json.dumps(body, ensure_ascii=False, indent=2).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(badan)))
            self.end_headers()
            self.wfile.write(badan)

    return HandlerDaftar


def jalankan_demo_server(host, port):
    server = ThreadingHTTPServer((host, port), buat_handler(buat_data()))
    server.daemon_threads = True
    print(f"Server daftar buku di http://{host}:{port}/buku")
    print("Contoh: /buku?page=2&limit=5&search=python&sort=tahun&arah=desc")
    print("Tekan Ctrl+C untuk berhenti.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDihentikan oleh pengguna.")
    finally:
        server.server_close()
        print("Server ditutup.")


# =============================================================================
# BAGIAN 6: Mode demo dengan server di thread (bukti integrasi HTTP)
# =============================================================================


def demo_lewat_http():
    data = buat_data()
    server = ThreadingHTTPServer(("127.0.0.1", 0), buat_handler(data))
    server.daemon_threads = True
    benang = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
    )
    benang.start()
    basis = f"http://127.0.0.1:{server.server_address[1]}"
    print("\n=== UJI LEWAT HTTP: GET /buku?page=2&limit=4&sort=judul ===")
    try:
        url = f"{basis}/buku?page=2&limit=4&sort=judul&arah=asc"
        with urllib.request.urlopen(url, timeout=5) as respons:
            body = json.loads(respons.read().decode("utf-8"))
        print("status:", respons.status)
        cetak_tabel(body["data"], "Hasil lewat HTTP")
        cetak_meta(body["meta"])

        url = f"{basis}/buku?page=abc"
        try:
            urllib.request.urlopen(url, timeout=5)
        except urllib.error.HTTPError as galat:
            print("\nstatus :", galat.code, "untuk page=abc")
            print(galat.read().decode("utf-8"))
    finally:
        server.shutdown()
        server.server_close()
        benang.join(timeout=5)
        print("Server uji dimatikan. Thread masih hidup?", benang.is_alive())


def main():
    parser = argparse.ArgumentParser(description="Demo pagination dan filter")
    grup = parser.add_mutually_exclusive_group()
    grup.add_argument("--demo", action="store_true", help="demo langsung (default)")
    grup.add_argument("--serve", action="store_true", help="jalankan server manual")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8030)
    args = parser.parse_args()

    if args.serve:
        jalankan_demo_server(args.host, args.port)
    else:
        jalankan_demo()
        demo_lewat_http()


if __name__ == "__main__":
    main()
