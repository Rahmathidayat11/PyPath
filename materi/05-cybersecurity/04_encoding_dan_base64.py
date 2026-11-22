"""
MODUL 05 - CYBER SECURITY
File 04: Encoding vs Encryption (base64, hex, URL encoding, rot13, JWT)

Tujuan:
1. Membedakan encoding (mengubah format, TANPA kunci) dan enkripsi
   (mengunci isi, butuh kunci).
2. Melakukan encode/decode base64, base64 urlsafe, dan hex.
3. Melakukan URL encoding/decoding dengan urllib.parse.
4. Menerapkan rot13 sebagai contoh encoding substitusi huruf.
5. Mendeteksi apakah sebuah string kemungkinan base64.
6. Membaca header dan payload JWT tanpa memverifikasi signature, sekaligus
   menunjukkan kenapa verifikasi signature WAJIB dilakukan server.

Peringatan:
Materi ini untuk EDUKASI. Jangan pernah memakai encoding untuk "menyembunyikan"
rahasia: siapa pun bisa membaliknya tanpa kunci. Gunakan hanya pada sistem
milik sendiri atau yang Anda punya izin tertulis.

Cara menjalankan:
    python 04_encoding_dan_base64.py
"""

import base64
import binascii
import codecs
import hashlib
import hmac
import json
import os
import re
from urllib.parse import quote, quote_plus, unquote, unquote_plus

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")

catatan = []


def tulis(teks: str = "") -> None:
    """Cetak ke layar sekaligus catat ke daftar untuk file output."""
    print(teks)
    catatan.append(teks)


# ============================================================
tulis("=== 1. Encoding bukan enkripsi ===")
tulis("Encoding  : mengubah bentuk data agar aman dikirim/disimpan (tanpa kunci).")
tulis("Encryption: menyembunyikan isi data dengan kunci; tanpa kunci tidak terbaca.")
tulis("")
tulis("base64, hex, URL encoding, dan rot13 SEMUANYA bisa dibalik tanpa kunci.")
tulis("Jadi base64 TIDAK mengamankan password, token, atau data sensitif.")


# ============================================================
tulis("\n=== 2. Base64 ===")
tulis("Base64 memetakan 3 byte (24 bit) menjadi 4 karakter dari 64 simbol.")
tulis("Hasilnya selalu ~33% lebih panjang dari data asli.")

teks = "Rahasia negara: kopi pagi jam 7"
data = teks.encode("utf-8")

b64 = base64.b64encode(data).decode()
b64_kembali = base64.b64decode(b64).decode("utf-8")

tulis(f"Teks asli     : {teks}")
tulis(f"Base64 encode : {b64}")
tulis(f"Base64 decode : {b64_kembali}")
tulis(f"Panjang       : {len(data)} byte -> {len(b64)} karakter ({(len(b64) / len(data) - 1) * 100:.0f}% lebih panjang)")

# Varian urlsafe dipakai pada URL dan JWT: '+' -> '-', '/' -> '_'
b64_url = base64.urlsafe_b64encode(b"data?user=admin&role=user").decode()
tulis(f"URL-safe b64  : {b64_url}")
tulis("Varian urlsafe mengganti '+' menjadi '-' dan '/' menjadi '_' agar aman")
tulis("ditempatkan di URL maupun query string.")


# ============================================================
tulis("\n=== 3. Hex (basis 16) ===")
tulis("Setiap byte menjadi dua karakter 0-9a-f. Populer untuk hash, dump, dan")
tulis("debugging karena mudah dibaca manusia.")

hex_teks = data.hex()
tulis(f"Hex encode : {hex_teks}")
tulis(f"Hex decode : {bytes.fromhex(hex_teks).decode('utf-8')}")
tulis(f"Ukuran     : 1 byte -> 2 karakter hex (100% lebih panjang)")


# ============================================================
tulis("\n=== 4. URL encoding (percent-encoding) ===")
tulis("Karakter yang tidak aman di URL diganti '%' + kode hex-nya.")

query = "cari=keamanan siber&kota=Jakarta&catatan=100% aman"
tulis(f"Teks asli   : {query}")
tulis(f"quote       : {quote(query, safe='')}")
tulis(f"quote_plus  : {quote_plus(query)}")
tulis(f"unquote     : {unquote(quote(query, safe=''))}")
tulis("quote() memakai %20 untuk spasi, quote_plus() memakai '+'")


