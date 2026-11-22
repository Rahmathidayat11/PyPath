"""
MODUL 03 - BACKEND PYTHON
File 04: CRUD dengan FastAPI + Pydantic

Tujuan:
1. Membuat API CRUD memakai FastAPI dan model validasi Pydantic.
2. Menguji API lewat fastapi.testclient.TestClient (tanpa uvicorn yang memblokir).
3. Mengetahui dokumentasi otomatis di /docs dan skema di /openapi.json.
4. Menjaga file tetap berjalan walau FastAPI belum terpasang.

Cara menjalankan:
    python 04_fastapi_crud.py           # demo otomatis memakai TestClient
    python 04_fastapi_crud.py --serve   # server nyata (uvicorn) di http://127.0.0.1:8001
    pip install fastapi uvicorn httpx   # jika belum terpasang (httpx dibutuhkan TestClient)
"""

import argparse
import json

try:
    from fastapi import FastAPI, HTTPException
    from fastapi.testclient import TestClient
    from pydantic import BaseModel, Field

    FASTAPI_TERSEDIA = True
except ImportError:
    FASTAPI_TERSEDIA = False


# ============================================================
# Lapisan data (tidak bergantung pada FastAPI)
# ============================================================
class GudangBuku:
    """Penyimpanan in-memory sederhana untuk demo."""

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


# ============================================================
# Aplikasi FastAPI (hanya didefinisikan bila library tersedia)
# ============================================================
if FASTAPI_TERSEDIA:

    class BukuMasuk(BaseModel):
        """Skema input; Pydantic memvalidasi tipe dan batas nilai otomatis."""

        judul: str = Field(..., min_length=1, max_length=200, description="Judul buku")
        penulis: str = Field(..., min_length=1, max_length=100, description="Nama penulis")
        tahun: int = Field(..., ge=1000, le=2100, description="Tahun terbit")

    class BukuKeluar(BukuMasuk):
        id: int = Field(..., description="ID unik buku")

    def buat_app():
        app = FastAPI(
            title="API Buku (Latihan Backend)",
            description="Contoh CRUD memakai FastAPI + Pydantic. Dokumentasi interaktif ada di /docs.",
            version="1.0.0",
        )
        gudang = GudangBuku()

        def galat_404(buku_id):
            return HTTPException(
                status_code=404,
                detail={"kode": "tidak_ditemukan", "pesan": f"Buku id {buku_id} tidak ditemukan"},
            )

        @app.get("/health", tags=["sistem"], summary="Cek server hidup")
        def health():
            return {"status": "ok", "jumlah_buku": len(gudang.semua())}

        @app.get("/buku", tags=["buku"], summary="Daftar semua buku")
        def daftar_buku():
            data = gudang.semua()
            return {"data": data, "total": len(data)}

        @app.get("/buku/{buku_id}", tags=["buku"], response_model=BukuKeluar, summary="Detail satu buku")
        def detail_buku(buku_id: int):
            item = gudang.ambil(buku_id)
            if item is None:
                raise galat_404(buku_id)
            return item

        @app.post("/buku", status_code=201, tags=["buku"], response_model=BukuKeluar, summary="Tambah buku")
        def buat_buku(payload: BukuMasuk):
            return gudang.tambah(
                {"judul": payload.judul, "penulis": payload.penulis, "tahun": payload.tahun}
            )

        @app.put("/buku/{buku_id}", tags=["buku"], response_model=BukuKeluar, summary="Ubah buku")
        def ubah_buku(buku_id: int, payload: BukuMasuk):
            item = gudang.ubah(
                buku_id,
                {"judul": payload.judul, "penulis": payload.penulis, "tahun": payload.tahun},
            )
            if item is None:
                raise galat_404(buku_id)
            return item

        @app.delete("/buku/{buku_id}", tags=["buku"], summary="Hapus buku")
        def hapus_buku(buku_id: int):
            if not gudang.hapus(buku_id):
                raise galat_404(buku_id)
            return {"data": {"id": buku_id, "terhapus": True}}

        return app

    def jalankan_demo():
        print("=== Demo FastAPI memakai TestClient (tanpa uvicorn) ===")
        app = buat_app()

        # Context manager TestClient menjalankan startup/shutdown lifespan dengan rapi.
        with TestClient(app) as klien:

            def tampil(metode, path, respons):
                isi = respons.json()
                ringkas = json.dumps(isi, ensure_ascii=False)
                if len(ringkas) > 110:
                    ringkas = ringkas[:107] + "..."
                print(f"  {metode:<6} {path:<16} -> {respons.status_code}  {ringkas}")

            tampil("GET", "/health", klien.get("/health"))
            tampil("GET", "/buku", klien.get("/buku"))

            respons = klien.post(
                "/buku",
                json={"judul": "Refactoring", "penulis": "Martin Fowler", "tahun": 1999},
            )
            tampil("POST", "/buku", respons)
            buku_id = respons.json()["id"]

            tampil("GET", f"/buku/{buku_id}", klien.get(f"/buku/{buku_id}"))
            tampil(
                "PUT",
                f"/buku/{buku_id}",
                klien.put(
                    f"/buku/{buku_id}",
                    json={"judul": "Refactoring (edisi 2)", "penulis": "Martin Fowler", "tahun": 2018},
                ),
            )
            tampil("DELETE", f"/buku/{buku_id}", klien.delete(f"/buku/{buku_id}"))
            tampil("GET", f"/buku/{buku_id}", klien.get(f"/buku/{buku_id}"))

            # Validasi otomatis Pydantic -> 422 Unprocessable Entity
            tampil("POST", "/buku", klien.post("/buku", json={"judul": "", "penulis": "X", "tahun": 999}))
            # Metode yang salah pada path yang ada -> 405
            tampil("POST", "/health", klien.post("/health"))

            skema = klien.get("/openapi.json")
            print(f"  GET    /openapi.json     -> {skema.status_code}  "
                  f"title={skema.json()['info']['title']!r} jumlah_path={len(skema.json()['paths'])}")
            dokumentasi = klien.get("/docs")
            print(f"  GET    /docs             -> {dokumentasi.status_code}  "
                  f"content-type={dokumentasi.headers.get('content-type')}")
            print("  Dokumentasi /docs hanya bisa dibuka saat server benar-benar berjalan (--serve).")


