"""
MODUL 03 - BACKEND PYTHON
File 05: Autentikasi & Token Bergaya JWT (tanpa library eksternal)

Tujuan:
1. Menyimpan password dengan hashing pbkdf2_hmac + salt acak (bukan plaintext).
2. Membuat token bertanda tangan (header.payload.signature) memakai hmac SHA256.
3. Memverifikasi token, mengecek kedaluwarsa, dan memakai decorator login_required.
4. Mensimulasikan alur login lalu akses endpoint yang dilindungi.

Cara menjalankan:
    python 05_auth_jwt.py

CATATAN EDUKASI:
Ini BUKAN implementasi JWT untuk produksi. Untuk produksi pakai library teruji
(contoh: PyJWT), algoritma yang disarankan, rotasi kunci, HTTPS, dan penyimpanan
secret di environment variable / secret manager.
"""

import base64
import functools
import hashlib
import hmac
import json
import secrets
import time

ITERASI_PBKDF2 = 120_000
PANJANG_SALT = 16
SECRET = "rahasia-demo-latihan-jangan-dipakai-di-produksi"


# ============================================================
# Password hashing
# ============================================================
def buat_hash_password(password):
    """Hasilkan catatan hash berisi algoritma, jumlah iterasi, salt, dan hasil turunan."""
    salt = secrets.token_bytes(PANJANG_SALT)
    turunan = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERASI_PBKDF2)
    return {
        "algoritma": "pbkdf2_sha256",
        "iterasi": ITERASI_PBKDF2,
        "salt": base64.b64encode(salt).decode("ascii"),
        "hash": base64.b64encode(turunan).decode("ascii"),
    }


def verifikasi_password(password, catatan):
    """Bandingkan password dengan hash tersimpan memakai perbandingan waktu-konstan."""
    if catatan.get("algoritma") != "pbkdf2_sha256":
        return False
    try:
        salt = base64.b64decode(catatan["salt"])
        harapan = base64.b64decode(catatan["hash"])
        iterasi = int(catatan["iterasi"])
    except (KeyError, ValueError, TypeError):
        return False
    hitung = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterasi)
    return hmac.compare_digest(hitung, harapan)


# ============================================================
# Token bergaya JWT
# ============================================================
class KesalahanToken(Exception):
    """Induk kesalahan token."""


class TokenTidakValid(KesalahanToken):
    pass


class TokenKedaluwarsa(KesalahanToken):
    pass


def _b64_url_encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64_url_decode(teks):
    padding = "=" * (-len(teks) % 4)
    return base64.urlsafe_b64decode(teks + padding)


def _json_ringkas(objek):
    return json.dumps(objek, separators=(",", ":"), sort_keys=True).encode("utf-8")


def buat_token(klaim, secret, berlaku_detik=900):
    """Buat token header.payload.signature.

    klaim: dict data pengguna (mis. sub, nama, peran).
    Token otomatis diberi iat (dibuat) dan exp (kedaluwarsa).
    """
    sekarang = int(time.time())
    header = {"alg": "HS256", "typ": "JWT"}
    isi = dict(klaim)
    isi.update({"iat": sekarang, "exp": sekarang + int(berlaku_detik)})

    segmen = [_b64_url_encode(_json_ringkas(header)), _b64_url_encode(_json_ringkas(isi))]
    materi = ".".join(segmen).encode("ascii")
    tanda_tangan = hmac.new(secret.encode("utf-8"), materi, hashlib.sha256).digest()
    segmen.append(_b64_url_encode(tanda_tangan))
    return ".".join(segmen)


def intip_token(token):
    """Baca header dan payload TANPA memverifikasi tanda tangan (hanya untuk belajar)."""
    bagian = token.split(".")
    if len(bagian) != 3:
        raise TokenTidakValid("format token harus header.payload.signature")
    try:
        header = json.loads(_b64_url_decode(bagian[0]))
        payload = json.loads(_b64_url_decode(bagian[1]))
    except Exception:
        raise TokenTidakValid("header atau payload tidak bisa dibaca")
    return header, payload


