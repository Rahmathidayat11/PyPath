"""
MODUL 04 - DATA & OTOMASI
File 08: Web Scraping dengan BeautifulSoup (opsional)

Tujuan:
1. Membandingkan cara parsing HTML: html.parser vs BeautifulSoup.
2. Default memakai HTML lokal (tanpa internet), dengan opsi --url.
3. Jika bs4 tidak terpasang: memberi instruksi install dan memakai fallback stdlib.

Cara menjalankan:
    python 08_web_scraping_bs4.py
    python 08_web_scraping_bs4.py --url https://contoh.com/halaman

Install opsional:
    pip install beautifulsoup4 requests

Etika scraping:
- Hormati robots.txt, ToS, dan rate limit.
- Opsi --url hanya untuk halaman yang Anda berhak akses.
- Jangan mengambil data pribadi dan jangan membebani server.
- Utamakan API resmi bila tersedia.
"""

import argparse
import csv
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

OUT = Path(__file__).parent / "_output"
OUT.mkdir(exist_ok=True)

FILE_HTML = OUT / "halaman_produk_bs4.html"
FILE_CSV = OUT / "produk_bs4.csv"

HTML_CONTOH = """<!DOCTYPE html>
<html lang="id">
<head><meta charset="utf-8"><title>Katalog Toko</title></head>
<body>
  <h1>Katalog Toko</h1>
  <div class="produk"><h3 class="nama">Laptop Lenovo IdeaPad</h3><span class="harga">Rp7.800.000</span></div>
  <div class="produk"><h3 class="nama">Mouse Wireless</h3><span class="harga">Rp125.000</span></div>
  <div class="produk"><h3 class="nama">Keyboard Slim</h3><span class="harga">Rp275.000</span></div>
  <div class="produk"><h3 class="nama">Monitor 27 inch</h3><span class="harga">Rp3.200.000</span></div>
  <div class="produk"><h3 class="nama">Headset Gaming</h3><span class="harga">Rp550.000</span></div>
  <div class="produk"><h3 class="nama">Docking Station</h3><span class="harga">Rp1.100.000</span></div>
</body>
</html>
"""


def harga_ke_angka(teks):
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


def simpan_csv(hasil):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["nama", "harga"])
        writer.writeheader()
        writer.writerows(hasil)


# ============================================================
print("=== 1. Menyiapkan HTML lokal ===")
FILE_HTML.write_text(HTML_CONTOH, encoding="utf-8")
print("HTML lokal :", FILE_HTML)

parser_arg = argparse.ArgumentParser(description="Scraping HTML lokal dengan BeautifulSoup (opsional).")
parser_arg.add_argument("--url", help="URL halaman yang ingin di-scraping (opsional, butuh bs4 + internet).")
args = parser_arg.parse_args()
print("Mode       :", "URL eksternal" if args.url else "HTML lokal (default)")

# ============================================================
try:
    from bs4 import BeautifulSoup
    ADA_BS4 = True
except ImportError:
    BeautifulSoup = None
    ADA_BS4 = False

print("bs4 terpasang:", ADA_BS4)
print()

if not ADA_BS4:
    print("[!] BeautifulSoup (bs4) belum terpasang.")
    print("    Install dengan: pip install beautifulsoup4")
    print("    (opsional: pip install requests untuk mengambil halaman via HTTP)")
    print("    Sekarang memakai fallback parser html.parser dari standard library.\n")

# ============================================================
if ADA_BS4:
    # ---------- Jalur BeautifulSoup ----------
    if args.url:
        print("=== 2. Mengambil halaman dari URL ===")
        try:
            req = Request(args.url, headers={"User-Agent": "Mozilla/5.0 (belajar-scraping)"})
            with urlopen(req, timeout=10) as resp:
                html = resp.read().decode("utf-8", errors="ignore")
            print("Berhasil mengambil:", args.url)
        except Exception as e:
            print(f"Gagal mengambil URL ({type(e).__name__}: {e})")
            print("Fallback ke HTML lokal.")
            html = FILE_HTML.read_text(encoding="utf-8")
    else:
        html = FILE_HTML.read_text(encoding="utf-8")

    print("\n=== 3. Parsing dengan BeautifulSoup ===")
    soup = BeautifulSoup(html, "html.parser")
    hasil = []
    for blok in soup.select("div.produk"):
        nama_el = blok.select_one("h3.nama")
        harga_el = blok.select_one("span.harga")
        nama = nama_el.get_text(strip=True) if nama_el else "(tanpa nama)"
        harga_teks = harga_el.get_text(strip=True) if harga_el else "Rp0"
        hasil.append({"nama": nama, "harga": harga_ke_angka(harga_teks)})
    metode = "BeautifulSoup"

else:
    # ---------- Fallback stdlib ----------
    class ParserSederhana(HTMLParser):
        def __init__(self):
            super().__init__()
            self.hasil = []
            self._di_produk = False
            self._aktif = None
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
                self._data[self._aktif[0]] = " ".join("".join(self._buf).split())
                self._aktif = None
                self._buf = []
            if tag == "div" and self._di_produk:
                if self._data:
                    self.hasil.append(self._data)
                self._di_produk = False
                self._data = {}

    html = FILE_HTML.read_text(encoding="utf-8")
    print("=== 2. Parsing dengan fallback html.parser ===")
    parser = ParserSederhana()
    parser.feed(html)
    hasil = [
        {"nama": item.get("nama", "(tanpa nama)"), "harga": harga_ke_angka(item.get("harga", "Rp0"))}
        for item in parser.hasil
    ]
    metode = "html.parser (fallback)"

# ============================================================
print(f"\nMetode     : {metode}")
print(f"Jumlah item: {len(hasil)}")
cetak_tabel(
    "",
    ["No", "Nama Produk", "Harga"],
    [[i, p["nama"], f"Rp{p['harga']:,}"] for i, p in enumerate(hasil, start=1)],
)

simpan_csv(hasil)
print("\nCSV disimpan:", FILE_CSV)

if hasil:
    total = sum(p["harga"] for p in hasil)
    print(f"Total harga semua produk: Rp{total:,}")
    print(f"Rata-rata harga         : Rp{total / len(hasil):,.0f}")

print("\nCatatan etika: cek robots.txt, patuhi ToS, beri jeda antar request,")
print("dan gunakan API resmi bila tersedia.")
print("\nSelesai.")
