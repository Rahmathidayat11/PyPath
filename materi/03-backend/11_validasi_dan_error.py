"""
MODUL 03 - BACKEND PYTHON
File 11: Validasi Request, Skema Error Konsisten, dan Rate Limiting

Tujuan:
  1. Memvalidasi body request secara manual dan mengumpulkan semua kesalahan.
  2. Menjawab kesalahan dengan satu skema JSON yang konsisten.
  3. Memakai HTTP status code yang tepat (400, 404, 405, 415, 429, 500).
  4. Membatasi jumlah permintaan per IP sederhana (rate limiting).

Cara menjalankan:
  python 11_validasi_dan_error.py

Catatan:
  - Demo memanggil fungsi `tangani()` langsung, jadi tidak perlu server dan
    tidak ada port yang terbuka.
  - Rate limiter memakai waktu monotonik dan jendela geser (sliding window).
"""

import json
import time
from collections import deque


# =============================================================================
# BAGIAN 1: Hierarki kesalahan dan skema respons error
# =============================================================================


class KesalahanAPI(Exception):
    status = 500
    kode = "kesalahan_internal"

    def __init__(self, pesan, detail=None):
        self.pesan = pesan
        self.detail = detail or []
        super().__init__(pesan)


class PermintaanTidakValid(KesalahanAPI):
    status = 400
    kode = "permintaan_tidak_valid"


class TipeKontenTidakDidukung(KesalahanAPI):
    status = 415
    kode = "tipe_konten_tidak_didukung"


class TidakDitemukan(KesalahanAPI):
    status = 404
    kode = "tidak_ditemukan"


class MetodeTidakDiizinkan(KesalahanAPI):
    status = 405
    kode = "metode_tidak_diizinkan"


class TerlaluBanyakPermintaan(KesalahanAPI):
    status = 429
    kode = "terlalu_banyak_permintaan"


def skema_error(galat: KesalahanAPI, jejak: str = None):
    """Bentuk error yang sama untuk semua kesalahan yang diketahui."""
    isi = {
        "error": {
            "kode": galat.kode,
            "pesan": galat.pesan,
            "detail": galat.detail,
        }
    }
    if jejak is not None:
        isi["error"]["jejak"] = jejak
    return isi


# =============================================================================
# BAGIAN 2: Validasi request body
# =============================================================================


def validasi_buku(payload, sebagian=False):
    """Validasi manual. Semua masalah dikumpulkan, bukan berhenti di yang pertama."""
    if not isinstance(payload, dict):
        raise PermintaanTidakValid(
            "Body harus berupa objek JSON.", ["Tipe body: " + type(payload).__name__]
        )

    masalah = []
    bersih = {}

    if not sebagian or "judul" in payload:
        judul = payload.get("judul")
        if not isinstance(judul, str):
            masalah.append("judul: wajib berupa teks.")
        elif not judul.strip():
            masalah.append("judul: tidak boleh kosong.")
        elif len(judul.strip()) > 200:
            masalah.append("judul: maksimal 200 karakter.")
        else:
            bersih["judul"] = judul.strip()

    if not sebagian or "penulis" in payload:
        penulis = payload.get("penulis")
        if not isinstance(penulis, str):
            masalah.append("penulis: wajib berupa teks.")
        elif not penulis.strip():
            masalah.append("penulis: tidak boleh kosong.")
        else:
            bersih["penulis"] = penulis.strip()

    if not sebagian or "tahun" in payload:
        tahun = payload.get("tahun")
        if isinstance(tahun, bool) or not isinstance(tahun, int):
            masalah.append("tahun: wajib berupa angka bulat.")
        elif not 1000 <= tahun <= 2100:
            masalah.append("tahun: harus di antara 1000 dan 2100.")
        else:
            bersih["tahun"] = tahun

    if "stok" in payload:
        stok = payload["stok"]
        if isinstance(stok, bool) or not isinstance(stok, int):
            masalah.append("stok: wajib berupa angka bulat.")
        elif stok < 0:
            masalah.append("stok: tidak boleh negatif.")
        else:
            bersih["stok"] = stok
    elif not sebagian:
        bersih["stok"] = 0

    if masalah:
        raise PermintaanTidakValid("Validasi body gagal.", masalah)

    return bersih


