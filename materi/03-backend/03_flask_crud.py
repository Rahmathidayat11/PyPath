"""
MODUL 03 - BACKEND PYTHON
File 03: CRUD dengan Flask

Tujuan:
1. Membuat aplikasi Flask dengan endpoint CRUD /buku.
2. Mengembalikan JSON dan status code yang benar (200, 201, 400, 404, 405, 500).
3. Menangani error lewat error handler agar format respons konsisten.
4. Menjaga file tetap bisa dijalankan walau Flask belum terpasang.

Cara menjalankan:
    python 03_flask_crud.py            # demo otomatis (test client, tanpa server menggantung)
    python 03_flask_crud.py --serve    # server nyata di http://127.0.0.1:5000
    pip install flask                  # jika ingin mencoba jalur Flask

Tanpa Flask, file ini tetap exit 0 dengan demo logika CRUD.
"""

import argparse
import json

try:
    from flask import Flask, jsonify, request
    from werkzeug.exceptions import HTTPException

    FLASK_TERSEDIA = True
except ImportError:
    FLASK_TERSEDIA = False


# ============================================================
# Lapisan data (tidak bergantung pada Flask)
# ============================================================
class GudangBuku:
    """Penyimpanan in-memory sederhana."""

    def __init__(self):
        self._data = {}
        self._urutan = 0
        self.tambah({"judul": "Belajar Python dari Nol", "penulis": "Budi Santoso", "tahun": 2023})
        self.tambah({"judul": "Arsitektur API Modern", "penulis": "Sari Dewi", "tahun": 2024})

    def semua(self):
        return [dict(item) for item in self._data.values()]

    def ambil(self, buku_id):
        item = self._data.get(buku_id)
        return dict(item) if item is not None else None

    def tambah(self, data):
        self._urutan += 1
        item = {"id": self._urutan, **data}
        self._data[self._urutan] = item
        return dict(item)

    def ubah(self, buku_id, data):
        item = self._data.get(buku_id)
        if item is None:
            return None
        item.update(data)
        return dict(item)

    def hapus(self, buku_id):
        return self._data.pop(buku_id, None) is not None


class DataTidakValid(ValueError):
    def __init__(self, masalah):
        self.masalah = list(masalah)
        super().__init__("; ".join(self.masalah))


def validasi_buku(payload, sebagian=False):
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


class KesalahanAPI(Exception):
    """Kesalahan yang sudah dipetakan ke status HTTP."""

    status = 400
    kode = "kesalahan"

    def __init__(self, pesan, detail=None):
        self.pesan = pesan
        self.detail = detail or []
        super().__init__(pesan)

    def ke_dict(self):
        return {"kode": self.kode, "pesan": self.pesan, "detail": self.detail}


class KesalahanValidasi(KesalahanAPI):
    status = 400
    kode = "validasi"


class KesalahanTidakDitemukan(KesalahanAPI):
    status = 404
    kode = "tidak_ditemukan"


def validasi_atau_gagal(payload, sebagian=False):
    try:
        return validasi_buku(payload, sebagian=sebagian)
    except DataTidakValid as e:
        raise KesalahanValidasi("Data yang dikirim tidak valid", e.masalah)