def verifikasi_token(token, secret):
    """Kembalikan klaim bila token sah dan belum kedaluwarsa, selain itu lempar kesalahan."""
    bagian = token.split(".")
    if len(bagian) != 3:
        raise TokenTidakValid("format token harus header.payload.signature")
    header_b64, payload_b64, signature_b64 = bagian

    try:
        header = json.loads(_b64_url_decode(header_b64))
    except Exception:
        raise TokenTidakValid("header tidak bisa dibaca")
    if header.get("alg") != "HS256":
        raise TokenTidakValid("algoritma token tidak didukung")

    materi = f"{header_b64}.{payload_b64}".encode("ascii")
    diharapkan = hmac.new(secret.encode("utf-8"), materi, hashlib.sha256).digest()
    try:
        diterima = _b64_url_decode(signature_b64)
    except Exception:
        raise TokenTidakValid("signature tidak bisa dibaca")
    if not hmac.compare_digest(diharapkan, diterima):
        raise TokenTidakValid("signature tidak cocok (token mungkin diubah)")

    try:
        klaim = json.loads(_b64_url_decode(payload_b64))
    except Exception:
        raise TokenTidakValid("payload tidak bisa dibaca")

    exp = klaim.get("exp")
    if not isinstance(exp, int):
        raise TokenTidakValid("klaim 'exp' wajib ada dan berupa angka")
    if time.time() > exp:
        raise TokenKedaluwarsa(f"token kedaluwarsa pada {time.strftime('%H:%M:%S', time.localtime(exp))}")
    return klaim


def ubah_payload_tanpa_signature(token, perubahan):
    """Utilitas demo: ubah isi payload sambil mempertahankan signature lama."""
    header_b64, payload_b64, signature_b64 = token.split(".")
    klaim = json.loads(_b64_url_decode(payload_b64))
    klaim.update(perubahan)
    payload_baru = _b64_url_encode(_json_ringkas(klaim))
    return f"{header_b64}.{payload_baru}.{signature_b64}"


# ============================================================
# Middleware sederhana: decorator login_required
# ============================================================
class KesalahanAutentikasi(Exception):
    status = 401
    kode = "tidak_terautentikasi"

    def __init__(self, pesan):
        self.pesan = pesan
        super().__init__(pesan)


class KesalahanIzin(KesalahanAutentikasi):
    status = 403
    kode = "tidak_punya_akses"


def login_required(secret, peran=None):
    """Decorator: fungsi hanya boleh dijalankan bila token valid (dan peran cocok)."""

    def dekorator(fungsi):
        @functools.wraps(fungsi)
        def pembungkus(*args, **kwargs):
            token = kwargs.pop("token", None)
            if not token:
                raise KesalahanAutentikasi("Token tidak dikirim (header Authorization kosong)")
            try:
                klaim = verifikasi_token(token, secret)
            except TokenKedaluwarsa as e:
                raise KesalahanAutentikasi(f"Token kedaluwarsa: {e}")
            except TokenTidakValid as e:
                raise KesalahanAutentikasi(f"Token tidak valid: {e}")
            if peran is not None and klaim.get("peran") != peran:
                raise KesalahanIzin(
                    f"Butuh peran {peran!r}, pengguna ini {klaim.get('peran')!r}"
                )
            return fungsi(*args, **kwargs, pengguna=klaim)

        return pembungkus

    return dekorator


# ============================================================
# Simulasi "database" pengguna dan endpoint
# ============================================================
PENGGUNA = {}


def daftar_pengguna(nama, password, peran="user"):
    PENGGUNA[nama] = {"nama": nama, "peran": peran, "password": buat_hash_password(password)}


