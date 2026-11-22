"""
MODUL 03 - BACKEND PYTHON
File 10: Arsitektur Berlapis (Router -> Controller -> Service -> Repository -> Model)

Tujuan:
  1. Memisahkan tanggung jawab tiap lapisan agar kode mudah diuji dan dirawat.
  2. Memakai dependency injection sederhana lewat parameter konstruktor.
  3. Menempatkan aturan bisnis di Service, bukan di Controller atau Repository.
  4. Menjalankan unit test ringan memakai `assert` di dalam file ini.

Cara menjalankan:
  python 10_arsitektur_berlapis.py

Alur satu permintaan:
  Router (cocokkan metode + jalur)
    -> Controller (terjemahkan HTTP <-> objek)
      -> Service (validasi + aturan bisnis)
        -> Repository (simpan/ambil data)
          -> Model (bentuk data)
"""

import re
from abc import ABC, abstractmethod
from dataclasses import dataclass, replace


# =============================================================================
# LAPISAN 1: MODEL
# =============================================================================


@dataclass(frozen=True)
class Buku:
    id: int
    judul: str
    penulis: str
    tahun: int
    stok: int = 0

    def ke_dict(self):
        return {
            "id": self.id,
            "judul": self.judul,
            "penulis": self.penulis,
            "tahun": self.tahun,
            "stok": self.stok,
        }


# =============================================================================
# LAPISAN 2: REPOSITORY
# =============================================================================


class RepositoryBuku(ABC):
    """Kontrak penyimpanan. Implementasi bisa memori, SQL, atau API lain."""

    @abstractmethod
    def semua(self):
        ...

    @abstractmethod
    def cari(self, buku_id: int):
        ...

    @abstractmethod
    def cari_judul(self, judul: str):
        ...

    @abstractmethod
    def tambah(self, buku: Buku) -> Buku:
        ...

    @abstractmethod
    def perbarui(self, buku: Buku) -> Buku:
        ...

    @abstractmethod
    def hapus(self, buku_id: int) -> None:
        ...


class RepositoryMemori(RepositoryBuku):
    """Penyimpanan sementara di dictionary; data hilang saat program berhenti."""

    def __init__(self):
        self._data = {}
        self._urutan = 0

    def semua(self):
        return [self._data[kunci] for kunci in sorted(self._data)]

    def cari(self, buku_id):
        return self._data.get(buku_id)

    def cari_judul(self, judul):
        target = judul.strip().lower()
        for buku in self._data.values():
            if buku.judul.lower() == target:
                return buku
        return None

    def tambah(self, buku):
        self._urutan += 1
        tersimpan = replace(buku, id=self._urutan)
        self._data[tersimpan.id] = tersimpan
        return tersimpan

    def perbarui(self, buku):
        if buku.id not in self._data:
            raise KeyError(buku.id)
        self._data[buku.id] = buku
        return buku

    def hapus(self, buku_id):
        if buku_id not in self._data:
            raise KeyError(buku_id)
        del self._data[buku_id]


# =============================================================================
# LAPISAN 3: SERVICE (aturan bisnis)
# =============================================================================


class KesalahanLayanan(Exception):
    status = 400
    kode = "kesalahan_layanan"

    def __init__(self, pesan, detail=None):
        self.pesan = pesan
        self.detail = detail or []
        super().__init__(pesan)

    def ke_dict(self):
        isi = {"kode": self.kode, "pesan": self.pesan}
        if self.detail:
            isi["detail"] = self.detail
        return {"error": isi}


class DataTidakValid(KesalahanLayanan):
    status = 400
    kode = "data_tidak_valid"


class TidakDitemukan(KesalahanLayanan):
    status = 404
    kode = "tidak_ditemukan"


class Konflik(KesalahanLayanan):
    status = 409
    kode = "konflik"