# ============================================================
# Aplikasi Flask (hanya didefinisikan bila Flask tersedia)
# ============================================================
if FLASK_TERSEDIA:

    def buat_app(gudang=None):
        gudang = gudang if gudang is not None else GudangBuku()
        app = Flask(__name__)

        @app.get("/health")
        def health():
            return jsonify(status="ok", jumlah_buku=len(gudang.semua()))

        @app.get("/buku")
        def daftar_buku():
            data = gudang.semua()
            return jsonify(data=data, total=len(data))

        @app.get("/buku/<int:buku_id>")
        def detail_buku(buku_id):
            item = gudang.ambil(buku_id)
            if item is None:
                raise KesalahanTidakDitemukan(f"Buku id {buku_id} tidak ditemukan")
            return jsonify(data=item)

        @app.post("/buku")
        def buat_buku():
            payload = request.get_json(silent=True)
            if payload is None:
                raise KesalahanValidasi("Body harus JSON dengan Content-Type application/json")
            bersih = validasi_atau_gagal(payload)
            return jsonify(data=gudang.tambah(bersih)), 201

        @app.put("/buku/<int:buku_id>")
        def ubah_buku(buku_id):
            payload = request.get_json(silent=True)
            if payload is None:
                raise KesalahanValidasi("Body harus JSON dengan Content-Type application/json")
            bersih = validasi_atau_gagal(payload, sebagian=True)
            item = gudang.ubah(buku_id, bersih)
            if item is None:
                raise KesalahanTidakDitemukan(f"Buku id {buku_id} tidak ditemukan")
            return jsonify(data=item)

        @app.delete("/buku/<int:buku_id>")
        def hapus_buku(buku_id):
            if not gudang.hapus(buku_id):
                raise KesalahanTidakDitemukan(f"Buku id {buku_id} tidak ditemukan")
            return jsonify(data={"id": buku_id, "terhapus": True})

        @app.get("/debug/error")
        def debug_error():
            # Sengaja error untuk mendemokan error handler 500
            raise RuntimeError("contoh kesalahan yang tidak terduga")

        @app.errorhandler(KesalahanAPI)
        def tangani_kesalahan_api(e):
            return jsonify(error=e.ke_dict()), e.status

        @app.errorhandler(HTTPException)
        def tangani_http(e):
            return (
                jsonify(
                    error={
                        "kode": e.name.lower().replace(" ", "_"),
                        "pesan": e.description,
                        "detail": [],
                    }
                ),
                e.code,
            )

        @app.errorhandler(Exception)
        def tangani_lain(e):
            return (
                jsonify(
                    error={
                        "kode": "internal",
                        "pesan": f"Kesalahan server: {e}",
                        "detail": [],
                    }
                ),
                500,
            )

        return app

    def jalankan_demo_flask():
        print("=== Demo Flask memakai test client (tanpa server) ===")
        app = buat_app()
        klien = app.test_client()

        def tampil(metode, path, respons):
            isi = respons.get_json(silent=True)
            ringkas = json.dumps(isi, ensure_ascii=False) if isi is not None else respons.get_data(as_text=True)[:80]
            if len(ringkas) > 110:
                ringkas = ringkas[:107] + "..."
            print(f"  {metode:<6} {path:<14} -> {respons.status_code}  {ringkas}")

        tampil("GET", "/health", klien.get("/health"))
        tampil("GET", "/buku", klien.get("/buku"))

        respons = klien.post(
            "/buku",
            json={"judul": "Refactoring", "penulis": "Martin Fowler", "tahun": 1999},
        )
        tampil("POST", "/buku", respons)
        buku_id = respons.get_json()["data"]["id"]

        tampil("GET", f"/buku/{buku_id}", klien.get(f"/buku/{buku_id}"))
        tampil("PUT", f"/buku/{buku_id}", klien.put(f"/buku/{buku_id}", json={"tahun": 2018}))
        tampil("DELETE", f"/buku/{buku_id}", klien.delete(f"/buku/{buku_id}"))
        tampil("GET", f"/buku/{buku_id}", klien.get(f"/buku/{buku_id}"))
        tampil("POST", "/buku", klien.post("/buku", json={"judul": "", "tahun": "dua ribu"}))
        tampil("POST", "/buku", klien.post("/buku", data="bukan json", content_type="text/plain"))
        tampil("GET", "/tidak-ada", klien.get("/tidak-ada"))
        tampil("GET", "/debug/error", klien.get("/debug/error"))


def jalankan_demo_logika():
    """Fallback tanpa Flask: jalankan logika CRUD yang sama, tanpa HTTP server."""
    print("  (mode fallback: logika CRUD saja, tanpa server HTTP)")
    gudang = GudangBuku()

    print(f"  1. GET    /buku          -> 200, jumlah: {len(gudang.semua())}")
    baru = gudang.tambah({"judul": "Refactoring", "penulis": "Martin Fowler", "tahun": 1999})
    print(f"  2. POST   /buku          -> 201, data: {baru}")
    print(f"  3. GET    /buku/{baru['id']}      -> 200, data: {gudang.ambil(baru['id'])}")
    diubah = gudang.ubah(baru["id"], {"tahun": 2018})
    print(f"  4. PUT    /buku/{baru['id']}      -> 200, data: {diubah}")
    terhapus = gudang.hapus(baru["id"])
    print(f"  5. DELETE /buku/{baru['id']}      -> 200, terhapus: {terhapus}")
    print(f"  6. GET    /buku/{baru['id']}      -> 404, data: {gudang.ambil(baru['id'])}")

    try:
        validasi_buku({"judul": "", "tahun": "dua ribu"})
    except DataTidakValid as e:
        print(f"  7. POST   /buku (invalid) -> 400, detail: {e.masalah}")

    print("  Hasil akhir jumlah buku:", len(gudang.semua()))


def main():
    parser = argparse.ArgumentParser(description="Contoh CRUD Flask")
    parser.add_argument("--serve", action="store_true", help="jalankan server Flask sungguhan")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()

    if not FLASK_TERSEDIA:
        print("Flask belum terpasang, jadi jalur Flask dilewati.")
        print("Install dengan:")
        print("    pip install flask")
        print("    atau: pip install -r requirements.txt")
        print("Setelah terpasang, jalankan ulang file ini.")
        print()
        print("=== Demo logika CRUD (tanpa server) ===")
        jalankan_demo_logika()
        return

    if args.serve:
        aplikasi = buat_app()
        print(f"Server Flask berjalan di http://127.0.0.1:{args.port} (Ctrl+C untuk berhenti)")
        aplikasi.run(host="127.0.0.1", port=args.port, debug=False, use_reloader=False)
        return

    jalankan_demo_flask()


if __name__ == "__main__":
    main()