# =============================================================================
# BAGIAN 3: Rate limiting per IP (sliding window)
# =============================================================================


class PembatasLaju:
    def __init__(self, batas=5, jendela_detik=30.0):
        self.batas = batas
        self.jendela = jendela_detik
        self._catatan = {}

    def _bersihkan(self, ip, sekarang):
        catatan = self._catatan.setdefault(ip, deque())
        batas_waktu = sekarang - self.jendela
        while catatan and catatan[0] <= batas_waktu:
            catatan.popleft()
        return catatan

    def izinkan(self, ip):
        sekarang = time.monotonic()
        catatan = self._bersihkan(ip, sekarang)
        if len(catatan) >= self.batas:
            return False, 0
        catatan.append(sekarang)
        return True, self.batas - len(catatan)

    def sisa(self, ip):
        sekarang = time.monotonic()
        catatan = self._bersihkan(ip, sekarang)
        return max(0, self.batas - len(catatan))


# =============================================================================
# BAGIAN 4: Aplikasi mini yang memakai validasi + error + limiter
# =============================================================================


class AplikasiMini:
    def __init__(self, pembatas=None):
        self.pembatas = pembatas or PembatasLaju(batas=5, jendela_detik=30)
        self.buku = {}
        self.urutan = 0

    def _cari(self, buku_id):
        buku = self.buku.get(buku_id)
        if buku is None:
            raise TidakDitemukan(f"Buku dengan id {buku_id} tidak ditemukan.")
        return buku

    def tangani(self, metode, jalur, payload=None, ip="127.0.0.1", tipe_konten=None):
        """Kembalikan (status, body). Semua error memakai skema yang sama."""
        metode = metode.upper()
        jalur = jalur.rstrip("/") or "/"

        # 1. Rate limit diperiksa paling awal.
        boleh, sisa = self.pembatas.izinkan(ip)
        if not boleh:
            galat = TerlaluBanyakPermintaan(
                f"Terlalu banyak permintaan dari {ip}. Coba lagi nanti."
            )
            body = skema_error(galat)
            body["error"]["batas"] = self.pembatas.batas
            body["error"]["jendela_detik"] = self.pembatas.jendela
            return galat.status, body

        try:
            # 2. Routing.
            if jalur == "/health" and metode == "GET":
                return 200, {"status": "sehat", "sisa_kuota": sisa}

            if jalur == "/debug/error":
                raise RuntimeError("Kesalahan yang tidak terduga")

            if jalur == "/buku":
                if metode == "GET":
                    return 200, {"data": list(self.buku.values()), "total": len(self.buku)}
                if metode == "POST":
                    if tipe_konten and "application/json" not in tipe_konten.lower():
                        raise TipeKontenTidakDidukung(
                            "Body harus dikirim dengan Content-Type: application/json.",
                            [f"Diterima: {tipe_konten}"],
                        )
                    data = validasi_buku(payload)
                    self.urutan += 1
                    data["id"] = self.urutan
                    self.buku[self.urutan] = data
                    return 201, {"data": data, "sisa_kuota": self.pembatas.sisa(ip)}
                raise MetodeTidakDiizinkan(f"{metode} tidak didukung di /buku.")

            if jalur.startswith("/buku/"):
                potongan = jalur.split("/")
                if len(potongan) != 3 or not potongan[2].isdigit():
                    raise TidakDitemukan(f"Jalur {jalur} tidak dikenal.")
                buku_id = int(potongan[2])
                if metode == "GET":
                    return 200, {"data": self._cari(buku_id)}
                if metode in ("PUT", "PATCH"):
                    lama = self._cari(buku_id)
                    data = validasi_buku(payload, sebagian=(metode == "PATCH"))
                    gabungan = dict(lama)
                    gabungan.update(data)
                    gabungan["id"] = buku_id
                    self.buku[buku_id] = gabungan
                    return 200, {"data": gabungan}
                if metode == "DELETE":
                    self._cari(buku_id)
                    del self.buku[buku_id]
                    return 204, None
                raise MetodeTidakDiizinkan(f"{metode} tidak didukung di {jalur}.")

            raise TidakDitemukan(f"Jalur {jalur} tidak dikenal.")

        except KesalahanAPI as galat:
            return galat.status, skema_error(galat)
        except Exception:
            # Jangan bocorkan detail internal ke klien; catat di server.
            galat = KesalahanAPI("Terjadi kesalahan internal pada server.")
            return 500, skema_error(galat, jejak="err-demo-001")