def jalankan_demo_logika():
    """Fallback tanpa FastAPI: logika CRUD dan validasi manual."""
    print("  (mode fallback: logika CRUD saja, tanpa server HTTP)")
    gudang = GudangBuku()

    print(f"  1. GET    /buku          -> 200, jumlah: {len(gudang.semua())}")
    baru = gudang.tambah({"judul": "Refactoring", "penulis": "Martin Fowler", "tahun": 1999})
    print(f"  2. POST   /buku          -> 201, data: {baru}")
    print(f"  3. GET    /buku/{baru['id']}      -> 200, data: {gudang.ambil(baru['id'])}")
    diubah = gudang.ubah(baru["id"], {"judul": "Refactoring (edisi 2)", "tahun": 2018})
    print(f"  4. PUT    /buku/{baru['id']}      -> 200, data: {diubah}")
    terhapus = gudang.hapus(baru["id"])
    print(f"  5. DELETE /buku/{baru['id']}      -> 200, terhapus: {terhapus}")
    print(f"  6. GET    /buku/{baru['id']}      -> 404, data: {gudang.ambil(baru['id'])}")

    contoh_salah = {"judul": "", "penulis": "X", "tahun": 999}
    masalah = []
    if not isinstance(contoh_salah.get("judul"), str) or not contoh_salah["judul"].strip():
        masalah.append({"field": "judul", "pesan": "minimal 1 karakter"})
    if not 1000 <= contoh_salah.get("tahun", 0) <= 2100:
        masalah.append({"field": "tahun", "pesan": "harus di antara 1000 dan 2100"})
    print(f"  7. POST   /buku (invalid) -> 422, detail: {masalah}")

    print("  Hasil akhir jumlah buku:", len(gudang.semua()))


def main():
    parser = argparse.ArgumentParser(description="Contoh CRUD FastAPI")
    parser.add_argument("--serve", action="store_true", help="jalankan server uvicorn (memblokir)")
    parser.add_argument("--port", type=int, default=8001)
    args = parser.parse_args()

    if not FASTAPI_TERSEDIA:
        print("FastAPI (atau httpx untuk TestClient) belum terpasang.")
        print("Install dengan:")
        print("    pip install fastapi uvicorn httpx")
        print("    atau: pip install -r requirements.txt")
        print()
        print("=== Demo logika CRUD (tanpa server) ===")
        jalankan_demo_logika()
        return

    if args.serve:
        import uvicorn

        print(f"Server berjalan di http://127.0.0.1:{args.port} (dokumentasi: /docs)")
        uvicorn.run(buat_app(), host="127.0.0.1", port=args.port, log_level="info")
        return

    jalankan_demo()


if __name__ == "__main__":
    main()