def login(nama, password, berlaku_detik=900):
    catatan = PENGGUNA.get(nama)
    if catatan is None or not verifikasi_password(password, catatan["password"]):
        raise KesalahanAutentikasi("Nama pengguna atau password salah")
    klaim = {"sub": nama, "nama": nama, "peran": catatan["peran"]}
    return buat_token(klaim, SECRET, berlaku_detik=berlaku_detik)


@login_required(SECRET)
def lihat_profil(pengguna):
    return f"Halo {pengguna['nama']} (peran: {pengguna['peran']}), ini data profil Anda."


@login_required(SECRET, peran="admin")
def hapus_semua_buku(pengguna):
    return f"{pengguna['nama']} menghapus semua buku (aksi khusus admin)."


def _cetak(judul, aksi):
    try:
        hasil = aksi()
        print(f"  {judul:<46} OK    {hasil}")
    except (KesalahanAutentikasi, KesalahanToken) as e:
        status = getattr(e, "status", 401)
        print(f"  {judul:<46} GAGAL {status} - {e}")


def main():
    print("=== 1. Registrasi pengguna (password di-hash) ===")
    daftar_pengguna("budi", "rahasia123", peran="user")
    daftar_pengguna("sari", "admin456", peran="admin")
    catatan = PENGGUNA["budi"]["password"]
    print(f"  algoritma : {catatan['algoritma']}")
    print(f"  iterasi   : {catatan['iterasi']}")
    print(f"  salt      : {catatan['salt']}")
    print(f"  hash      : {catatan['hash'][:24]}...")
    print("  password asli TIDAK disimpan di mana pun.")

    print("\n=== 2. Login ===")
    _cetak(
        'login("budi", "password-salah")',
        lambda: login("budi", "password-salah"),
    )
    token = login("budi", "rahasia123")
    print(f"  token budi (dipotong): {token[:48]}...")
    print(f"  jumlah bagian token  : {len(token.split('.'))} (header.payload.signature)")

    print("\n=== 3. Isi token (dibaca tanpa verifikasi) ===")
    header, payload = intip_token(token)
    print(f"  header : {header}")
    print(f"  payload: {payload}")
    print("  Siapa pun bisa MEMBACA payload; signature hanya menjamin keutuhan, bukan kerahasiaan.")

    print("\n=== 4. Verifikasi token ===")
    klaim = verifikasi_token(token, SECRET)
    sisa = klaim["exp"] - int(time.time())
    print(f"  klaim  : {klaim}")
    print(f"  sisa berlaku: {sisa} detik")

    print("\n=== 5. Akses endpoint terlindungi ===")
    _cetak("lihat_profil(token=token)", lambda: lihat_profil(token=token))
    _cetak("lihat_profil() tanpa token", lambda: lihat_profil())
    _cetak("hapus_semua_buku(token=token budi)", lambda: hapus_semua_buku(token=token))

    token_admin = login("sari", "admin456")
    _cetak("hapus_semua_buku(token=token sari)", lambda: hapus_semua_buku(token=token_admin))

    print("\n=== 6. Serangan yang umum dicoba ===")
    token_kedaluwarsa = login("budi", "rahasia123", berlaku_detik=-5)
    _cetak("token kedaluwarsa", lambda: lihat_profil(token=token_kedaluwarsa))

    token_diubah = ubah_payload_tanpa_signature(token, {"peran": "admin"})
    _cetak("payload diubah tanpa signature baru", lambda: lihat_profil(token=token_diubah))
    _cetak("secret yang salah", lambda: verifikasi_token(token, "secret-palsu"))

    print("\n=== 7. Ringkasan ===")
    print("  - Password: pbkdf2_hmac SHA256 + salt acak + perbandingan waktu-konstan.")
    print("  - Token: HMAC SHA256 atas header.payload, exp dicek setiap verifikasi.")
    print("  - Untuk produksi: pakai PyJWT, HTTPS, secret panjang dari environment, rotasi kunci.")
    print("  - Jangan simpan token di localStorage tanpa pertimbangan XSS; ini materi edukasi.")


if __name__ == "__main__":
    main()
