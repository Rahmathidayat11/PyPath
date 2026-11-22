"""
MODUL 04 - DATA & OTOMASI
File 07: Web Scraping dengan Standard Library (html.parser)

Tujuan:
1. Memahami cara kerja parser HTML tanpa library eksternal.
2. Membuat halaman HTML lokal sebagai simulasi halaman produk.
3. Mengekstrak nama dan harga produk, lalu menyimpannya ke CSV.
4. Memahami etika scraping: robots.txt, rate limit, dan Terms of Service.

Cara menjalankan:
    python 07_web_scraping_stdlib.py

Catatan etika scraping (WAJIB dibaca sebelum scraping situs nyata):
- Periksa robots.txt (mis. https://situs.com/robots.txt). Hormati bagian Disallow.
- Batasi kecepatan permintaan (rate limit), mis. jeda 1-2 detik antar request.
- Baca Terms of Service (ToS). Banyak situs melarang scraping otomatis.
- Jangan mengambil data pribadi, jangan membebani server, dan patuhi hukum yang berlaku.
- Untuk kebutuhan produksi, utamakan API resmi bila tersedia.
File ini TIDAK mengakses internet; ia hanya mem-parsing HTML lokal.
"""

import csv
from html.parser import HTMLParser
from pathlib import Path

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)

FILE_HTML = OUT / "halaman_produk.html"
FILE_CSV = OUT / "produk_scraping.csv"

HTML_CONTOH = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Katalog Produk Elektronik</title>
</head>
<body>
  <h1>Katalog Produk Elektronik</h1>
  <div class="daftar">
    <div class="produk">
      <h3 class="nama">Laptop Asus VivoBook</h3>
      <span class="harga">Rp8.500.000</span>
    </div>
    <div class="produk">
      <h3 class="nama">Mouse Logitech M331</h3>
      <span class="harga">Rp185.000</span>
    </div>
    <div class="produk">
      <h3 class="nama">Keyboard Mechanical</h3>
      <span class="harga">Rp450.000</span>
    </div>
    <div class="produk">
      <h3 class="nama">Monitor LG 24 inch</h3>
      <span class="harga">Rp2.150.000</span>
    </div>
    <div class="produk">
      <h3 class="nama">Headset Sony WH-CH510</h3>
      <span class="harga">Rp799.000</span>
    </div>
    <div class="produk">
      <h3 class="nama">Webcam Logitech C270</h3>
      <span class="harga">Rp425.000</span>
    </div>
    <div class="produk">
      <h3 class="nama">SSD Samsung 1TB</h3>
      <span class="harga">Rp1.350.000</span>
    </div>
    <div class="produk">
      <h3 class="nama">Flashdisk SanDisk 64GB</h3>
      <span class="harga">Rp95.000</span>
    </div>
  </div>
</body>
</html>
"""


class ParserProduk(HTMLParser):
    """Parser HTML sederhana untuk mengambil nama & harga dari blok div.produk."""

    def __init__(self):
        super().__init__()
        self.daftar_produk = []
        self._di_produk = False
        self._aktif = None      # tuple (jenis_field, nama_tag)
        self._buf = []
        self._data = {}

    def handle_starttag(self, tag, attrs):
        kelas = (dict(attrs).get("class") or "").split()
        if tag == "div" and "produk" in kelas:
            self._di_produk = True
            self._data = {}
        elif self._di_produk and tag in ("h3", "span"):
            if "nama" in kelas:
                self._aktif = ("nama", tag)
                self._buf = []
            elif "harga" in kelas:
                self._aktif = ("harga", tag)
                self._buf = []

    def handle_data(self, data):
        if self._aktif:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if self._aktif and tag == self._aktif[1]:
            teks = " ".join("".join(self._buf).split())
            self._data[self._aktif[0]] = teks
            self._aktif = None
            self._buf = []
        if tag == "div" and self._di_produk:
            if self._data:
                self.daftar_produk.append(self._data)
            self._di_produk = False
            self._data = {}


def harga_ke_angka(teks):
    """Mengubah 'Rp8.500.000' menjadi 8500000."""
    angka = "".join(ch for ch in teks if ch.isdigit())
    return int(angka) if angka else 0


def cetak_tabel(judul, headers, rows):
    data_tabel = [[str(sel) for sel in baris] for baris in rows]
    lebar = [len(h) for h in headers]
    for baris in data_tabel:
        for i, sel in enumerate(baris):
            lebar[i] = max(lebar[i], len(sel))
    garis = "+" + "+".join("-" * (w + 2) for w in lebar) + "+"
    print(judul)
    print(garis)
    print("| " + " | ".join(h.ljust(w) for h, w in zip(headers, lebar)) + " |")
    print(garis)
    for baris in data_tabel:
        isi = [(sel.ljust(w) if i == 0 else sel.rjust(w)) for i, (sel, w) in enumerate(zip(baris, lebar))]
        print("| " + " | ".join(isi) + " |")
    print(garis)


# ============================================================
print("=== 1. Membuat halaman HTML lokal ===")
FILE_HTML.write_text(HTML_CONTOH, encoding="utf-8")
print("File HTML :", FILE_HTML)

# ============================================================
print("\n=== 2. Parsing dengan html.parser ===")
html = FILE_HTML.read_text(encoding="utf-8")

parser = ParserProduk()
parser.feed(html)
print("Jumlah produk ditemukan:", len(parser.daftar_produk))

hasil = []
for item in parser.daftar_produk:
    nama = item.get("nama", "(tanpa nama)")
    harga_teks = item.get("harga", "Rp0")
    hasil.append({"nama": nama, "harga": harga_ke_angka(harga_teks)})

cetak_tabel(
    "\nHasil ekstraksi:",
    ["No", "Nama Produk", "Harga"],
    [[i, p["nama"], f"Rp{p['harga']:,}"] for i, p in enumerate(hasil, start=1)],
)

# ============================================================
print("\n=== 3. Menyimpan ke CSV ===")
with open(FILE_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["nama", "harga"])
    writer.writeheader()
    writer.writerows(hasil)

print("CSV disimpan:", FILE_CSV)

if hasil:
    daftar_harga = [p["harga"] for p in hasil]
    termurah = min(hasil, key=lambda p: p["harga"])
    termahal = max(hasil, key=lambda p: p["harga"])
    rata_rata = sum(daftar_harga) / len(daftar_harga)
    print(f"Produk termurah : {termurah['nama']} (Rp{termurah['harga']:,})")
    print(f"Produk termahal : {termahal['nama']} (Rp{termahal['harga']:,})")
    print(f"Rata-rata harga : Rp{rata_rata:,.0f}")

# ============================================================
print("\n=== 4. Etika scraping ===")
print("1. Cek robots.txt dan patuhi aturan Disallow.")
print("2. Beri jeda antar request (rate limit), jangan membanjiri server.")
print("3. Baca Terms of Service; hormati larangan scraping.")
print("4. Jangan mengambil data pribadi atau konten berhak cipta tanpa izin.")
print("5. Gunakan API resmi jika tersedia.")
print("\nSelesai.")