# ============================================================
tulis("\n=== 5. rot13 ===")
tulis("rot13 = Caesar dengan geser 13. Encode dan decode memakai fungsi sama.")
tulis("Sering dipakai untuk menyamarkan spoiler, bukan untuk keamanan.")

pesan_rot = "Password admin ada di lemari"
rot13 = codecs.encode(pesan_rot, "rot13")
tulis(f"Asli   : {pesan_rot}")
tulis(f"rot13  : {rot13}")
tulis(f"Kembali: {codecs.encode(rot13, 'rot13')}")


# ============================================================
tulis("\n=== 6. Deteksi string base64 ===")
tulis("Ciri base64: panjang minimal 8 dan kelipatan 4, hanya A-Z a-z 0-9 + / =,")
tulis("dan hasil decode-nya sebagian besar berupa teks yang bisa dibaca.")


def tampak_base64(teks: str) -> bool:
    """Menebak apakah string kemungkinan base64 yang valid dan bermakna."""
    if len(teks) < 8 or len(teks) % 4 != 0:
        return False
    if not re.fullmatch(r"[A-Za-z0-9+/]+={0,2}", teks):
        return False
    try:
        mentah = base64.b64decode(teks, validate=True)
    except (binascii.Error, ValueError):
        return False
    if not mentah:
        return False
    bisa_dibaca = sum(32 <= b < 127 or b in (9, 10, 13) for b in mentah)
    return bisa_dibaca / len(mentah) > 0.85


contoh_deteksi = [
    b64,
    "SGVsbG8gZHVuaWE=",
    "password",
    "Ini kalimat biasa dengan spasi",
    "QUJD",
    hex_teks,
    "abc123def",
]

tulis(f"{'String':<44}{'Panjang':<9}{'Terdeteksi base64?'}")
tulis("-" * 72)
for s in contoh_deteksi:
    tampil = s if len(s) <= 42 else s[:39] + "..."
    tulis(f"{tampil:<44}{len(s):<9}{'YA' if tampak_base64(s) else 'tidak'}")

tulis("")
tulis("'password' lolos sebagai kelipatan 4 dan karakter valid, tetapi hasil")
tulis("decode-nya byte acak sehingga ditolak oleh uji keterbacaan.")
tulis("Deteksi seperti ini hanya heuristik: selalu konfirmasi hasil decode.")


# ============================================================
tulis("\n=== 7. Membaca payload JWT (tanpa verifikasi signature) ===")
tulis("JWT = header.payload.signature, masing-masing base64url.")
tulis("Ingat: bagian header dan payload hanya di-encode, bukan dienkripsi.")
tulis("Siapa pun bisa membacanya. Signature hanya membuktikan keaslian.")

RAHASIA_DEMO = b"rahasia-demo-modul05"


def b64url_encode(data: bytes) -> str:
    """Base64url tanpa padding, sesuai spesifikasi JWT."""
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def b64url_decode(segmen: str) -> bytes:
    """Base64url decode dengan penambahan padding otomatis."""
    padding = "=" * (-len(segmen) % 4)
    return base64.urlsafe_b64decode(segmen + padding)


def buat_jwt(header: dict, payload: dict, rahasia: bytes) -> str:
    """Membuat JWT HS256 untuk keperluan demo."""
    head = b64url_encode(json.dumps(header, separators=(",", ":")).encode())
    body = b64url_encode(json.dumps(payload, separators=(",", ":")).encode())
    pesan = f"{head}.{body}".encode()
    tanda = hmac.new(rahasia, pesan, hashlib.sha256).digest()
    return f"{head}.{body}.{b64url_encode(tanda)}"


def baca_jwt(token: str) -> tuple[dict, dict, str]:
    """Membaca header & payload TANPA memeriksa signature."""
    bagian = token.split(".")
    if len(bagian) != 3:
        raise ValueError("JWT harus terdiri dari 3 bagian dipisah titik")
    header = json.loads(b64url_decode(bagian[0]))
    payload = json.loads(b64url_decode(bagian[1]))
    return header, payload, bagian[2]


