"""
MODUL 03 - BACKEND PYTHON
File 06: Menjadi Konsumen API (REST Client) dengan urllib

Tujuan:
  1. Memahami cara memanggil API dari sisi klien memakai standard library.
  2. Mengirim GET, POST dengan body JSON, dan header kustom.
  3. Menangani timeout, HTTPError (status 4xx/5xx), dan URLError (gagal konek).
  4. Menguji klien terhadap server lokal yang dinyalakan sendiri di thread.

Cara menjalankan:
  python 06_rest_client.py            # mode demo (default, otomatis selesai)
  python 06_rest_client.py --serve    # menyalakan server contoh di port 8010

Catatan:
  - Demo menyalakan server di thread dengan port acak, lalu mematikannya di blok
    finally. Tanpa flag --serve program tidak akan menggantung.
  - Library eksternal seperti `requests` tidak wajib; urllib sudah cukup.
    Kalau ingin mencoba requests: pip install requests
"""

import argparse
import json
import socket
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TIMEOUT_BAWAAN = 5


# =============================================================================
# BAGIAN 1: Server contoh (hanya untuk bahan uji klien)
# =============================================================================


class HandlerContoh(BaseHTTPRequestHandler):
    """Server kecil dengan beberapa endpoint untuk melatih klien HTTP."""

    server_version = "ServerContoh/1.0"

    def log_message(self, format, *args):  # noqa: A002 - nama mengikuti standar
        """Matikan log bawaan agar keluaran demo tetap rapi."""
        if getattr(self.server, "ramai", False):
            super().log_message(format, *args)

    # ------------------------------------------------------------------ utilitas

    def _kirim(self, status, payload, tipe="application/json"):
        badan = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{tipe}; charset=utf-8")
        self.send_header("Content-Length", str(len(badan)))
        self.end_headers()
        self.wfile.write(badan)

    def _baca_json(self):
        panjang = int(self.headers.get("Content-Length") or 0)
        if panjang <= 0:
            return None
        mentah = self.rfile.read(panjang)
        try:
            return json.loads(mentah.decode("utf-8"))
        except json.JSONDecodeError:
            return "BUKAN_JSON"

    def _galat(self, status, kode, pesan):
        self._kirim(status, {"error": {"kode": kode, "pesan": pesan}})

    # -------------------------------------------------------------------- routing

    def do_GET(self):
        jalur = urllib.parse.urlsplit(self.path).path
        if jalur == "/health":
            self._kirim(200, {"status": "sehat", "waktu": time.time()})
        elif jalur == "/buku":
            self._kirim(200, {"data": self.server.buku, "total": len(self.server.buku)})
        elif jalur == "/echo":
            self._kirim(
                200,
                {
                    "jalur": jalur,
                    "header_diterima": {
                        "X-Siswa": self.headers.get("X-Siswa"),
                        "User-Agent": self.headers.get("User-Agent"),
                        "Accept": self.headers.get("Accept"),
                    },
                },
            )
        elif jalur == "/lambat":
            time.sleep(1.5)
            self._kirim(200, {"pesan": "akhirnya selesai juga"})
        elif jalur == "/galat/404":
            self._galat(404, "tidak_ditemukan", "Endpoint sengaja tidak ada.")
        elif jalur == "/galat/500":
            self._galat(500, "kesalahan_server", "Server sengaja error.")
        else:
            self._galat(404, "tidak_ditemukan", f"Jalur {jalur} tidak dikenal.")

    def do_POST(self):
        jalur = urllib.parse.urlsplit(self.path).path
        if jalur != "/buku":
            self._galat(404, "tidak_ditemukan", f"Jalur {jalur} tidak dikenal.")
            return

        payload = self._baca_json()
        if payload == "BUKAN_JSON":
            self._galat(400, "json_tidak_valid", "Body bukan JSON yang valid.")
            return
        if not isinstance(payload, dict) or not payload.get("judul"):
            self._galat(400, "data_tidak_valid", "Field 'judul' wajib diisi.")
            return

        self.server.urutan += 1
        buku = {
            "id": self.server.urutan,
            "judul": str(payload["judul"]),
            "penulis": str(payload.get("penulis") or "Tanpa Nama"),
            "tahun": int(payload.get("tahun") or 0),
        }
        self.server.buku.append(buku)
        self._kirim(201, {"data": buku})


# =============================================================================
# BAGIAN 2: Klien HTTP memakai urllib.request
# =============================================================================


def minta_json(url, metode="GET", data=None, headers=None, timeout=TIMEOUT_BAWAAN):
    """Panggil API dan kembalikan dict hasil yang seragam.

    Bentuk hasil:
      {"ok": True,  "status": 200, "data": ..., "headers": {...}}
      {"ok": False, "jenis": "HTTPError" | "URLError" | "Timeout", ...}
    """
    header = {"Accept": "application/json", "User-Agent": "KlienBelajar/1.0"}
    if headers:
        header.update(headers)

    badan = None
    if data is not None:
        badan = json.dumps(data).encode("utf-8")
        header["Content-Type"] = "application/json"

    permintaan = urllib.request.Request(url, data=badan, headers=header, method=metode)

    try:
        with urllib.request.urlopen(permintaan, timeout=timeout) as respons:
            teks = respons.read().decode("utf-8", "replace")
            return {
                "ok": True,
                "status": respons.status,
                "data": json.loads(teks) if teks else None,
                "headers": dict(respons.headers),
            }
    except urllib.error.HTTPError as galat:
        # HTTPError tetap membawa body respons, jadi kita bisa membaca pesan galatnya.
        teks = galat.read().decode("utf-8", "replace")
        try:
            isi = json.loads(teks) if teks else None
        except json.JSONDecodeError:
            isi = teks
        return {
            "ok": False,
            "jenis": "HTTPError",
            "status": galat.code,
            "data": isi,
            "pesan": f"Server menjawab dengan status {galat.code}.",
        }
    except urllib.error.URLError as galat:
        # URLError muncul saat koneksi gagal: DNS gagal, port tertutup, timeout konek.
        alasan = galat.reason
        if isinstance(alasan, (TimeoutError, socket.timeout)):
            return {
                "ok": False,
                "jenis": "Timeout",
                "status": None,
                "pesan": f"Koneksi melebihi batas waktu {timeout} detik.",
            }
        return {
            "ok": False,
            "jenis": "URLError",
            "status": None,
            "pesan": f"Gagal terhubung: {alasan}",
        }
    except (TimeoutError, socket.timeout):
        return {
            "ok": False,
            "jenis": "Timeout",
            "status": None,
            "pesan": f"Respons melebihi batas waktu {timeout} detik.",
        }


