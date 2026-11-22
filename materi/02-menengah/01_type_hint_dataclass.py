"""
MODUL 02 - MENENGAH PYTHON
File 01: Type Hint, Dataclass, Enum, dan Protocol

Tujuan:
1. Menulis type hint modern: list[int], dict[str, int], tuple, Optional/Union.
2. Memakai TypedDict untuk data berbentuk dict dengan kunci tetap.
3. Memakai Callable sebagai tipe fungsi.
4. Membuat dataclass: field, default_factory, frozen, __post_init__.
5. Membuat Enum untuk nilai terbatas dan Protocol sebagai kontrak.
6. Mengenal pemeriksaan statis gaya mypy.

Cara menjalankan:
    python 01_type_hint_dataclass.py
"""
from __future__ import annotations

import importlib.util
from dataclasses import asdict, dataclass, field, fields, replace
from enum import Enum
from typing import Callable, Optional, Protocol, TypedDict, Union, get_type_hints

# ============================================================
print("=== Type hint dasar ===")


def rata_rata(nilai: list[int]) -> float:
    """list[int]: list yang seluruh isinya int."""
    return sum(nilai) / len(nilai)


def hitung_kata(teks: str) -> dict[str, int]:
    """dict[str, int]: kunci string, nilai integer."""
    hasil: dict[str, int] = {}
    for kata in teks.lower().split():
        hasil[kata] = hasil.get(kata, 0) + 1
    return hasil


def koordinat() -> tuple[float, float]:
    """tuple dengan jumlah dan tipe elemen yang tetap."""
    return (-6.2, 106.8)


print("rata_rata   :", rata_rata([80, 90, 70]))
print("hitung_kata :", hitung_kata("apel jeruk apel"))
print("koordinat   :", koordinat())

# ============================================================
print("\n=== Optional, Union, dan Callable ===")


def cari_umur(nama: str, data: dict[str, int]) -> Optional[int]:
    """Optional[int] sama dengan int | None: boleh int, boleh None."""
    return data.get(nama)


def normalisasi(nilai: Union[int, float, str]) -> float:
    """Union: menerima salah satu dari beberapa tipe."""
    return float(nilai)


Operasi = Callable[[int, int], int]


def terapkan(a: int, b: int, operasi: Operasi) -> int:
    """Callable[[int, int], int]: fungsi dengan 2 argumen int, hasil int."""
    return operasi(a, b)


umur = {"budi": 20, "sari": 22}
print("cari_umur   :", cari_umur("budi", umur), "| tidak ada:", cari_umur("andi", umur))
print("normalisasi :", normalisasi("42.5"), normalisasi(7))
print("terapkan    :", terapkan(6, 7, lambda a, b: a * b))
print("tipe Operasi:", Operasi)

# ============================================================
print("\n=== TypedDict ===")


class Konfigurasi(TypedDict):
    nama: str
    port: int
    debug: bool


konfig: Konfigurasi = {"nama": "server-utama", "port": 8080, "debug": False}
print("konfig      :", konfig)
print("kunci       :", list(konfig.keys()))
print("port + 1    :", konfig["port"] + 1)
print("catatan     : TypedDict hanya untuk type checker; saat runtime tetap dict biasa.")

# ============================================================
print("\n=== Type hint tidak dicek saat runtime ===")


def tambah_satu(x: int) -> int:
    return x + 1


try:
    hasil_salah = tambah_satu("teks")
    print("hasil aneh  :", hasil_salah)
except TypeError as err:
    print("baru gagal saat dipakai:", err)

print("get_type_hints:", get_type_hints(tambah_satu))
print("catatan       : mypy/pyright yang menangkap kesalahan tipe sebelum program jalan.")

# mypy bersifat opsional; modul tetap berjalan tanpa itu.
if importlib.util.find_spec("mypy") is None:
    print("mypy belum terpasang (opsional): pip install mypy")
else:
    print("mypy tersedia: coba 'mypy 01_type_hint_dataclass.py'")

# ============================================================
print("\n=== Dataclass ===")


@dataclass
class Produk:
    nama: str
    harga: int
    stok: int = 0
    tag: list[str] = field(default_factory=list)
    catatan: str = field(default="", repr=False, compare=False)

    def __post_init__(self) -> None:
        """Dipanggil otomatis setelah __init__ selesai."""
        if self.harga < 0:
            raise ValueError("harga tidak boleh negatif")
        self.nama = self.nama.strip().title()

    def total_nilai(self) -> int:
        return self.harga * self.stok


kopi = Produk("  kopi susu ", 18000, 5, ["minuman"])
teh = Produk("teh", 8000, 10, ["minuman"])
print("kopi           :", kopi)
print("asdict         :", asdict(kopi))
print("total nilai    :", kopi.total_nilai())
print("fields         :", [f.name for f in fields(Produk)])
print("sama dengan baru?:", kopi == Produk("kopi susu", 18000, 5, ["minuman"]))
print("tag unik per objek:", kopi.tag is not teh.tag, "(default_factory membuat list baru)")

try:
    Produk("gratis", -1)
except ValueError as err:
    print("validasi       :", err)

# ============================================================
print("\n=== Dataclass frozen (immutable) ===")


@dataclass(frozen=True)
class Titik:
    x: float
    y: float

    def __post_init__(self) -> None:
        if not (0 <= self.x <= 100 and 0 <= self.y <= 100):
            raise ValueError("koordinat harus di rentang 0..100")


titik = Titik(10, 20)
print("titik          :", titik)
try:
    titik.x = 50
except Exception as err:
    print("gagal diubah   :", type(err).__name__, "-", err)

titik_baru = replace(titik, x=50)
print("replace        :", titik_baru)
print("objek asli tetap:", titik)

try:
    Titik(200, 0)
except ValueError as err:
    print("validasi       :", err)

# ============================================================
print("\n=== Enum ===")


class StatusPesanan(Enum):
    BARU = "baru"
    DIKEMAS = "dikemas"
    DIKIRIM = "dikirim"
    SELESAI = "selesai"


print("nama & nilai   :", StatusPesanan.BARU.name, StatusPesanan.BARU.value)
print("cari dari nilai:", StatusPesanan("dikirim"))
print("identitas      :", StatusPesanan("dikirim") is StatusPesanan.DIKIRIM)
print("semua status   :", [s.value for s in StatusPesanan])

try:
    StatusPesanan("batal")
except ValueError as err:
    print("nilai asing    :", err)

# ============================================================
print("\n=== Protocol (structural typing) ===")


class BisaBersuara(Protocol):
    def bersuara(self) -> str:
        """Kontrak: kelas apa pun yang punya metode ini dianggap cocok."""
        ...


class Kucing:
    def bersuara(self) -> str:
        return "Meong"


class Robot:
    def bersuara(self) -> str:
        return "Beep boop"


def tampilkan_suara(makhluk: BisaBersuara) -> None:
    print("  suara:", makhluk.bersuara())


tampilkan_suara(Kucing())
tampilkan_suara(Robot())
print("catatan        : tidak perlu inheritance, cukup bentuk metodenya sama.")

# ============================================================
print("\nRingkasan: type hint membantu editor & type checker, dataclass mengurangi boilerplate,")
print("Enum membatasi nilai, dan Protocol menjadi kontrak tanpa pewarisan.")
