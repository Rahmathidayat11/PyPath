"""
MODUL 02 - MENENGAH PYTHON
File 05: Regex Lanjutan

Tujuan:
1. Memakai group, named group, dan finditer.
2. Memahami lookahead/lookbehind serta greedy vs non-greedy.
3. Memakai re.sub dengan fungsi.
4. Memvalidasi email, URL, dan nomor telepon Indonesia.
5. Mem-parsing baris log dengan named group.

Cara menjalankan:
    python 05_regex_lanjutan.py
"""
from __future__ import annotations

import re
from collections import Counter

# ============================================================
print("=== Group dan named group ===")

pola_tanggal = re.compile(r"(?P<tahun>\d{4})-(?P<bulan>\d{2})-(?P<hari>\d{2})")
hasil = pola_tanggal.search("Rilis versi baru: 2026-11-01")
print("group 0        :", hasil.group(0))
print("groups()       :", hasil.groups())
print("groupdict()    :", hasil.groupdict())
print("tahun          :", hasil.group("tahun"))
print("bulan via index:", hasil.group(2))

# ============================================================
print("\n=== finditer ===")

teks = "Hubungi budi@example.com atau sari@mail.co.id besok."
pola_email_sederhana = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
for cocok in pola_email_sederhana.finditer(teks):
    print(f"  {cocok.group():<22} span={cocok.span()}")

print("findall:", pola_email_sederhana.findall(teks))

# ============================================================
print("\n=== Greedy vs non-greedy ===")

html = "<b>tebal</b> dan <i>miring</i>"
print("greedy     :", re.findall(r"<.*>", html))
print("non-greedy :", re.findall(r"<.*?>", html))
print("penjelasan : '*' rakus mengambil sejauh mungkin, '*?' berhenti di kemungkinan pertama.")

# ============================================================
print("\n=== Lookahead & lookbehind ===")

pola_password = re.compile(r"^(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$")
kandidat = ["rahasia", "Rahasia1", "Rahasia1!", "pendek1!"]
for password in kandidat:
    print(f"  {password:<12} -> {bool(pola_password.match(password))}")

harga = "Total Rp 12.500 dan diskon Rp9.000"
angka_setelah_rp = [x.strip() for x in re.findall(r"(?<=Rp)\s?[\d.]+", harga)]
print("angka setelah Rp:", angka_setelah_rp)

alamat = "admin@x.com budi@x.com sari@y.com"
print("bukan admin     :", re.findall(r"\b(?!admin)\w+@\w+\.\w+", alamat))

# ============================================================
print("\n=== re.sub dengan fungsi ===")


def samarkan_email(cocok: re.Match) -> str:
    lokal, domain = cocok.group(0).split("@")
    return lokal[:2] + "***@" + domain


print("masking email:", pola_email_sederhana.sub(samarkan_email, teks))


def format_ribuan(cocok: re.Match) -> str:
    angka = int(cocok.group(1))
    return f"{angka:,}".replace(",", ".")


print("format harga :", re.sub(r"(\d{4,})", format_ribuan, "Total 1250000 dan 9000"))

# ============================================================
print("\n=== Validasi email, URL, telepon ===")

POLA_EMAIL = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
POLA_URL = re.compile(
    r"^https?://(?:www\.)?[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?::\d{1,5})?(?:/[^\s]*)?$"
)
POLA_TELEPON = re.compile(r"^08[1-9]\d{7,10}$")


def normalisasi_telepon(nomor: str) -> str:
    """Membuang spasi/tanda baca dan mengubah +62/62 menjadi 0."""
    bersih = re.sub(r"[\s\-().]", "", nomor)
    if bersih.startswith("+62"):
        bersih = "0" + bersih[3:]
    elif bersih.startswith("62"):
        bersih = "0" + bersih[2:]
    return bersih


def cek(pola: re.Pattern, nilai: str) -> str:
    return "VALID" if pola.match(nilai) else "TIDAK"


print("-- email --")
for email in ["budi@example.com", "sari@mail.co.id", "salah@", "budi@example", "a b@c.com"]:
    print(f"  {cek(POLA_EMAIL, email):<5} {email}")

print("-- url --")
for url in [
    "https://example.com",
    "http://www.tokoku.co.id/produk?id=1",
    "ftp://example.com",
    "https://situssalah",
]:
    print(f"  {cek(POLA_URL, url):<5} {url}")

print("-- telepon --")
for nomor in ["081234567890", "+62 812-3456-7890", "0812 3456 7890", "021-1234567", "12345"]:
    bersih = normalisasi_telepon(nomor)
    print(f"  {cek(POLA_TELEPON, bersih):<5} {nomor:<20} -> {bersih}")

# ============================================================
print("\n=== Parsing log ===")

baris_log = [
    "2026-11-01 08:15:02 INFO     app.auth  User budi login berhasil",
    "2026-11-01 08:15:10 WARNING  app.db    Koneksi lambat: 1200ms",
    "2026-11-01 08:15:12 ERROR    app.auth  Gagal login: password salah",
    "2026-11-01 08:15:20 INFO     app.order Pesanan #123 dibuat",
]

POLA_LOG = re.compile(
    r"^(?P<waktu>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL)\s+"
    r"(?P<modul>\S+)\s+"
    r"(?P<pesan>.+)$"
)

level_counter = Counter()
pesan_error = []
for baris in baris_log:
    cocok = POLA_LOG.match(baris)
    if cocok is None:
        print("  baris tidak dikenali:", baris)
        continue
    data = cocok.groupdict()
    level_counter[data["level"]] += 1
    if data["level"] == "ERROR":
        pesan_error.append(data["pesan"])

print("jumlah per level  :", dict(level_counter))
print("pesan error       :", pesan_error)
print("waktu log terakhir:", POLA_LOG.match(baris_log[-1]).group("waktu"))

latensi = [int(x) for x in re.findall(r"(\d+)ms", " ".join(baris_log))]
print("latensi (ms)      :", latensi)

# ============================================================
print("\n=== re.VERBOSE dan re.escape ===")

POLA_VERBOSE = re.compile(
    r"""
    ^
    (?P<nama>[A-Za-z ]+?)     # nama barang
    \s*:\s*                    # pemisah titik dua
    (?P<jumlah>\d+)            # jumlah
    $
    """,
    re.VERBOSE,
)
print("verbose     :", POLA_VERBOSE.match("Kopi Susu : 3").groupdict())

teks_escape = "harga (promo) = 10.000?"
print("escape      :", re.escape(teks_escape))
print("cari literal:", bool(re.search(re.escape("(promo)"), teks_escape)))

# ============================================================
print("\nRingkasan: named group membuat kode parsing lebih terbaca, lookaround memeriksa")
print("konteks tanpa mengonsumsi teks, dan pola sebaiknya di-compile sekali saja.")