def tampilkan(judul, hasil):
    print(f"\n--- {judul} ---")
    if hasil["ok"]:
        print("status :", hasil["status"])
        print("data   :", json.dumps(hasil["data"], ensure_ascii=False))
    else:
        print("jenis  :", hasil["jenis"])
        print("status :", hasil["status"])
        print("pesan  :", hasil["pesan"])
        if hasil.get("data") is not None:
            print("data   :", json.dumps(hasil["data"], ensure_ascii=False))
    return hasil


def cari_port_tertutup():
    """Cari port yang kemungkinan besar tidak ada servernya."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as soket:
        soket.bind(("127.0.0.1", 0))
        return soket.getsockname()[1]


# =============================================================================
# BAGIAN 3: Demo otomatis
# =============================================================================


def jalankan_demo():
    server = ThreadingHTTPServer(("127.0.0.1", 0), HandlerContoh)
    server.daemon_threads = True
    server.buku = [{"id": 1, "judul": "Belajar Python", "penulis": "Rani", "tahun": 2023}]
    server.urutan = 1
    server.ramai = False

    benang = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
    )
    benang.start()

    basis = f"http://127.0.0.1:{server.server_address[1]}"
    print("=== DEMO REST CLIENT (urllib.request) ===")
    print("Server uji berjalan di:", basis)

    try:
        # 1. GET sederhana
        hasil = minta_json(f"{basis}/health")
        tampilkan("1. GET /health", hasil)

        # 2. POST dengan body JSON
        hasil = minta_json(
            f"{basis}/buku",
            metode="POST",
            data={"judul": "Backend Itu Rapi", "penulis": "Dimas", "tahun": 2025},
        )
        tampilkan("2. POST /buku", hasil)

        # 3. GET daftar setelah ada data baru
        hasil = minta_json(f"{basis}/buku")
        tampilkan("3. GET /buku", hasil)

        # 4. Header kustom
        hasil = minta_json(f"{basis}/echo", headers={"X-Siswa": "kelas-backend"})
        tampilkan("4. GET /echo dengan header kustom", hasil)

        # 5. HTTPError: status 4xx/5xx tidak dilempar sebagai exception biasa
        hasil = minta_json(f"{basis}/galat/404")
        tampilkan("5. HTTPError dari /galat/404", hasil)

        # 6. URLError: koneksi ke port yang tidak melayani apa pun
        port_mati = cari_port_tertutup()
        hasil = minta_json(f"http://127.0.0.1:{port_mati}/health", timeout=1)
        tampilkan("6. URLError ke port tertutup", hasil)

        # 7. Timeout: server butuh 1,5 detik, klien hanya menunggu 0,3 detik
        mulai = time.perf_counter()
        hasil = minta_json(f"{basis}/lambat", timeout=0.3)
        selesai = time.perf_counter()
        tampilkan("7. Timeout pada endpoint lambat", hasil)
        print(f"durasi : {selesai - mulai:.2f} detik")

        print("\n=== RINGKASAN ===")
        print("GET/POST JSON      : berhasil lewat urllib.request.Request")
        print("Header kustom      : terkirim dan terbaca di server")
        print("HTTPError          : ditangkap, body galat tetap bisa dibaca")
        print("URLError/Timeout   : ditangkap tanpa membuat program berhenti")

    finally:
        server.shutdown()
        server.server_close()
        benang.join(timeout=5)
        print("\nServer uji dimatikan. Thread masih hidup?", benang.is_alive())
        print("Demo selesai.")


# =============================================================================
# BAGIAN 4: Mode server manual
# =============================================================================


def jalankan_server(host, port):
    server = ThreadingHTTPServer((host, port), HandlerContoh)
    server.daemon_threads = True
    server.buku = [{"id": 1, "judul": "Belajar Python", "penulis": "Rani", "tahun": 2023}]
    server.urutan = 1
    server.ramai = False

    print(f"Server contoh berjalan di http://{host}:{port}")
    print("Coba endpoint: /health, /buku, /echo, /galat/404, /lambat")
    print("Tekan Ctrl+C untuk berhenti.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDihentikan oleh pengguna.")
    finally:
        server.server_close()
        print("Server ditutup.")


def main():
    parser = argparse.ArgumentParser(description="Demo REST client dengan urllib")
    grup = parser.add_mutually_exclusive_group()
    grup.add_argument("--demo", action="store_true", help="jalankan demo otomatis (default)")
    grup.add_argument("--serve", action="store_true", help="nyalakan server contoh saja")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8010)
    args = parser.parse_args()

    if args.serve:
        jalankan_server(args.host, args.port)
    else:
        jalankan_demo()


if __name__ == "__main__":
    main()
