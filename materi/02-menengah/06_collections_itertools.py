"""
MODUL 02 - MENENGAH PYTHON
File 06: collections dan itertools

Tujuan:
1. Memakai Counter, defaultdict, deque, namedtuple, ChainMap, OrderedDict.
2. Memakai groupby, tee, islice, accumulate, zip_longest.
3. Mengetahui kapan memilih struktur data yang tepat.

Cara menjalankan:
    python 06_collections_itertools.py
"""
from __future__ import annotations

import operator
from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple
from itertools import accumulate, chain, combinations, groupby, islice, product, tee, zip_longest

# ============================================================
print("=== Counter ===")

teks = "apel jeruk apel mangga apel jeruk"
kata = Counter(teks.split())
print("counter        :", kata)
print("paling umum    :", kata.most_common(2))
print("jumlah 'apel'  :", kata["apel"])
print("kata tak ada   :", kata["durian"], "(tidak error)")
kata.update(["mangga", "durian"])
print("setelah update :", kata)

keranjang_a = Counter(["apel", "apel", "jeruk"])
keranjang_b = Counter(["apel", "mangga"])
print("a + b          :", keranjang_a + keranjang_b)
print("a - b          :", keranjang_a - keranjang_b)

# ============================================================
print("\n=== defaultdict ===")

data = [("fruit", "apel"), ("veg", "wortel"), ("fruit", "jeruk"), ("drink", "teh")]
kelompok = defaultdict(list)
for kategori, nama in data:
    kelompok[kategori].append(nama)
print("grouping:", dict(kelompok))

hitung = defaultdict(int)
for huruf in "mississippi":
    hitung[huruf] += 1
print("hitung  :", dict(hitung))
print("catatan : mengakses kunci baru otomatis membuat nilai default.")

# ============================================================
print("\n=== deque ===")

riwayat = deque(maxlen=3)
for i in range(1, 6):
    riwayat.append(i)
print("maxlen=3 :", list(riwayat), "(yang lama otomatis keluar)")

antrean = deque(["budi", "sari", "andi"])
antrean.appendleft("rina")
antrean.append("tono")
print("antrean  :", list(antrean))
print("popleft  :", antrean.popleft(), "| pop:", antrean.pop())
antrean.rotate(1)
print("rotate(1):", list(antrean))

print("sliding window rata-rata 3 data:")
jendela = deque(maxlen=3)
for n in [1, 2, 3, 4, 5, 6]:
    jendela.append(n)
    if len(jendela) == 3:
        print("  jendela:", tuple(jendela), "rata-rata:", sum(jendela) / 3)

# ============================================================
print("\n=== namedtuple ===")

Pegawai = namedtuple("Pegawai", ["nama", "jabatan", "gaji"], defaults=[0])
p = Pegawai("Budi", "Programmer", 12_000_000)
q = Pegawai("Sari", "Desainer")
print("pegawai :", p)
print("akses   :", p.nama, "|", p.jabatan, "|", p.gaji)
print("default :", q.gaji)
print("_asdict :", p._asdict())
print("_replace:", p._replace(gaji=13_000_000))
print("unpack  :", *p)

# ============================================================
print("\n=== ChainMap ===")

default = {"tema": "terang", "bahasa": "id", "font": 12}
pengguna = {"tema": "gelap"}
gabungan = ChainMap(pengguna, default)
print("tema    :", gabungan["tema"], "(dari pengguna)")
print("bahasa  :", gabungan["bahasa"], "(dari default)")
print("maps    :", [dict(m) for m in gabungan.maps])

baru = gabungan.new_child({"font": 14})
print("child   :", baru["font"], "| parent tetap:", gabungan["font"])

# ============================================================
print("\n=== OrderedDict ===")

od = OrderedDict([("a", 1), ("b", 2), ("c", 3)])
od.move_to_end("a")
print("move_to_end('a')   :", list(od.items()))
od.move_to_end("c", last=False)
print("pindah ke depan    :", list(od.items()))
print("popitem(last=False):", od.popitem(last=False))
print("catatan: dict biasa sudah menjaga urutan sejak Python 3.7;")
print("         OrderedDict berguna untuk move_to_end/popitem berurutan.")

# ============================================================
print("\n=== itertools.groupby ===")

transaksi = [
    ("Jakarta", 100),
    ("Jakarta", 250),
    ("Bandung", 80),
    ("Bandung", 120),
    ("Jakarta", 90),
]
transaksi.sort(key=lambda x: x[0])      # groupby butuh data terurut
for kota, grup in groupby(transaksi, key=lambda x: x[0]):
    daftar = list(grup)
    total = sum(nilai for _, nilai in daftar)
    print(f"  {kota:<8} {len(daftar)} transaksi, total {total}")

# ============================================================
print("\n=== tee ===")

sumber_data = (x * x for x in range(6))
salinan_1, salinan_2 = tee(sumber_data, 2)
print("salinan 1:", list(islice(salinan_1, 3)))
print("salinan 2:", list(salinan_2))

# ============================================================
print("\n=== islice, accumulate, zip_longest ===")

print("islice     :", list(islice(chain(range(10), range(100, 105)), 2, 7)))

penjualan = [100, 250, 80, 320]
print("accumulate :", list(accumulate(penjualan)))
print("kali       :", list(accumulate([1, 2, 3, 4], operator.mul)))
print("initial=0  :", list(accumulate(penjualan, initial=0)))

nama = ["budi", "sari", "andi"]
nilai = [80, 95]
print("zip biasa  :", list(zip(nama, nilai)))
print("zip_longest:", list(zip_longest(nama, nilai, fillvalue="-")))

# ============================================================
print("\n=== kombinasi dan produk ===")

print("kombinasi 2 dari 3:", list(combinations("ABC", 2)))
print("produk 2x2        :", list(product([1, 2], ["x", "y"])))

# ============================================================
print("\nRingkasan: pilih struktur data sesuai operasi yang sering dilakukan.")
print("Counter untuk hitung, defaultdict untuk grouping, deque untuk antrean/jendela,")
print("namedtuple untuk record ringan, ChainMap untuk konfigurasi berlapis.")
