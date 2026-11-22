"""
MODUL 05 - CYBER SECURITY
File 10: Steganografi LSB pada Gambar PPM (P6)

Tujuan:
1. Membuat gambar bitmap PPM (P6) secara manual tanpa library PIL.
2. Menyisipkan pesan teks ke bit terendah (LSB) setiap byte piksel.
3. Mengekstrak kembali pesan dan memverifikasi hasilnya identik.
4. Mengukur besar perubahan yang terjadi (selisih nilai & PSNR).
5. Menunjukkan bukti bahwa LSB hancur oleh pemrosesan lossy.

Peringatan:
Materi ini untuk EDUKASI. Steganografi bisa disalahgunakan untuk menyembunyikan
malware atau data curian. Gunakan hanya pada file/gambar milik sendiri atau
yang Anda punya izin tertulis. Menyembunyikan data di sistem orang lain tanpa
izin adalah tindakan ilegal.

Cara menjalankan:
    python 10_steganografi_lsb.py
"""

import json
import math
import os
import struct

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "_output")

LEBAR = 96
TINGGI = 48
PENANDA = b"LSB1"          # 4 byte penanda bahwa gambar berisi pesan
PESAN = (
    "Rahasia: kopi dulu, baru kode. "
    "Pesan ini disembunyikan di bit terendah piksel."
)


# ============================================================
print("PERINGATAN: materi edukasi. Gunakan hanya pada gambar milik sendiri")
print("atau yang Anda punya izin tertulis.\n")


# ============================================================
print("=== 1. Membuat gambar PPM (P6) manual ===")
print("Format PPM P6 = header teks + data piksel RGB mentah, tanpa kompresi.")
print("Header: 'P6', lebar, tinggi, nilai maksimum (255), lalu byte piksel.")


def buat_piksel(lebar, tinggi):
    """Membuat data piksel gradasi RGB yang halus (deterministik)."""
    piksel = bytearray()
    for y in range(tinggi):
        for x in range(lebar):
            r = (x * 255) // max(lebar - 1, 1)
            g = (y * 255) // max(tinggi - 1, 1)
            b = ((x + y) * 255) // max(lebar + tinggi - 2, 1)
            piksel.extend((r, g, b))
    return piksel


def tulis_ppm(path, lebar, tinggi, piksel):
    """Menulis file PPM P6."""
    header = f"P6\n{lebar} {tinggi}\n255\n".encode("ascii")
    with open(path, "wb") as f:
        f.write(header)
        f.write(bytes(piksel))


