"""
MODUL 02 - MENENGAH PYTHON
File 03: Decorator Lanjutan

Tujuan:
1. Memakai decorator dengan argumen dan functools.wraps.
2. Memahami stacked decorator dan urutan eksekusinya.
3. Membuat class-based decorator.
4. Mengimplementasikan cache, retry, dan rate limit sederhana.

Cara menjalankan:
    python 03_decorator_lanjutan.py
"""
from __future__ import annotations

import time
from functools import lru_cache, update_wrapper, wraps

# ============================================================
print("=== functools.wraps ===")


def tanpa_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


def dengan_wraps(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@tanpa_wraps
def fungsi_a(x):
    """Dokumen fungsi A."""
    return x * 2


@dengan_wraps
def fungsi_b(x):
    """Dokumen fungsi B."""
    return x * 2


print("tanpa wraps :", fungsi_a.__name__, "| doc:", fungsi_a.__doc__)
print("dengan wraps:", fungsi_b.__name__, "| doc:", fungsi_b.__doc__)
print("catatan     : wraps menyalin __name__, __doc__, dan metadata lain ke wrapper.")

# ============================================================
print("\n=== Decorator dengan argumen ===")


def ulangi(jumlah: int):
    def dekorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            hasil = None
            for _ in range(jumlah):
                hasil = func(*args, **kwargs)
            return hasil
        return wrapper
    return dekorator


@ulangi(3)
def sapa(nama: str) -> str:
    print("  halo", nama)
    return nama.upper()


print("hasil ulangi:", sapa("budi"))

# ============================================================
print("\n=== Stacked decorator ===")


def catat(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  -> masuk {func.__name__}{args}")
        hasil = func(*args, **kwargs)
        print(f"  <- keluar {func.__name__} = {hasil}")
        return hasil
    return wrapper


def ukur_waktu(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        mulai = time.perf_counter()
        hasil = func(*args, **kwargs)
        durasi = (time.perf_counter() - mulai) * 1000
        print(f"  waktu {func.__name__}: {durasi:.2f} ms")
        return hasil
    return wrapper


@catat
@ukur_waktu
def jumlah_kuadrat(n: int) -> int:
    return sum(i * i for i in range(n))


print("hasil:", jumlah_kuadrat(100_000))
print("catatan: decorator paling atas (catat) membungkus paling luar,")
print("         jadi dieksekusi paling awal saat masuk dan paling akhir saat keluar.")

# ============================================================
print("\n=== Class-based decorator ===")


class HitungPanggilan:
    def __init__(self, func):
        self.func = func
        self.jumlah = 0
        update_wrapper(self, func)

    def __call__(self, *args, **kwargs):
        self.jumlah += 1
        print(f"  panggilan ke-{self.jumlah} ke {self.func.__name__}")
        return self.func(*args, **kwargs)


@HitungPanggilan
def kali(a: int, b: int) -> int:
    return a * b


print("kali(2, 3):", kali(2, 3))
print("kali(4, 5):", kali(4, 5))
print("total panggilan:", kali.jumlah)
print("nama tetap     :", kali.__name__)

# ============================================================
print("\n=== Cache: manual vs lru_cache ===")


def memo(func):
    cache: dict[tuple, object] = {}

    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper


@memo
def fib_memo(n: int) -> int:
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)


panggilan_lru = 0


@lru_cache(maxsize=None)
def fib_lru(n: int) -> int:
    global panggilan_lru
    panggilan_lru += 1
    return n if n < 2 else fib_lru(n - 1) + fib_lru(n - 2)


print("fib_memo(30)   :", fib_memo(30))
print("fib_lru(30)    :", fib_lru(30), "| perhitungan unik:", panggilan_lru)
print("cache_info     :", fib_lru.cache_info())

# ============================================================
print("\n=== Retry ===")


def retry(maks: int = 3, jeda: float = 0.01):
    def dekorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for percobaan in range(1, maks + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as err:
                    print(f"  percobaan {percobaan}/{maks} gagal: {err}")
                    if percobaan == maks:
                        raise
                    time.sleep(jeda)
        return wrapper
    return dekorator


jumlah_panggilan = {"n": 0}


@retry(maks=4, jeda=0.01)
def layanan_tidak_stabil() -> str:
    jumlah_panggilan["n"] += 1
    if jumlah_panggilan["n"] < 3:
        raise ConnectionError("koneksi putus")
    return "data berhasil diambil"


print("hasil retry:", layanan_tidak_stabil())

# ============================================================
print("\n=== Rate limit ===")


def batasi_laju(maks_per_detik: int):
    jeda_min = 1.0 / maks_per_detik

    def dekorator(func):
        terakhir = {"waktu": float("-inf")}

        @wraps(func)
        def wrapper(*args, **kwargs):
            selisih = time.perf_counter() - terakhir["waktu"]
            if selisih < jeda_min:
                time.sleep(jeda_min - selisih)
            terakhir["waktu"] = time.perf_counter()
            return func(*args, **kwargs)
        return wrapper
    return dekorator


@batasi_laju(10)
def panggil_api(nomor: int) -> str:
    return f"respons-{nomor}"


mulai = time.perf_counter()
for i in range(1, 6):
    panggil_api(i)
total_waktu = time.perf_counter() - mulai
print(f"5 panggilan dengan batas 10/detik butuh {total_waktu:.2f} detik")
print("tanpa rate limit seharusnya jauh lebih cepat.")

# ============================================================
print("\nRingkasan: decorator membungkus fungsi tanpa mengubah isinya.")
print("Gunakan wraps, simpan state di closure/objek, dan jaga efek samping tetap kecil.")
