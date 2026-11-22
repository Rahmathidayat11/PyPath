"""
MODUL 03 - BACKEND PYTHON
File 08: Upload dan Download File dengan http.server (standard library)

Tujuan:
  1. Menerima body biner (bukan JSON) lewat POST dan menyimpannya ke disk.
  2. Mengirim kembali file lewat GET dengan header yang benar.
  3. Memvalidasi nama file agar tidak bisa keluar dari folder upload.
  4. Menguji alur upload -> daftar -> download -> cek isi secara otomatis.

Cara menjalankan:
  python 08_upload_file_stdlib.py            # demo otomatis (default)
  python 08_upload_file_stdlib.py --serve    # server manual di port 8020

Catatan:
  - Demo memakai folder _output/uploads yang dibuat lalu dibersihkan lagi.
  - Server selalu dimatikan di blok finally, jadi tidak ada proses menggantung.

Endpoint:
  POST /upload?nama=nama_file.txt   body = isi file (biner mentah)
  GET  /files                       daftar file (JSON)
  GET  /files/<nama>                unduh isi file
  GET  /health                      cek server hidup
"""

import argparse
import hashlib
import json
import re
import shutil
import threading
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).parent / "_output"
FOLDER_UPLOAD = BASE / "uploads"
POLA_NAMA = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
BATAS_UKURAN = 2 * 1024 * 1024  # 2 MB agar latihan tetap ringan


def nama_aman(nama: str) -> str:
    """Tolak nama yang kosong, terlalu aneh, atau mencoba keluar folder."""
    nama = (nama or "").strip()
    if not nama:
        raise ValueError("Parameter 'nama' wajib diisi.")
    if nama in (".", "..") or "/" in nama or "\\" in nama:
        raise ValueError("Nama file tidak boleh mengandung pemisah folder.")
    if not POLA_NAMA.fullmatch(nama):
        raise ValueError("Nama file hanya boleh huruf, angka, titik, garis bawah, strip.")
    return nama


def sidik_jari(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# =============================================================================
# BAGIAN 1: Handler upload/download
# =============================================================================


class HandlerUpload(BaseHTTPRequestHandler):
    server_version = "ServerUpload/1.0"

    def log_message(self, format, *args):  # noqa: A002
        if getattr(self.server, "ramai", False):
            super().log_message(format, *args)

    # ------------------------------------------------------------------ utilitas

    @property
    def folder(self) -> Path:
        return self.server.folder_upload

    def _kirim_json(self, status, payload):
        badan = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(badan)))
        self.end_headers()
        self.wfile.write(badan)

    def _kirim_galat(self, status, kode, pesan):
        self._kirim_json(status, {"error": {"kode": kode, "pesan": pesan}})

    def _kirim_file(self, path: Path, nama: str):
        data = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Content-Disposition", f'attachment; filename="{nama}"')
        self.send_header("X-Checksum-Sha256", sidik_jari(data))
        self.end_headers()
        self.wfile.write(data)

    # -------------------------------------------------------------------- GET

    def do_GET(self):
        bagian = urllib.parse.urlsplit(self.path)
        jalur = bagian.path.rstrip("/") or "/"

        if jalur == "/health":
            self._kirim_json(200, {"status": "sehat", "folder": str(self.folder)})
            return

        if jalur == "/files":
            daftar = []
            for path in sorted(self.folder.glob("*")):
                if path.is_file():
                    data = path.read_bytes()
                    daftar.append(
                        {"nama": path.name, "ukuran": len(data), "sha256": sidik_jari(data)}
                    )
            self._kirim_json(200, {"data": daftar, "total": len(daftar)})
            return

        awalan = "/files/"
        if jalur.startswith(awalan):
            try:
                nama = nama_aman(urllib.parse.unquote(jalur[len(awalan):]))
            except ValueError as galat:
                self._kirim_galat(400, "nama_tidak_valid", str(galat))
                return
            path = self.folder / nama
            if not path.is_file():
                self._kirim_galat(404, "tidak_ditemukan", f"File {nama} tidak ada.")
                return
            self._kirim_file(path, nama)
            return

        self._kirim_galat(404, "tidak_ditemukan", f"Jalur {jalur} tidak dikenal.")

    # -------------------------------------------------------------------- POST

    def do_POST(self):
        bagian = urllib.parse.urlsplit(self.path)
        if bagian.path.rstrip("/") != "/upload":
            self._kirim_galat(404, "tidak_ditemukan", "Gunakan POST /upload?nama=...")
            return

        kueri = urllib.parse.parse_qs(bagian.query)
        try:
            nama = nama_aman((kueri.get("nama") or [""])[0])
        except ValueError as galat:
            self._kirim_galat(400, "nama_tidak_valid", str(galat))
            return

        try:
            panjang = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            self._kirim_galat(400, "header_tidak_valid", "Content-Length harus angka.")
            return

        if panjang <= 0:
            self._kirim_galat(400, "body_kosong", "Body file tidak boleh kosong.")
            return
        if panjang > BATAS_UKURAN:
            self._kirim_galat(413, "terlalu_besar", f"Maksimal {BATAS_UKURAN} byte.")
            return

        data = self.rfile.read(panjang)
        if len(data) != panjang:
            self._kirim_galat(400, "body_terpotong", "Body tidak terbaca penuh.")
            return

        path = self.folder / nama
        path.write_bytes(data)
        self._kirim_json(
            201,
            {
                "data": {
                    "nama": nama,
                    "ukuran": len(data),
                    "sha256": sidik_jari(data),
                    "lokasi": str(path),
                }
            },
        )


