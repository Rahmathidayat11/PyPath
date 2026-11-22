"""Model data dan validasi untuk paket mini_api."""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Buku:
    """Bentuk data buku yang dipakai di seluruh lapisan mini_api."""

    id: Optional[int]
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

    @classmethod
    def dari_baris(cls, baris):
        """Buat Buku dari sqlite3.Row (atau dict)."""
        if baris is None:
            return None
        return cls(
            id=baris["id"],
            judul=baris["judul"],
            penulis=baris["penulis"],
            tahun=baris["tahun"],
            stok=baris["stok"],
        )


class DataTidakValid(ValueError):
    """Berisi daftar masalah validasi, bukan hanya pesan pertama."""

    def __init__(self, masalah):
        self.masalah = list(masalah)
        super().__init__("; ".join(self.masalah))


def validasi_buku(payload, sebagian=False):
    """Validasi body buku dan kembalikan dict bersih.

    sebagian=True dipakai untuk PUT/PATCH: hanya field yang dikirim yang diperiksa.
    """
    if not isinstance(payload, dict):
        raise DataTidakValid(["Body harus berupa objek JSON."])

    masalah = []
    bersih = {}

    if not sebagian or "judul" in payload:
        judul = payload.get("judul")
        if not isinstance(judul, str):
            masalah.append("judul wajib berupa teks.")
        elif not judul.strip():
            masalah.append("judul tidak boleh kosong.")
        elif len(judul.strip()) > 200:
            masalah.append("judul maksimal 200 karakter.")
        else:
            bersih["judul"] = judul.strip()

    if not sebagian or "penulis" in payload:
        penulis = payload.get("penulis")
        if not isinstance(penulis, str):
            masalah.append("penulis wajib berupa teks.")
        elif not penulis.strip():
            masalah.append("penulis tidak boleh kosong.")
        else:
            bersih["penulis"] = penulis.strip()

    if not sebagian or "tahun" in payload:
        tahun = payload.get("tahun")
        if isinstance(tahun, bool) or not isinstance(tahun, int):
            masalah.append("tahun wajib berupa angka bulat.")
        elif not 1000 <= tahun <= 2100:
            masalah.append("tahun harus di antara 1000 dan 2100.")
        else:
            bersih["tahun"] = tahun

    if "stok" in payload:
        stok = payload["stok"]
        if isinstance(stok, bool) or not isinstance(stok, int):
            masalah.append("stok wajib berupa angka bulat.")
        elif stok < 0:
            masalah.append("stok tidak boleh negatif.")
        else:
            bersih["stok"] = stok
    elif not sebagian:
        bersih["stok"] = 0

    if masalah:
        raise DataTidakValid(masalah)

    return bersih