class LayananBuku:
    """Aturan bisnis: validasi, keunikan judul, dan stok tidak boleh negatif."""

    def __init__(self, repository: RepositoryBuku):
        self.repository = repository

    # ---------------------------------------------------------------- validasi

    @staticmethod
    def validasi(payload, sebagian=False):
        masalah = []
        if not isinstance(payload, dict):
            raise DataTidakValid("Body harus berupa objek JSON.", ["body bukan objek"])

        if not sebagian or "judul" in payload:
            judul = payload.get("judul")
            if not isinstance(judul, str) or not judul.strip():
                masalah.append("judul wajib berupa teks yang tidak kosong.")
            elif len(judul.strip()) > 200:
                masalah.append("judul maksimal 200 karakter.")

        if not sebagian or "penulis" in payload:
            penulis = payload.get("penulis")
            if not isinstance(penulis, str) or not penulis.strip():
                masalah.append("penulis wajib berupa teks yang tidak kosong.")

        if not sebagian or "tahun" in payload:
            tahun = payload.get("tahun")
            if isinstance(tahun, bool) or not isinstance(tahun, int):
                masalah.append("tahun wajib berupa angka bulat.")
            elif not 1000 <= tahun <= 2100:
                masalah.append("tahun harus di antara 1000 dan 2100.")

        if "stok" in payload:
            stok = payload["stok"]
            if isinstance(stok, bool) or not isinstance(stok, int):
                masalah.append("stok wajib berupa angka bulat.")
            elif stok < 0:
                masalah.append("stok tidak boleh negatif.")

        if masalah:
            raise DataTidakValid("Data buku tidak valid.", masalah)

    # ------------------------------------------------------------------ operasi

    def daftar(self):
        return [buku.ke_dict() for buku in self.repository.semua()]

    def detail(self, buku_id):
        buku = self.repository.cari(buku_id)
        if buku is None:
            raise TidakDitemukan(f"Buku dengan id {buku_id} tidak ditemukan.")
        return buku.ke_dict()

    def buat(self, payload):
        self.validasi(payload)
        judul = payload["judul"].strip()
        if self.repository.cari_judul(judul) is not None:
            raise Konflik(f"Judul {judul!r} sudah dipakai.")

        baru = Buku(
            id=0,
            judul=judul,
            penulis=payload["penulis"].strip(),
            tahun=payload["tahun"],
            stok=payload.get("stok", 0),
        )
        return self.repository.tambah(baru).ke_dict()

    def ubah(self, buku_id, payload):
        lama = self.repository.cari(buku_id)
        if lama is None:
            raise TidakDitemukan(f"Buku dengan id {buku_id} tidak ditemukan.")

        self.validasi(payload, sebagian=True)
        data = lama.ke_dict()
        data.update(payload)

        judul_baru = str(data["judul"]).strip()
        pemilik = self.repository.cari_judul(judul_baru)
        if pemilik is not None and pemilik.id != buku_id:
            raise Konflik(f"Judul {judul_baru!r} sudah dipakai buku lain.")

        diperbarui = Buku(
            id=buku_id,
            judul=judul_baru,
            penulis=str(data["penulis"]).strip(),
            tahun=data["tahun"],
            stok=data["stok"],
        )
        return self.repository.perbarui(diperbarui).ke_dict()

    def hapus(self, buku_id):
        if self.repository.cari(buku_id) is None:
            raise TidakDitemukan(f"Buku dengan id {buku_id} tidak ditemukan.")
        self.repository.hapus(buku_id)


# =============================================================================
# LAPISAN 4: CONTROLLER
# =============================================================================


class KontrolerBuku:
    """Menerjemahkan permintaan menjadi pemanggilan service dan respons HTTP."""

    def __init__(self, layanan: LayananBuku):
        self.layanan = layanan

    def daftar(self):
        return 200, {"data": self.layanan.daftar()}

    def detail(self, buku_id):
        return 200, {"data": self.layanan.detail(buku_id)}

    def buat(self, payload):
        return 201, {"data": self.layanan.buat(payload)}

    def ubah(self, buku_id, payload):
        return 200, {"data": self.layanan.ubah(buku_id, payload)}

    def hapus(self, buku_id):
        self.layanan.hapus(buku_id)
        return 204, None


# =============================================================================
# LAPISAN 5: ROUTER
# =============================================================================


class Router:
    """Routing sederhana berbasis regex, lalu meneruskan ke controller."""

    def __init__(self, kontroler: KontrolerBuku):
        self.kontroler = kontroler
        self.rute = [
            ("GET", re.compile(r"/buku"), "daftar"),
            ("GET", re.compile(r"/buku/(\d+)"), "detail"),
            ("POST", re.compile(r"/buku"), "buat"),
            ("PUT", re.compile(r"/buku/(\d+)"), "ubah"),
            ("DELETE", re.compile(r"/buku/(\d+)"), "hapus"),
        ]

    def tangani(self, metode, jalur, payload=None):
        jalur = jalur.rstrip("/") or "/"
        metode = metode.upper()
        jalur_dikenal = False

        for metode_rute, pola, aksi in self.rute:
            cocok = pola.fullmatch(jalur)
            if not cocok:
                continue
            jalur_dikenal = True
            if metode_rute != metode:
                continue
            try:
                if aksi == "daftar":
                    return self.kontroler.daftar()
                if aksi == "detail":
                    return self.kontroler.detail(int(cocok.group(1)))
                if aksi == "buat":
                    return self.kontroler.buat(payload)
                if aksi == "ubah":
                    return self.kontroler.ubah(int(cocok.group(1)), payload)
                if aksi == "hapus":
                    return self.kontroler.hapus(int(cocok.group(1)))
            except KesalahanLayanan as galat:
                return galat.status, galat.ke_dict()

        if jalur_dikenal:
            return 405, {
                "error": {"kode": "metode_tidak_diizinkan", "pesan": f"{metode} tidak didukung di {jalur}."}
            }
        return 404, {"error": {"kode": "tidak_ditemukan", "pesan": f"Jalur {jalur} tidak dikenal."}}


