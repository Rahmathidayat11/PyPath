"""
MODUL 02 - MENENGAH PYTHON
File 13: Clean Code dan Refactor

Tujuan:
1. Melihat contoh kode "sebelum" yang sulit dibaca.
2. Menulis ulang menjadi kode "sesudah" yang jelas.
3. Menerapkan DRY (jangan mengulang logika yang sama).
4. Menerapkan KISS (pilih solusi paling sederhana yang benar).
5. Menangani error dengan exception yang jelas.
6. Memperbaiki penamaan variabel dan fungsi.
7. Membuktikan hasil refactor sama dengan versi awal memakai assert.

Cara menjalankan:
    python 13_clean_code_refactor.py
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

# ============================================================
print("=== kode sebelum refactor ===")

# Nama singkat, angka ajaib, dan logika bercampur dalam satu fungsi.
def h(d):
    t = 0
    for x in d:
        if x[1] > 0:
            if x[2] > 0:
                t = t + x[1] * x[2] * 1.1
    return int(t)


data_mentah = [(1, 10_000, 2), (2, 5_000, 3), (3, -1_000, 4), (4, 2_000, 0)]
print("hasil versi lama:", h(data_mentah))

# ============================================================
print("\n=== kode sesudah refactor ===")

PAJAK = 1.1


@dataclass(frozen=True)
class Item:
    """Satu baris belanja: harga satuan dan jumlah barang."""

    harga: int
    jumlah: int

    @property
    def valid(self) -> bool:
        return self.harga > 0 and self.jumlah > 0

    @property
    def subtotal(self) -> int:
        return self.harga * self.jumlah


def total_belanja(item: Iterable[Item]) -> int:
    """Menghitung total belanja setelah pajak, item tidak valid dilewati."""
    subtotal_valid = (baris.subtotal for baris in item if baris.valid)
    return int(sum(subtotal_valid) * PAJAK)


item_belanja = [Item(harga=10_000, jumlah=2), Item(harga=5_000, jumlah=3)]
item_belanja += [Item(harga=-1_000, jumlah=4), Item(harga=2_000, jumlah=0)]

print("hasil versi baru:", total_belanja(item_belanja))
assert h(data_mentah) == total_belanja(item_belanja), "refactor mengubah hasil"

# ============================================================
print("\n=== DRY: satu fungsi untuk dua kebutuhan ===")


def diskon_lama_member(total: int) -> int:
    return int(total - total * 0.10)


def diskon_lama_vip(total: int) -> int:
    return int(total - total * 0.20)


def hitung_diskon(total: int, persen: float) -> int:
    """Satu implementasi dipakai ulang untuk semua tingkat diskon."""
    return int(total * (1 - persen / 100))


print("member  :", hitung_diskon(200_000, 10))
print("vip     :", hitung_diskon(200_000, 20))
assert diskon_lama_member(200_000) == hitung_diskon(200_000, 10)
assert diskon_lama_vip(200_000) == hitung_diskon(200_000, 20)

# ============================================================
print("\n=== KISS: ganti percabangan panjang dengan pemetaan ===")


def ongkir_lama(kota: str) -> int:
    if kota == "jakarta":
        return 10_000
    elif kota == "bandung":
        return 15_000
    elif kota == "surabaya":
        return 20_000
    else:
        return 25_000


TARIF_ONGKIR = {"jakarta": 10_000, "bandung": 15_000, "surabaya": 20_000}
ONGKIR_DEFAULT = 25_000


def ongkir_baru(kota: str) -> int:
    return TARIF_ONGKIR.get(kota.lower(), ONGKIR_DEFAULT)


for kota in ("Jakarta", "Bandung", "Medan"):
    assert ongkir_lama(kota.lower()) == ongkir_baru(kota)
    print(f"{kota:<8} Rp{ongkir_baru(kota):,}")

# ============================================================
print("\n=== error handling yang jelas ===")


class StokTidakCukup(Exception):
    """Dilempar saat jumlah permintaan melebihi stok tersedia."""


def ambil_stok(stok: dict[str, int], barang: str, jumlah: int) -> int:
    if jumlah <= 0:
        raise ValueError("jumlah pengambilan harus lebih dari nol")
    tersedia = stok.get(barang, 0)
    if tersedia < jumlah:
        raise StokTidakCukup(
            f"stok {barang} hanya {tersedia}, diminta {jumlah}"
        )
    stok[barang] = tersedia - jumlah
    return stok[barang]


gudang = {"apel": 10, "jeruk": 3}
print("ambil apel 4    : sisa", ambil_stok(gudang, "apel", 4))

for barang, jumlah in (("jeruk", 5), ("apel", 0)):
    try:
        ambil_stok(gudang, barang, jumlah)
    except (StokTidakCukup, ValueError) as kesalahan:
        print(f"gagal {barang:<6}: {kesalahan}")

# ============================================================
print("\n=== penamaan yang lebih baik ===")
penamaan = [
    ("d", "data_mentah"),
    ("t", "total"),
    ("x[1] * x[2]", "harga * jumlah"),
    ("h()", "total_belanja()"),
    ("proses()", "hitung_pajak()"),
]
for buruk, baik in penamaan:
    print(f"  {buruk:<14} -> {baik}")

# ============================================================
print("\n=== ringkasan prinsip ===")
print("DRY  : satu logika, satu tempat.")
print("KISS : solusi sederhana yang mudah dibaca.")
print("Nama : sebutkan maksud, bukan huruf acak.")
print("Error: lempar exception spesifik, tangani di tempat yang tepat.")
print("\nselesai")