def verifikasi_jwt(token: str, rahasia: bytes) -> bool:
    """Memeriksa signature HS256 (dilakukan server, bukan sekadar decode)."""
    bagian = token.split(".")
    if len(bagian) != 3:
        return False
    pesan = f"{bagian[0]}.{bagian[1]}".encode()
    tanda_harap = hmac.new(rahasia, pesan, hashlib.sha256).digest()
    return hmac.compare_digest(tanda_harap, b64url_decode(bagian[2]))


header_demo = {"alg": "HS256", "typ": "JWT"}
payload_demo = {
    "sub": "1234567890",
    "name": "Budi Santoso",
    "role": "user",
    "iat": 1735689600,
    "exp": 1735776000,
}

token = buat_jwt(header_demo, payload_demo, RAHASIA_DEMO)
tulis(f"Token: {token}")

header, payload, signature = baca_jwt(token)
tulis("")
tulis("Header (hasil decode):")
tulis(json.dumps(header, indent=2))
tulis("Payload (hasil decode):")
tulis(json.dumps(payload, indent=2))
tulis(f"Signature (base64url, {len(signature)} karakter): {signature[:24]}...")

tulis("")
tulis("Informasi yang bocor dari payload:")
tulis(f"  - identitas user : {payload['sub']} ({payload['name']})")
tulis(f"  - hak akses      : {payload['role']}")
tulis(f"  - waktu terbit   : {payload['iat']} (epoch detik)")
tulis(f"  - waktu kedaluwarsa: {payload['exp']} (epoch detik)")
tulis("")
tulis("Karena isi token terbaca, JANGAN pernah menaruh password, nomor kartu,")
tulis("atau data pribadi sensitif di payload JWT.")


# ============================================================
tulis("\n=== 8. Kenapa signature wajib diverifikasi ===")
tulis("Penyerang bisa mengubah payload (misal role menjadi admin), tetapi")
tulis("tidak bisa membuat signature baru tanpa kunci rahasia server.")

payload_palsu = dict(payload_demo)
payload_palsu["role"] = "admin"

head_palsu = b64url_encode(json.dumps(header_demo, separators=(",", ":")).encode())
body_palsu = b64url_encode(json.dumps(payload_palsu, separators=(",", ":")).encode())
token_palsu = f"{head_palsu}.{body_palsu}.{signature}"

_, payload_terbaca, _ = baca_jwt(token_palsu)
tulis(f"Token asli valid        : {verifikasi_jwt(token, RAHASIA_DEMO)}")
tulis(f"Role pada token palsu   : {payload_terbaca['role']}")
tulis(f"Token palsu valid       : {verifikasi_jwt(token_palsu, RAHASIA_DEMO)}")
tulis("")
tulis("Decode saja akan 'percaya' role=admin. Verifikasi signature menolaknya.")
tulis("Selain signature, server juga harus memeriksa klaim exp (kedaluwarsa),")
tulis("iss (penerbit), dan aud (audiens) agar token tidak bisa dipakai ulang.")


# ============================================================
tulis("\n=== 9. Ringkasan ===")
tulis("  - Encoding = format, bukan keamanan; selalu bisa dibalik tanpa kunci.")
tulis("  - base64 +33%, hex +100%, URL encoding untuk karakter khusus.")
tulis("  - rot13 hanya mainan; jangan pernah dipakai untuk melindungi data.")
tulis("  - Deteksi base64 bersifat heuristik, selalu cek hasil decode.")
tulis("  - JWT payload bisa dibaca siapa pun: jangan simpan data sensitif.")
tulis("  - Verifikasi signature dan klaim exp/iss/aud di sisi server.")


# ============================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)
path_output = os.path.join(OUTPUT_DIR, "04_hasil_encoding.txt")
with open(path_output, "w", encoding="utf-8") as berkas:
    berkas.write("\n".join(catatan) + "\n")

path_jwt = os.path.join(OUTPUT_DIR, "04_contoh_jwt.txt")
with open(path_jwt, "w", encoding="utf-8") as berkas:
    berkas.write(token + "\n")

print()
print("Catatan lengkap disimpan di:")
print(" ", path_output)
print("Contoh token JWT disimpan di:")
print(" ", path_jwt)