# =============================================================================
# BAGIAN 2: Klien untuk demo
# =============================================================================


def upload_ke(base_url, nama, data, timeout=5):
    url = f"{base_url}/upload?nama={urllib.parse.quote(nama)}"
    permintaan = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/octet-stream",
            "Content-Length": str(len(data)),
            "User-Agent": "KlienUpload/1.0",
        },
    )
    try:
        with urllib.request.urlopen(permintaan, timeout=timeout) as respons:
            return respons.status, json.loads(respons.read().decode("utf-8"))
    except urllib.error.HTTPError as galat:
        teks = galat.read().decode("utf-8", "replace")
        return galat.code, json.loads(teks) if teks else None


def ambil_json(base_url, jalur, timeout=5):
    with urllib.request.urlopen(f"{base_url}{jalur}", timeout=timeout) as respons:
        return respons.status, json.loads(respons.read().decode("utf-8"))


def unduh(base_url, nama, timeout=5):
    with urllib.request.urlopen(
        f"{base_url}/files/{urllib.parse.quote(nama)}", timeout=timeout
    ) as respons:
        return respons.status, dict(respons.headers), respons.read()


# =============================================================================
# BAGIAN 3: Demo otomatis
# =============================================================================


def jalankan_demo():
    print("=== DEMO UPLOAD & DOWNLOAD FILE (stdlib) ===")

    if FOLDER_UPLOAD.exists():
        shutil.rmtree(FOLDER_UPLOAD)
    FOLDER_UPLOAD.mkdir(parents=True, exist_ok=True)

    server = ThreadingHTTPServer(("127.0.0.1", 0), HandlerUpload)
    server.daemon_threads = True
    server.folder_upload = FOLDER_UPLOAD
    server.ramai = False

    benang = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
    )
    benang.start()
    basis = f"http://127.0.0.1:{server.server_address[1]}"
    print("Server uji berjalan di:", basis)
    print("Folder upload        :", FOLDER_UPLOAD)

    try:
        isi_asli = (
            "Catatan belajar backend.\n"
            "Baris kedua berisi teks Indonesia.\n"
            "Baris ketiga: upload file biner lewat http.server.\n"
        ).encode("utf-8")

        # 1. Upload
        print("\n--- 1. Upload catatan.txt ---")
        status, hasil = upload_ke(basis, "catatan.txt", isi_asli)
        print("status :", status)
        print("data   :", json.dumps(hasil, ensure_ascii=False, indent=2))

        # 2. Daftar file
        print("\n--- 2. Daftar file di server ---")
        status, hasil = ambil_json(basis, "/files")
        print("status :", status)
        print("total  :", hasil["total"])
        for item in hasil["data"]:
            print(f"  - {item['nama']} ({item['ukuran']} byte) sha256={item['sha256'][:16]}...")

        # 3. Download dan bandingkan isi
        print("\n--- 3. Download dan bandingkan isi ---")
        status, header, isi_unduhan = unduh(basis, "catatan.txt")
        print("status          :", status)
        print("content-type    :", header.get("Content-Type"))
        print("content-length  :", header.get("Content-Length"))
        print("header sha256   :", (header.get("X-Checksum-Sha256") or "")[:16], "...")
        print("isi sama?       :", isi_unduhan == isi_asli)
        print("sha256 sama?    :", sidik_jari(isi_unduhan) == sidik_jari(isi_asli))
        print("isi file di disk:", (FOLDER_UPLOAD / "catatan.txt").read_bytes() == isi_asli)

        # 4. Upload file kedua agar daftar lebih dari satu
        print("\n--- 4. Upload file kedua ---")
        status, hasil = upload_ke(basis, "data.bin", bytes(range(256)))
        print("status :", status, "| nama:", hasil["data"]["nama"], "| ukuran:", hasil["data"]["ukuran"])

        # 5. Validasi nama file
        print("\n--- 5. Nama file tidak valid ditolak ---")
        for nama in ("../evil.txt", "folder/file.txt", ""):
            status, hasil = upload_ke(basis, nama, b"x")
            print(f"  nama={nama!r:<20} -> status {status}, {hasil['error']['kode']}")

        # 6. File tidak ada
        print("\n--- 6. Download file yang tidak ada ---")
        try:
            unduh(basis, "hilang.txt")
            print("berhasil (tidak diharapkan)")
        except urllib.error.HTTPError as galat:
            print("status :", galat.code, "| pesan:", galat.read().decode("utf-8"))

        print("\n=== RINGKASAN ===")
        print("Upload biner   : body mentah + Content-Length, disimpan ke disk")
        print("Download       : file dikirim utuh dengan header panjang dan checksum")
        print("Keamanan nama  : path traversal dan pemisah folder ditolak")
    finally:
        server.shutdown()
        server.server_close()
        benang.join(timeout=5)
        print("\nServer uji dimatikan. Thread masih hidup?", benang.is_alive())
        if BASE.exists():
            shutil.rmtree(BASE)
        print("Folder _output dibersihkan.")
        print("Demo selesai.")


