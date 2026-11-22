"""
MODUL 03 - BACKEND PYTHON
File 01: REST API dengan Standard Library (http.server)

Tujuan:
1. Membuat REST API CRUD sederhana dengan http.server.BaseHTTPRequestHandler.
2. Memahami routing manual, body JSON, dan status code HTTP (200, 201, 400, 404, 405, 500).
3. Menjalankan server di thread terpisah, lalu mengujinya dengan urllib.request.
4. Memastikan server selalu dimatikan (shutdown) agar program tidak menggantung.

Cara menjalankan:
    python 01_http_server_stdlib.py                    # mode demo (default), server dimatikan otomatis
    python 01_http_server_stdlib.py --serve            # server nyata di http://127.0.0.1:8000
    python 01_http_server_stdlib.py --serve --port 9000

Endpoint:
    GET    /health
    GET    /buku
    GET    /buku/<id>
    POST   /buku
    PUT    /buku/<id>
    DELETE /buku/<id>
"""

import argparse
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib import error, request
from urllib.parse import urlsplit


# ============================================================
# Lapisan data: penyimpanan in-memory yang aman untuk banyak thread
# ============================================================
class GudangBuku:
    """Menyimpan data buku di memori (cukup untuk latihan, bukan produksi)."""

    def __init__(self):
        self._kunci = threading.Lock()
        self._data = {}
        self._urutan = 0
        self.tambah({"judul": "Belajar Python dari Nol", "penulis": "Budi Santoso", "tahun": 2023})
        self.tambah({"judul": "Arsitektur API Modern", "penulis": "Sari Dewi", "tahun": 2024})

    def semua(self):
        with self._kunci:
            return [dict(item) for item in self._data.values()]

    def ambil(self, buku_id):
        with self._kunci:
            item = self._data.get(buku_id)
            return dict(item) if item is not None else None

    def tambah(self, data):
        with self._kunci:
            self._urutan += 1
            item = {"id": self._urutan, **data}
            self._data[self._urutan] = item
            return dict(item)

    def ubah(self, buku_id, data):
        with self._kunci:
            item = self._data.get(buku_id)
            if item is None:
                return None
            item.update(data)
            return dict(item)

    def hapus(self, buku_id):
        with self._kunci:
            return self._data.pop(buku_id, None) is not None


# ============================================================
# Validasi sederhana (dipakai juga oleh file-file berikutnya)
# ============================================================
class DataTidakValid(ValueError):
    """Dilempar bila body request tidak sesuai aturan."""

    def __init__(self, masalah):
        self.masalah = list(masalah)
        super().__init__("; ".join(self.masalah))


def validasi_buku(payload, sebagian=False):
    """Kembalikan dict bersih, atau lempar DataTidakValid berisi daftar masalah.

    sebagian=True dipakai untuk PUT/PATCH: hanya field yang dikirim yang divalidasi.
    """
    if not isinstance(payload, dict):
        raise DataTidakValid(["body harus berupa objek JSON"])

    masalah = []
    hasil = {}

    if not sebagian or "judul" in payload:
        judul = payload.get("judul")
        if not isinstance(judul, str) or not judul.strip():
            masalah.append("judul wajib diisi dan berupa teks")
        elif len(judul.strip()) > 200:
            masalah.append("judul maksimal 200 karakter")
        else:
            hasil["judul"] = judul.strip()

    if not sebagian or "penulis" in payload:
        penulis = payload.get("penulis")
        if not isinstance(penulis, str) or not penulis.strip():
            masalah.append("penulis wajib diisi dan berupa teks")
        elif len(penulis.strip()) > 100:
            masalah.append("penulis maksimal 100 karakter")
        else:
            hasil["penulis"] = penulis.strip()

    if not sebagian or "tahun" in payload:
        tahun = payload.get("tahun")
        # bool adalah subclass int, jadi harus dicek lebih dulu
        if isinstance(tahun, bool) or not isinstance(tahun, int):
            masalah.append("tahun wajib berupa bilangan bulat")
        elif not 1000 <= tahun <= 2100:
            masalah.append("tahun harus di antara 1000 dan 2100")
        else:
            hasil["tahun"] = tahun

    if masalah:
        raise DataTidakValid(masalah)

    if sebagian and not hasil:
        raise DataTidakValid(["tidak ada field yang bisa diubah (judul, penulis, tahun)"])

    return hasil


