"""
mini_api - contoh REST API kecil memakai standard library + SQLite.

Isi paket:
  models.py   : dataclass Buku + validasi body
  storage.py  : penyimpanan SQLite (CRUD)
  app.py      : server http.server dengan routing sederhana
  test_api.py : unit test yang menyalakan server di thread

Cara menjalankan server:
  python -m mini_api.app --serve --port 8040
  (atau dari folder 03-backend: python mini_api/app.py --serve)

Jalankan tanpa --serve untuk demo singkat yang langsung selesai.
"""

import argparse
import json
import re
import threading
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

try:  # dipakai saat diimpor sebagai paket
    from .models import DataTidakValid, validasi_buku
    from .storage import StorageBuku
except ImportError:  # dijalankan langsung: python mini_api/app.py
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from mini_api.models import DataTidakValid, validasi_buku
    from mini_api.storage import StorageBuku

POLA_BUKU = re.compile(r"/buku/(\d+)")
DB_BAWAAN = Path(__file__).resolve().parent.parent / "_output" / "mini_api.sqlite3"


class HandlerBuku(BaseHTTPRequestHandler):
    server_version = "MiniAPI/1.0"

    def log_message(self, format, *args):  # noqa: A002
        if getattr(self.server, "ramai", False):
            super().log_message(format, *args)

    # ------------------------------------------------------------------ utilitas

    def _kirim_json(self, status, payload):
        badan = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(badan)))
        self.end_headers()
        if badan:
            self.wfile.write(badan)

    def _galat(self, status, kode, pesan, detail=None):
        isi = {"kode": kode, "pesan": pesan}
        if detail:
            isi["detail"] = detail
        self._kirim_json(status, {"error": isi})

    def _baca_json(self):
        try:
            panjang = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            raise DataTidakValid(["Content-Length harus berupa angka."])
        if panjang <= 0:
            raise DataTidakValid(["Body JSON wajib diisi."])
        mentah = self.rfile.read(panjang)
        try:
            return json.loads(mentah.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise DataTidakValid(["Body bukan JSON yang valid."])

    @staticmethod
    def _bagian(path):
        bagian = path.split("?", 1)
        jalur = bagian[0].rstrip("/") or "/"
        kueri = {}
        if len(bagian) == 2:
            for pasangan in bagian[1].split("&"):
                if not pasangan:
                    continue
                kunci, _, nilai = pasangan.partition("=")
                kueri[kunci] = urllib.parse.unquote(nilai)
        return jalur, kueri

    def _metode_salah(self, metode):
        self._galat(405, "metode_tidak_diizinkan", f"{metode} tidak didukung di {self.path}.")

    # ---------------------------------------------------------------------- GET

    def do_GET(self):
        jalur, kueri = self._bagian(self.path)

        if jalur == "/health":
            self._kirim_json(200, {"status": "sehat", "layanan": "mini_api"})
            return

        if jalur == "/buku":
            pencarian = kueri.get("search") or None
            daftar = self.server.storage.semua(pencarian)
            self._kirim_json(
                200, {"data": [buku.ke_dict() for buku in daftar], "total": len(daftar)}
            )
            return

        cocok = POLA_BUKU.fullmatch(jalur)
        if cocok:
            buku = self.server.storage.cari(int(cocok.group(1)))
            if buku is None:
                self._galat(404, "tidak_ditemukan", f"Buku {cocok.group(1)} tidak ada.")
                return
            self._kirim_json(200, {"data": buku.ke_dict()})
            return

        self._galat(404, "tidak_ditemukan", f"Jalur {jalur} tidak dikenal.")

    # --------------------------------------------------------------------- POST

    def do_POST(self):
        jalur, _ = self._bagian(self.path)
        if jalur != "/buku":
            self._metode_salah("POST")
            return

        try:
            data = validasi_buku(self._baca_json())
        except DataTidakValid as galat:
            self._galat(400, "data_tidak_valid", "Body buku tidak valid.", galat.masalah)
            return

        if self.server.storage.cari_judul(data["judul"]) is not None:
            self._galat(409, "konflik", f"Judul {data['judul']!r} sudah dipakai.")
            return

        buku = self.server.storage.tambah(
            data["judul"], data["penulis"], data["tahun"], data["stok"]
        )
        self._kirim_json(201, {"data": buku.ke_dict()})

    # ---------------------------------------------------------------------- PUT

    def do_PUT(self):
        jalur, _ = self._bagian(self.path)
        cocok = POLA_BUKU.fullmatch(jalur)
        if not cocok:
            self._metode_salah("PUT")
            return

        buku_id = int(cocok.group(1))
        if self.server.storage.cari(buku_id) is None:
            self._galat(404, "tidak_ditemukan", f"Buku {buku_id} tidak ada.")
            return

        try:
            data = validasi_buku(self._baca_json())
        except DataTidakValid as galat:
            self._galat(400, "data_tidak_valid", "Body buku tidak valid.", galat.masalah)
            return

        lain = self.server.storage.cari_judul(data["judul"])
        if lain is not None and lain.id != buku_id:
            self._galat(409, "konflik", f"Judul {data['judul']!r} sudah dipakai.")
            return

        buku = self.server.storage.perbarui(buku_id, data)
        self._kirim_json(200, {"data": buku.ke_dict()})

    def do_PATCH(self):
        jalur, _ = self._bagian(self.path)
        cocok = POLA_BUKU.fullmatch(jalur)
        if not cocok:
            self._metode_salah("PATCH")
            return

        buku_id = int(cocok.group(1))
        if self.server.storage.cari(buku_id) is None:
            self._galat(404, "tidak_ditemukan", f"Buku {buku_id} tidak ada.")
            return

        try:
            data = validasi_buku(self._baca_json(), sebagian=True)
        except DataTidakValid as galat:
            self._galat(400, "data_tidak_valid", "Body buku tidak valid.", galat.masalah)
            return

        if "judul" in data:
            lain = self.server.storage.cari_judul(data["judul"])
            if lain is not None and lain.id != buku_id:
                self._galat(409, "konflik", f"Judul {data['judul']!r} sudah dipakai.")
                return

        buku = self.server.storage.perbarui(buku_id, data)
        self._kirim_json(200, {"data": buku.ke_dict()})

    # ------------------------------------------------------------------- DELETE

    def do_DELETE(self):
        jalur, _ = self._bagian(self.path)
        cocok = POLA_BUKU.fullmatch(jalur)
        if not cocok:
            self._metode_salah("DELETE")
            return

        buku_id = int(cocok.group(1))
        if not self.server.storage.hapus(buku_id):
            self._galat(404, "tidak_ditemukan", f"Buku {buku_id} tidak ada.")
            return

        self.send_response(204)
        self.send_header("Content-Length", "0")
        self.end_headers()


class ServerMiniAPI(ThreadingHTTPServer):
    """ThreadingHTTPServer yang menyimpan storage dan menutupnya saat berhenti."""

    daemon_threads = True

    def __init__(self, alamat, handler, storage):
        super().__init__(alamat, handler)
        self.storage = storage
        self.ramai = False

    def server_close(self):
        super().server_close()
        self.storage.tutup()


def buat_server(host="127.0.0.1", port=0, db_path=":memory:", ramai=False):
    """Buat server (belum dijalankan). port=0 berarti pilih port acak."""
    server = ServerMiniAPI((host, port), HandlerBuku, StorageBuku(db_path))
    server.ramai = ramai
    return server


def jalankan_server(host, port, db_path):
    if db_path != ":memory:":
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    server = buat_server(host, port, db_path, ramai=True)
    print(f"mini_api berjalan di http://{host}:{server.server_address[1]}")
    print("Database:", db_path)
    print("Endpoint: GET /health, GET /buku, GET /buku/<id>, POST /buku,")
    print("          PUT /buku/<id>, PATCH /buku/<id>, DELETE /buku/<id>")
    print("Tekan Ctrl+C untuk berhenti.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDihentikan oleh pengguna.")
    finally:
        server.server_close()
        print("Server ditutup.")


def demo_singkat():
    """Nyalakan server sebentar, panggil /health, lalu matikan."""
    server = buat_server()
    benang = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
    )
    benang.start()
    basis = f"http://127.0.0.1:{server.server_address[1]}"
    print("Demo singkat mini_api di", basis)
    try:
        with urllib.request.urlopen(f"{basis}/health", timeout=5) as respons:
            print("GET /health ->", respons.status, respons.read().decode("utf-8"))
        print("Untuk server sungguhan: python -m mini_api.app --serve --port 8040")
    finally:
        server.shutdown()
        server.server_close()
        benang.join(timeout=5)
        print("Server demo dimatikan. Thread masih hidup?", benang.is_alive())


def main():
    parser = argparse.ArgumentParser(description="mini_api - REST API stdlib + SQLite")
    parser.add_argument("--serve", action="store_true", help="jalankan server (blocking)")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8040)
    parser.add_argument("--db", default=str(DB_BAWAAN), help="path file SQLite atau :memory:")
    args = parser.parse_args()

    if args.serve:
        jalankan_server(args.host, args.port, args.db)
    else:
        demo_singkat()


if __name__ == "__main__":
    main()
