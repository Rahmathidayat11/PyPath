"""
MODUL 02 - MENENGAH PYTHON
File 12: Design Patterns

Tujuan:
1. Memakai Singleton untuk satu instance pengaturan.
2. Memakai Factory untuk membuat objek berdasarkan jenis.
3. Memakai Strategy untuk mengganti algoritma tanpa mengubah pemanggil.
4. Memakai Observer untuk memberi tahu banyak pelanggan.
5. Memakai Repository sebagai pembungkus akses data.

Cara menjalankan:
    python 12_design_patterns.py
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

# ============================================================
print("=== Singleton ===")


class Pengaturan:
    """Hanya satu instance yang boleh ada selama program berjalan."""

    _instans: "Pengaturan | None" = None

    def __new__(cls) -> "Pengaturan":
        if cls._instans is None:
            cls._instans = super().__new__(cls)
            cls._instans.data = {}
        return cls._instans


a = Pengaturan()
b = Pengaturan()
a.data["tema"] = "gelap"
print("instance sama   :", a is b)
print("data terbagi    :", b.data)

# ============================================================
print("\n=== Factory ===")


class Kendaraan:
    nama: str = "kendaraan"

    def biaya(self, km: int) -> int:
        raise NotImplementedError


class Mobil(Kendaraan):
    nama = "mobil"

    def biaya(self, km: int) -> int:
        return 5_000 + km * 3_000


class Motor(Kendaraan):
    nama = "motor"

    def biaya(self, km: int) -> int:
        return 2_000 + km * 1_000


def buat_kendaraan(jenis: str) -> Kendaraan:
    pabrik: dict[str, type[Kendaraan]] = {"mobil": Mobil, "motor": Motor}
    if jenis not in pabrik:
        raise ValueError(f"jenis kendaraan tidak dikenal: {jenis}")
    return pabrik[jenis]()


for jenis in ("mobil", "motor"):
    kendaraan = buat_kendaraan(jenis)
    print(f"{kendaraan.nama:<6} 10 km -> Rp{kendaraan.biaya(10):,}")

# ============================================================
print("\n=== Strategy ===")

StrategiDiskon = Callable[[int], int]


def tanpa_diskon(total: int) -> int:
    return total


def diskon_member(total: int) -> int:
    return int(total * 0.9)


def diskon_vip(total: int) -> int:
    return int(total * 0.8)


class Kasir:
    def __init__(self, strategi: StrategiDiskon) -> None:
        self.strategi = strategi

    def hitung(self, total: int) -> int:
        return self.strategi(total)


belanja = 200_000
for nama, strategi in (
    ("tanpa diskon", tanpa_diskon),
    ("member", diskon_member),
    ("vip", diskon_vip),
):
    print(f"{nama:<12} Rp{Kasir(strategi).hitung(belanja):,}")

# ============================================================
print("\n=== Observer ===")


class Toko:
    def __init__(self) -> None:
        self._pelanggan: list[tuple[str, Callable[[str, str, int], None]]] = []

    def berlangganan(self, nama: str, aksi: Callable[[str, str, int], None]) -> None:
        self._pelanggan.append((nama, aksi))

    def umumkan(self, produk: str, harga: int) -> None:
        print(f"  pengumuman: {produk} Rp{harga:,}")
        for nama, aksi in self._pelanggan:
            aksi(nama, produk, harga)


def kirim_notifikasi(nama: str, produk: str, harga: int) -> None:
    print(f"  notifikasi ke {nama}: {produk} tersedia Rp{harga:,}")


def catat_buku(nama: str, produk: str, harga: int) -> None:
    print(f"  buku besar {nama}: mencatat {produk}")


toko = Toko()
toko.berlangganan("Budi", kirim_notifikasi)
toko.berlangganan("Sari", catat_buku)
toko.umumkan("Keyboard Mekanik", 750_000)

# ============================================================
print("\n=== Repository ===")


@dataclass(frozen=True)
class Produk:
    kode: str
    nama: str
    harga: int


class RepositoriProduk:
    """Menyembunyikan detail penyimpanan dari kode pemakai."""

    def __init__(self) -> None:
        self._data: dict[str, Produk] = {}

    def simpan(self, produk: Produk) -> None:
        self._data[produk.kode] = produk

    def cari(self, kode: str) -> Produk | None:
        return self._data.get(kode)

    def semua(self) -> list[Produk]:
        return list(self._data.values())

    def hapus(self, kode: str) -> bool:
        return self._data.pop(kode, None) is not None


repositori = RepositoriProduk()
repositori.simpan(Produk("P01", "Mouse", 150_000))
repositori.simpan(Produk("P02", "Monitor", 1_800_000))

print("cari P02        :", repositori.cari("P02"))
print("jumlah produk   :", len(repositori.semua()))
print("hapus P01       :", repositori.hapus("P01"))
print("sisa produk     :", [p.kode for p in repositori.semua()])
print("\nselesai")