def rangkai_aplikasi():
    """Composition root: satu-satunya tempat objek dibuat dan disuntikkan."""
    repository = RepositoryMemori()
    layanan = LayananBuku(repository)
    kontroler = KontrolerBuku(layanan)
    return Router(kontroler)


# =============================================================================
# BAGIAN 6: Unit test di dalam file (assert)
# =============================================================================

jumlah_cek = 0


def cek(kondisi, pesan):
    global jumlah_cek
    assert kondisi, pesan
    jumlah_cek += 1


def jalankan_pengujian():
    router = rangkai_aplikasi()

    status, body = router.tangani("GET", "/buku")
    cek(status == 200, "GET /buku harus 200")
    cek(body["data"] == [], "Daftar awal harus kosong")

    status, body = router.tangani(
        "POST", "/buku", {"judul": "Backend Berlapis", "penulis": "Rani", "tahun": 2024}
    )
    cek(status == 201, "POST valid harus 201")
    cek(body["data"]["id"] == 1, "id pertama harus 1")
    cek(body["data"]["stok"] == 0, "stok default harus 0")

    status, body = router.tangani("GET", "/buku/1")
    cek(status == 200 and body["data"]["judul"] == "Backend Berlapis", "detail harus cocok")

    status, body = router.tangani("POST", "/buku", {"judul": "  ", "penulis": "X", "tahun": 2024})
    cek(status == 400, "judul kosong harus 400")
    cek(body["error"]["kode"] == "data_tidak_valid", "kode error harus data_tidak_valid")

    status, body = router.tangani(
        "POST", "/buku", {"judul": "Tahun Aneh", "penulis": "X", "tahun": True}
    )
    cek(status == 400, "tahun boolean harus ditolak")
    cek(any("tahun" in d for d in body["error"]["detail"]), "detail tahun harus muncul")

    status, body = router.tangani(
        "POST", "/buku", {"judul": "backend berlapis", "penulis": "Y", "tahun": 2020}
    )
    cek(status == 409, "judul duplikat (beda kapital) harus 409")

    status, body = router.tangani("PUT", "/buku/1", {"stok": 7})
    cek(status == 200 and body["data"]["stok"] == 7, "PUT sebagian harus jalan")
    cek(body["data"]["penulis"] == "Rani", "field lain harus tetap")

    status, body = router.tangani("PUT", "/buku/1", {"stok": -1})
    cek(status == 400, "stok negatif harus 400")

    status, body = router.tangani("GET", "/buku/999")
    cek(status == 404 and body["error"]["kode"] == "tidak_ditemukan", "id hilang harus 404")

    status, body = router.tangani("PATCH", "/buku/1")
    cek(status == 405, "metode tak didukung harus 405")

    status, body = router.tangani("GET", "/penulis")
    cek(status == 404, "jalur tak dikenal harus 404")

    status, body = router.tangani("DELETE", "/buku/1")
    cek(status == 204 and body is None, "DELETE harus 204 tanpa body")

    status, body = router.tangani("GET", "/buku")
    cek(status == 200 and body["data"] == [], "daftar kembali kosong")

    print(f"\nSemua {jumlah_cek} pengujian lulus.")


# =============================================================================
# BAGIAN 7: Demo tampilan lapisan
# =============================================================================


def jalankan_demo():
    print("=== DEMO ARSITEKTUR BERLAPIS ===")
    print(
        """
  Router        : mencocokkan metode + jalur, menangkap error layanan
    Controller  : mengubah request menjadi panggilan service
      Service   : validasi input + aturan bisnis (judul unik, stok >= 0)
        Repository : menyimpan dan mencari data
          Model    : bentuk data Buku
        """
    )

    router = rangkai_aplikasi()

    def tampilkan(metode, jalur, payload=None):
        status, body = router.tangani(metode, jalur, payload)
        print(f"\n{metode:<6} {jalur:<12} -> {status}")
        if body is not None:
            print("  ", body)
        return status

    tampilkan("POST", "/buku", {"judul": "Belajar Backend", "penulis": "Rani", "tahun": 2024})
    tampilkan("POST", "/buku", {"judul": "SQL Praktis", "penulis": "Dimas", "tahun": 2022, "stok": 4})
    tampilkan("GET", "/buku")
    tampilkan("GET", "/buku/2")
    tampilkan("PUT", "/buku/2", {"stok": 10})
    tampilkan("POST", "/buku", {"judul": "", "penulis": "", "tahun": 1800})
    tampilkan("POST", "/buku", {"judul": "Belajar Backend", "penulis": "Lain", "tahun": 2020})
    tampilkan("GET", "/buku/99")
    tampilkan("PATCH", "/buku/1")
    tampilkan("DELETE", "/buku/1")
    tampilkan("GET", "/buku")

    jalankan_pengujian()


if __name__ == "__main__":
    jalankan_demo()