# =============================================================================
# BAGIAN 5: Demo
# =============================================================================


def jalankan_demo():
    print("=== DEMO VALIDASI, ERROR KONSISTEN, DAN RATE LIMIT ===")
    app = AplikasiMini(pembatas=PembatasLaju(batas=5, jendela_detik=30))

    def panggil(metode, jalur, payload=None, ip=None, tipe=None):
        if ip is None:
            ip_otomatis["n"] += 1
            ip = f"10.0.0.{ip_otomatis['n']}"
        status, body = app.tangani(metode, jalur, payload, ip=ip, tipe_konten=tipe)
        print(f"\n{metode:<6} {jalur:<14} ip={ip:<11} -> {status}")
        if body is not None:
            print(json.dumps(body, ensure_ascii=False, indent=2))
        return status, body

    ip_otomatis = {"n": 0}

    print("\n--- A. Permintaan valid ---")
    panggil(
        "POST",
        "/buku",
        {"judul": "Validasi Itu Penting", "penulis": "Rani", "tahun": 2024},
        tipe="application/json",
    )

    print("\n--- B. Body tidak valid: semua masalah dikumpulkan ---")
    panggil(
        "POST",
        "/buku",
        {"judul": "", "penulis": 123, "tahun": "dua ribu", "stok": -5},
        tipe="application/json",
    )

    print("\n--- C. Tipe konten salah ---")
    panggil("POST", "/buku", {"judul": "X", "penulis": "Y", "tahun": 2020}, tipe="text/plain")

    print("\n--- D. Sumber daya tidak ada dan metode salah ---")
    panggil("GET", "/buku/99")
    panggil("DELETE", "/buku/abc")
    panggil("PATCH", "/buku")

    print("\n--- E. Rate limit per IP (batas 5 permintaan) ---")
    ip = "10.0.0.9"
    for nomor in range(1, 8):
        status, body = app.tangani("GET", "/health", ip=ip)
        keterangan = "lolos" if status == 200 else body["error"]["kode"]
        print(f"  permintaan {nomor}: status {status} ({keterangan})")

    print("\n--- F. IP lain tidak terpengaruh ---")
    status, body = app.tangani("GET", "/health", ip="10.0.0.10")
    print("  ip=10.0.0.10 -> status", status, body)

    print("\n--- G. Kesalahan tak terduga tetap memakai skema sama ---")
    panggil("GET", "/debug/error")

    print("\n--- H. Aplikasi masih sehat setelah error ---")
    status, body = app.tangani("GET", "/health", ip="10.0.0.11")
    print("  status:", status, "| body:", body)

    print("\n=== RINGKASAN ===")
    print("400 untuk body tidak valid, 404 untuk data/jalur tidak ada")
    print("405 untuk metode salah, 415 untuk tipe konten salah")
    print("429 untuk rate limit, 500 untuk kesalahan internal")
    print("Semua error memakai bentuk {\"error\": {kode, pesan, detail}}")


if __name__ == "__main__":
    jalankan_demo()