def baca_ppm(path):
    """Membaca PPM P6 sederhana: mengembalikan (lebar, tinggi, bytearray piksel)."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:2] != b"P6":
        raise ValueError("Bukan file PPM P6")

    idx = 2
    nilai = []
    while len(nilai) < 3:
        while idx < len(data) and data[idx:idx + 1].isspace():
            idx += 1
        if data[idx:idx + 1] == b"#":  # komentar pada header
            while idx < len(data) and data[idx:idx + 1] not in (b"\n", b"\r"):
                idx += 1
            continue
        mulai = idx
        while idx < len(data) and not data[idx:idx + 1].isspace():
            idx += 1
        nilai.append(int(data[mulai:idx]))

    idx += 1  # lewati satu whitespace setelah nilai maksimum
    lebar, tinggi, maks = nilai
    if maks != 255:
        raise ValueError("Hanya mendukung nilai maksimum 255")
    jumlah_byte = lebar * tinggi * 3
    piksel = bytearray(data[idx:idx + jumlah_byte])
    if len(piksel) != jumlah_byte:
        raise ValueError("Data piksel tidak lengkap")
    return lebar, tinggi, piksel


piksel_asli = buat_piksel(LEBAR, TINGGI)
PATH_ASLI = os.path.join(OUTPUT_DIR, "10_gambar_asli.ppm")
PATH_STEGO = os.path.join(OUTPUT_DIR, "10_gambar_stego.ppm")

os.makedirs(OUTPUT_DIR, exist_ok=True)
tulis_ppm(PATH_ASLI, LEBAR, TINGGI, piksel_asli)

print(f"Dimensi       : {LEBAR} x {TINGGI} piksel")
print(f"Total byte    : {LEBAR * TINGGI * 3:,} (3 byte per piksel: R, G, B)")
print(f"File asli     : {PATH_ASLI}")


# ============================================================
print("\n=== 2. Menyisipkan pesan ke bit LSB ===")
print("Setiap byte punya 8 bit. LSB = bit paling kanan (nilai 1).")
print("Mengubah LSB hanya menggeser warna maksimal 1 dari 255 -> tak terlihat.")


def sisipkan_lsb(piksel, pesan: bytes):
    """Menyisipkan penanda + panjang + pesan ke LSB piksel (in-place)."""
    paket = PENANDA + struct.pack(">I", len(pesan)) + pesan
    bit_dibutuhkan = len(paket) * 8
    if bit_dibutuhkan > len(piksel):
        raise ValueError(
            f"Kapasitas kurang: butuh {bit_dibutuhkan} bit, "
            f"tersedia {len(piksel)} bit"
        )

    for i, byte in enumerate(paket):
        for urutan in range(8):
            bit = (byte >> (7 - urutan)) & 1
            posisi = i * 8 + urutan
            piksel[posisi] = (piksel[posisi] & 0xFE) | bit
    return bit_dibutuhkan


def ekstrak_lsb(piksel):
    """Membaca bit LSB lalu merekonstruksi penanda, panjang, dan pesan."""

    def baca_byte(posisi_byte):
        nilai = 0
        for urutan in range(8):
            nilai = (nilai << 1) | (piksel[posisi_byte * 8 + urutan] & 1)
        return nilai

    if len(piksel) < 8 * 8:
        raise ValueError("Gambar terlalu kecil untuk memuat header")

    penanda = bytes(baca_byte(i) for i in range(4))
    if penanda != PENANDA:
        raise ValueError("Penanda tidak ditemukan: gambar tidak berisi pesan")

    panjang = int.from_bytes(bytes(baca_byte(4 + i) for i in range(4)), "big")
    if 8 * (8 + panjang) > len(piksel):
        raise ValueError("Panjang pesan tidak masuk akal / data rusak")

    isi = bytes(baca_byte(8 + i) for i in range(panjang))
    return penanda, panjang, isi


pesan_bytes = PESAN.encode("utf-8")
piksel_stego = bytearray(piksel_asli)

bit_dipakai = sisipkan_lsb(piksel_stego, pesan_bytes)
tulis_ppm(PATH_STEGO, LEBAR, TINGGI, piksel_stego)

kapasitas_byte = (LEBAR * TINGGI * 3) // 8
print(f"Panjang pesan : {len(pesan_bytes)} byte")
print(f"Kapasitas     : {kapasitas_byte} byte (sekitar {kapasitas_byte} karakter ASCII)")
print(f"Bit dipakai   : {bit_dipakai} dari {LEBAR * TINGGI * 3} bit")
print(f"File stego    : {PATH_STEGO}")
print(f"Ukuran file   : asli {os.path.getsize(PATH_ASLI)} byte, "
      f"stego {os.path.getsize(PATH_STEGO)} byte (identik)")


# ============================================================
print("\n=== 3. Mengekstrak kembali pesan dari file stego ===")

lebar_baca, tinggi_baca, piksel_baca = baca_ppm(PATH_STEGO)
penanda, panjang, pesan_kembali = ekstrak_lsb(piksel_baca)
teks_kembali = pesan_kembali.decode("utf-8")

print(f"Penanda       : {penanda.decode('ascii')}")
print(f"Panjang       : {panjang} byte")
print(f"Pesan dibaca  : \"{teks_kembali}\"")
print(f"Identik?      : {teks_kembali == PESAN}")

if teks_kembali != PESAN:
    raise SystemExit("VERIFIKASI GAGAL: pesan tidak sama")


# ============================================================
print("\n=== 4. Mengukur seberapa tak terlihat perubahannya ===")

selisih = [abs(a - b) for a, b in zip(piksel_asli, piksel_stego)]
jumlah_berubah = sum(1 for s in selisih if s != 0)
selisih_maks = max(selisih)
mse = sum(s * s for s in selisih) / len(selisih)
psnr = float("inf") if mse == 0 else 10 * math.log10((255 ** 2) / mse)
persen = jumlah_berubah / len(selisih) * 100

print(f"Byte berubah  : {jumlah_berubah:,} dari {len(selisih):,} ({persen:.2f}%)")
print(f"Selisih maks  : {selisih_maks} (dari skala 0-255)")
print(f"MSE           : {mse:.6f}")
print(f"PSNR          : {psnr if psnr == float('inf') else f'{psnr:.2f} dB'}"
      " (di atas 40 dB umumnya tak terlihat mata)")


# ============================================================
print("\n=== 5. Bukti LSB rapuh terhadap pemrosesan lossy ===")
print("Simulasi: gambar 'dikompresi/diperkecil' sehingga nilai piksel dibulatkan")
print("ke kelipatan 4. Bit terendah ikut hilang.\n")

piksel_rusak = bytearray((b & 0xFC) for b in piksel_stego)
try:
    ekstrak_lsb(piksel_rusak)
    print("Pesan masih terbaca (tidak diharapkan).")
except ValueError as err:
    print(f"Ekstraksi gagal seperti yang diharapkan: {err}")
    print("Kesimpulan: LSB hanya bertahan pada format lossless (PPM/PNG/BMP).")


# ============================================================
print("\n=== 6. Menyimpan ringkasan ===")

ringkasan = {
    "gambar": {
        "lebar": LEBAR,
        "tinggi": TINGGI,
        "total_byte_piksel": LEBAR * TINGGI * 3,
        "file_asli": os.path.basename(PATH_ASLI),
        "file_stego": os.path.basename(PATH_STEGO),
    },
    "pesan": {
        "panjang_byte": len(pesan_bytes),
        "kapasitas_byte": kapasitas_byte,
        "identik_setelah_ekstraksi": True,
    },
    "kualitas": {
        "byte_berubah": jumlah_berubah,
        "persen_berubah": round(persen, 4),
        "selisih_maks": selisih_maks,
        "psnr_db": None if psnr == float("inf") else round(psnr, 2),
    },
    "keterbatasan": [
        "Kapasitas hanya 1 bit per byte piksel (~1/8 ukuran data gambar).",
        "Hancur oleh kompresi lossy (JPEG), resize, atau filter.",
        "Tidak tahan analisis statistik lanjutan (chi-square, RS analysis).",
        "Penanda yang mudah ditebak membuat pesan mudah ditemukan.",
        "Bukan pengganti enkripsi: pesan tetap harus dienkripsi.",
    ],
}

PATH_RINGKASAN = os.path.join(OUTPUT_DIR, "10_ringkasan_steganografi.json")
with open(PATH_RINGKASAN, "w", encoding="utf-8") as f:
    json.dump(ringkasan, f, indent=2, ensure_ascii=False)

print(f"Ringkasan disimpan: {PATH_RINGKASAN}")

print()
print("KETERBATASAN UTAMA:")
for poin in ringkasan["keterbatasan"]:
    print("  - " + poin)

print()
print("RINGKASAN PRAKTIK AMAN:")
print("  - Steganografi bukan enkripsi. Enkripsi dulu, baru sisipkan.")
print("  - Untuk keperluan sah, gunakan watermark/tanda tangan digital.")
print("  - Deteksi stego: analisis chi-square, LSB plane, dan metadata.")
print("  - Jangan pernah menerima file dari sumber tak dikenal begitu saja.")
