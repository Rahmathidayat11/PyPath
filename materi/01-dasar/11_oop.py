"""
MODUL 01 - DASAR PYTHON
File 11: Object Oriented Programming (OOP)

Tujuan:
1. Membuat class, objek, atribut, dan method.
2. Inheritance, encapsulation, polymorphism.
3. property, classmethod, staticmethod, dan dunder method.

Cara menjalankan:
    python 11_oop.py
"""

# ============================================================
print("=== Class dasar ===")
class Mahasiswa:
    """Merepresentasikan seorang mahasiswa."""

    jumlah_mahasiswa = 0          # atribut class (dibagi semua objek)

    def __init__(self, nama: str, nim: str, ipk: float = 0.0):
        # atribut instance
        self.nama = nama
        self.nim = nim
        self.ipk = ipk
        Mahasiswa.jumlah_mahasiswa += 1

    def perkenalan(self) -> str:
        return f"Halo, saya {self.nama} (NIM {self.nim}), IPK {self.ipk}"

    def __str__(self) -> str:
        return f"Mahasiswa({self.nama})"

    def __repr__(self) -> str:
        return f"Mahasiswa(nama={self.nama!r}, nim={self.nim!r}, ipk={self.ipk})"

budi = Mahasiswa("Budi", "2024001", 3.75)
sari = Mahasiswa("Sari", "2024002", 3.9)
print(budi.perkenalan())
print("str :", str(budi))
print("repr:", repr(budi))
print("jumlah objek:", Mahasiswa.jumlah_mahasiswa)

# ============================================================
print("\n=== Encapsulation dengan property ===")
class RekeningBank:
    def __init__(self, pemilik: str, saldo: float = 0):
        self.pemilik = pemilik
        self._saldo = saldo          # konvensi: "internal" (protected)

    @property
    def saldo(self) -> float:
        """Getter: akses seperti atribut biasa."""
        return self._saldo

    @saldo.setter
    def saldo(self, nilai: float):
        if nilai < 0:
            raise ValueError("Saldo tidak boleh negatif")
        self._saldo = nilai

    def setor(self, jumlah: float):
        if jumlah <= 0:
            raise ValueError("Jumlah setor harus positif")
        self._saldo += jumlah

    def tarik(self, jumlah: float):
        if jumlah > self._saldo:
            raise ValueError("Saldo tidak cukup")
        self._saldo -= jumlah

rek = RekeningBank("Budi", 100000)
rek.setor(50000)
rek.tarik(30000)
print(f"Saldo {rek.pemilik}: Rp{rek.saldo:,}")

try:
    rek.saldo = -5000
except ValueError as e:
    print("Validasi:", e)

# ============================================================
print("\n=== Inheritance & polymorphism ===")
class Hewan:
    def __init__(self, nama: str):
        self.nama = nama

    def bersuara(self) -> str:
        return "..."

    def info(self) -> str:
        return f"{self.nama} bersuara: {self.bersuara()}"


class Anjing(Hewan):
    def bersuara(self) -> str:
        return "Guk guk!"


class Kucing(Hewan):
    def __init__(self, nama: str, warna: str):
        super().__init__(nama)     # memanggil __init__ parent
        self.warna = warna

    def bersuara(self) -> str:
        return "Meow!"

    def info(self) -> str:
        return super().info() + f" (warna {self.warna})"


hewan_list = [Anjing("Rex"), Kucing("Milo", "putih"), Hewan("Makhluk")]
for h in hewan_list:
    print(" ", h.info())

print("Apakah Anjing turunan Hewan?", isinstance(hewan_list[0], Hewan))
print("Apakah Kucing turunan Anjing?", issubclass(Kucing, Anjing))

# ============================================================
print("\n=== classmethod & staticmethod ===")
class Suhu:
    def __init__(self, celsius: float):
        self.celsius = celsius

    @classmethod
    def dari_fahrenheit(cls, f: float) -> "Suhu":
        """Alternatif constructor."""
        return cls((f - 32) * 5 / 9)

    @staticmethod
    def fahrenheit_ke_celsius(f: float) -> float:
        """Utilitas, tidak butuh self/cls."""
        return (f - 32) * 5 / 9

    def __str__(self):
        return f"{self.celsius:.1f}°C"

print("Dari 212°F:", Suhu.dari_fahrenheit(212))
print("Static     :", round(Suhu.fahrenheit_ke_celsius(98.6), 1))

# ============================================================
print("\n=== Dunder method (operator overloading) ===")
class Uang:
    def __init__(self, jumlah: int):
        self.jumlah = jumlah

    def __add__(self, other):
        return Uang(self.jumlah + other.jumlah)

    def __eq__(self, other):
        return self.jumlah == other.jumlah

    def __lt__(self, other):
        return self.jumlah < other.jumlah

    def __len__(self):
        return len(str(abs(self.jumlah)))

    def __str__(self):
        return f"Rp{self.jumlah:,}"

a, b = Uang(50000), Uang(25000)
print("a + b =", a + b)
print("a == b:", a == b, "| a > b:", a > b)
print("len(a):", len(a), "(jumlah digit)")

# ============================================================
print("\n=== Inheritance berlapis & abstract method ===")
from abc import ABC, abstractmethod

class Bentuk(ABC):
    @abstractmethod
    def luas(self) -> float:
        ...

    def deskripsi(self) -> str:
        return f"{self.__class__.__name__} dengan luas {self.luas():.2f}"

class PersegiPanjang(Bentuk):
    def __init__(self, p: float, l: float):
        self.p, self.l = p, l

    def luas(self) -> float:
        return self.p * self.l

class Lingkaran(Bentuk):
    def __init__(self, r: float):
        self.r = r

    def luas(self) -> float:
        import math
        return math.pi * self.r ** 2

for bentuk in [PersegiPanjang(4, 5), Lingkaran(7)]:
    print(" ", bentuk.deskripsi())

try:
    Bentuk()   # tidak bisa instansiasi class abstract
except TypeError as e:
    print("Abstract class:", e)

# ============================================================
print("\n=== dataclass (cara ringkas membuat class data) ===")
from dataclasses import dataclass, field

@dataclass
class Produk:
    nama: str
    harga: int
    stok: int = 0
    tag: list[str] = field(default_factory=list)

    def total_nilai(self) -> int:
        return self.harga * self.stok

p1 = Produk("Laptop", 12000000, 5, ["elektronik"])
p2 = Produk("Mouse", 150000, 20)
print(p1)
print(p2)
print("total nilai stok laptop:", f"Rp{p1.total_nilai():,}")
print("p1 == Produk serupa?", p1 == Produk("Laptop", 12000000, 5, ["elektronik"]))