# =============================================================================
# BAGIAN 4: Mode server manual
# =============================================================================


def jalankan_server(host, port):
    FOLDER_UPLOAD.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((host, port), HandlerUpload)
    server.daemon_threads = True
    server.folder_upload = FOLDER_UPLOAD
    server.ramai = False

    print(f"Server upload berjalan di http://{host}:{port}")
    print("Folder file :", FOLDER_UPLOAD)
    print("Contoh upload (PowerShell):")
    print(
        f'  Invoke-WebRequest -Method POST -InFile "berkas.txt" '
        f'-Uri "http://{host}:{port}/upload?nama=berkas.txt" '
        f'-ContentType "application/octet-stream"'
    )
    print("Tekan Ctrl+C untuk berhenti.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDihentikan oleh pengguna.")
    finally:
        server.server_close()
        print("Server ditutup. File tetap tersimpan di:", FOLDER_UPLOAD)


def main():
    parser = argparse.ArgumentParser(description="Demo upload/download file stdlib")
    grup = parser.add_mutually_exclusive_group()
    grup.add_argument("--demo", action="store_true", help="demo otomatis (default)")
    grup.add_argument("--serve", action="store_true", help="jalankan server manual")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8020)
    args = parser.parse_args()

    if args.serve:
        jalankan_server(args.host, args.port)
    else:
        jalankan_demo()


if __name__ == "__main__":
    main()