# ============================================================
# Lapisan HTTP: handler dan routing manual
# ============================================================
class HandlerBuku(BaseHTTPRequestHandler):
    """Handler tunggal yang menangani semua endpoint /buku."""

    server_version = "BelajarBackend/1.0"
    diam = True  # set False agar log bawaan http.server ikut tampil

    # --- utilitas respons ---
    def log_message(self, format, *args):
        if not self.diam:
            super().log_message(format, *args)

    def _kirim_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            # klien sudah memutus koneksi, tidak perlu diteruskan
            pass

    def _galat(self, status, kode, pesan, detail=None):
        return self._kirim_json(
            status,
            {"error": {"kode": kode, "pesan": pesan, "detail": detail or []}},
        )

    def _baca_json(self):
        panjang = self.headers.get("Content-Length")
        if not panjang:
            raise DataTidakValid(["body JSON wajib dikirim"])
        try:
            panjang = int(panjang)
        except ValueError:
            raise DataTidakValid(["header Content-Length tidak valid"])
        mentah = self.rfile.read(panjang)
        try:
            return json.loads(mentah.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise DataTidakValid(["body bukan JSON yang valid"])

    # --- endpoint ---
    def _buat_buku(self):
        bersih = validasi_buku(self._baca_json())
        item = self.server.gudang.tambah(bersih)
        return self._kirim_json(201, {"data": item})

    def _ubah_buku(self, buku_id):
        bersih = validasi_buku(self._baca_json(), sebagian=True)
        item = self.server.gudang.ubah(buku_id, bersih)
        if item is None:
            return self._galat(404, "tidak_ditemukan", f"Buku id {buku_id} tidak ditemukan")
        return self._kirim_json(200, {"data": item})

    def _hapus_buku(self, buku_id):
        if not self.server.gudang.hapus(buku_id):
            return self._galat(404, "tidak_ditemukan", f"Buku id {buku_id} tidak ditemukan")
        return self._kirim_json(200, {"data": {"id": buku_id, "terhapus": True}})

    # --- dispatcher ---
    def _tangani(self, metode):
        path = urlsplit(self.path).path
        if len(path) > 1:
            path = path.rstrip("/")

        try:
            cocok_id = re.fullmatch(r"/buku/(\d+)", path)

            if path == "/health":
                if metode != "GET":
                    return self._galat(405, "metode_tidak_diizinkan", "Gunakan GET untuk /health")
                return self._kirim_json(
                    200, {"status": "ok", "jumlah_buku": len(self.server.gudang.semua())}
                )

            if path == "/buku":
                if metode == "GET":
                    data = self.server.gudang.semua()
                    return self._kirim_json(200, {"data": data, "total": len(data)})
                if metode == "POST":
                    return self._buat_buku()
                return self._galat(405, "metode_tidak_diizinkan", f"Metode {metode} tidak didukung untuk /buku")

            if cocok_id:
                buku_id = int(cocok_id.group(1))
                if metode == "GET":
                    item = self.server.gudang.ambil(buku_id)
                    if item is None:
                        return self._galat(404, "tidak_ditemukan", f"Buku id {buku_id} tidak ditemukan")
                    return self._kirim_json(200, {"data": item})
                if metode == "PUT":
                    return self._ubah_buku(buku_id)
                if metode == "DELETE":
                    return self._hapus_buku(buku_id)
                return self._galat(405, "metode_tidak_diizinkan", f"Metode {metode} tidak didukung untuk /buku/{buku_id}")

            return self._galat(404, "tidak_ditemukan", f"Path {path} tidak ditemukan")

        except DataTidakValid as e:
            return self._galat(400, "validasi", "Data yang dikirim tidak valid", e.masalah)
        except Exception as e:  # jaring pengaman: jangan biarkan server mati
            return self._galat(500, "internal", f"Kesalahan server: {e}")

    def do_GET(self):
        self._tangani("GET")

    def do_POST(self):
        self._tangani("POST")

    def do_PUT(self):
        self._tangani("PUT")

    def do_DELETE(self):
        self._tangani("DELETE")


# ============================================================
# Utilitas server
# ============================================================
def buat_server(port=0, host="127.0.0.1", gudang=None, diam=True):
    """Buat server (belum dijalankan). port=0 berarti pilih port acak yang kosong."""
    handler = type("HandlerBukuAktif", (HandlerBuku,), {"diam": diam})
    server = ThreadingHTTPServer((host, port), handler)
    server.daemon_threads = True
    server.gudang = gudang if gudang is not None else GudangBuku()
    return server


def panggil(base, metode, path, data=None, timeout=5):
    """Panggil endpoint memakai urllib.request, kembalikan (status, payload)."""
    body = json.dumps(data).encode("utf-8") if data is not None else None
    kepala = {"Content-Type": "application/json"} if body is not None else {}
    req = request.Request(base + path, data=body, headers=kepala, method=metode)
    try:
        with request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


def _cetak(metode, path, status, payload):
    ringkas = json.dumps(payload, ensure_ascii=False)
    if len(ringkas) > 96:
        ringkas = ringkas[:93] + "..."
    print(f"  {metode:<6} {path:<14} -> {status}  {ringkas}")


# ============================================================
# Mode demo: server hidup sebentar lalu dimatikan
# ============================================================
def jalankan_demo():
    print("=== Demo REST API dengan http.server ===")
    server = buat_server(port=0)
    thread = threading.Thread(target=server.serve_forever, name="server-demo", daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    print(f"Server berjalan di {base}")

    langkah = [
        ("GET", "/health", None),
        ("GET", "/buku", None),
        ("POST", "/buku", {"judul": "Clean Code", "penulis": "Robert Martin", "tahun": 2008}),
        ("GET", "/buku/3", None),
        ("PUT", "/buku/3", {"judul": "Clean Code (edisi revisi)", "tahun": 2009}),
        ("DELETE", "/buku/3", None),
        ("GET", "/buku/3", None),
        ("POST", "/buku", {"judul": "", "tahun": "dua ribu"}),
        ("POST", "/buku/1", None),
        ("GET", "/tidak-ada", None),
    ]

    try:
        for metode, path, data in langkah:
            status, payload = panggil(base, metode, path, data)
            _cetak(metode, path, status, payload)
        print(f"Total buku tersisa: {len(server.gudang.semua())}")
    finally:
        # shutdown() menghentikan loop serve_forever, server_close() menutup socket.
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

    print(f"Server dimatikan. Thread masih hidup? {thread.is_alive()}")


def jalankan_server(host, port):
    server = buat_server(port=port, host=host, diam=False)
    alamat = f"http://{host}:{server.server_address[1]}"
    print(f"Server berjalan di {alamat} (Ctrl+C untuk berhenti)")
    print("Coba di terminal lain:")
    print(f"  curl {alamat}/buku")
    print(f'  curl -X POST {alamat}/buku -H "Content-Type: application/json" -d "{{\\"judul\\":\\"Buku Baru\\",\\"penulis\\":\\"Ani\\",\\"tahun\\":2025}}"')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan oleh pengguna.")
    finally:
        server.server_close()


def main():
    parser = argparse.ArgumentParser(description="REST API buku dengan standard library")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--demo", action="store_true", help="demo otomatis lalu matikan server (default)")
    mode.add_argument("--serve", action="store_true", help="jalankan server sungguhan")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    if args.serve:
        jalankan_server(args.host, args.port)
    else:
        jalankan_demo()


if __name__ == "__main__":
    main()
