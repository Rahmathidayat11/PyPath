"""
PROYEK AKHIR 04 - PASSWORD VAULT
Modul: crypto.py - KDF, enkripsi stream, dan pemeriksaan integritas

KONSEP (edukasi):
1. Master password tidak pernah disimpan. Yang disimpan hanya salt acak,
   lalu kunci diturunkan dengan PBKDF2-HMAC-SHA256 (mahal dihitung, lambat ditebak).
2. Data dienkripsi dengan stream cipher XOR: keystream dibuat dari
   SHA-256(kunci + nonce + penghitung blok). Nonce acak membuat ciphertext
   berbeda walau datanya sama.
3. Integritas dijaga HMAC-SHA256 atas (nonce + ciphertext). Bila satu byte
   berubah, verifikasi gagal sebelum data sempat didekripsi.

PERINGATAN PENTING:
Ini DEMO EDUKASI, BUKAN untuk menyimpan password sungguhan. XOR stream
sederhana tidak memberi jaminan keamanan seperti AES-GCM/ChaCha20-Poly1305,
rawan kesalahan implementasi, dan kunci berada di memori proses. Untuk
pemakaian nyata gunakan pustaka teruji (mis. `cryptography` dengan Fernet
atau `argon2-cffi`), bukan modul ini.

Tujuan:
1. Menunjukkan bahwa enkripsi simetris butuh kunci turunan + nonce + MAC.
2. Memisahkan kunci enkripsi dan kunci MAC agar peran tiap kunci jelas.
3. Menyediakan fungsi murni yang mudah diuji tanpa menyentuh berkas.

Cara menjalankan:
    (modul ini dipakai oleh vault.py; lihat: python main.py)
"""

from __future__ import annotations

import hashlib
import hmac
import secrets

ITERASI_DEFAULT = 200_000
PANJANG_SALT = 16
PANJANG_NONCE = 16
PANJANG_KUNCI = 64  # 32 byte untuk enkripsi + 32 byte untuk HMAC
LABEL_VERIFIER = b"vault-v1-verifier"


def acak_byte(panjang: int) -> bytes:
    """Byte acak kriptografis (secrets, bukan random)."""
    return secrets.token_bytes(panjang)


def turunkan_kunci(
    master: str,
    salt: bytes,
    iterasi: int = ITERASI_DEFAULT,
    panjang: int = PANJANG_KUNCI,
) -> bytes:
    """Turunkan kunci dari master password memakai PBKDF2-HMAC-SHA256."""
    if not master:
        raise ValueError("Master password tidak boleh kosong")
    if len(salt) < 8:
        raise ValueError("Salt minimal 8 byte")
    if iterasi < 1:
        raise ValueError("Iterasi harus lebih dari 0")
    return hashlib.pbkdf2_hmac(
        "sha256", master.encode("utf-8"), salt, iterasi, dklen=panjang
    )


def pisahkan_kunci(kunci: bytes) -> tuple[bytes, bytes]:
    """Bagi kunci turunan menjadi (kunci enkripsi, kunci MAC)."""
    if len(kunci) != PANJANG_KUNCI:
        raise ValueError(f"Kunci harus {PANJANG_KUNCI} byte")
    tengah = len(kunci) // 2
    return kunci[:tengah], kunci[tengah:]


def _keystream(kunci: bytes, nonce: bytes, panjang: int) -> bytes:
    """Bangun keystream deterministik sepanjang data yang dienkripsi."""
    hasil = bytearray()
    penghitung = 0
    while len(hasil) < panjang:
        blok = hashlib.sha256(
            kunci + nonce + penghitung.to_bytes(8, "big")
        ).digest()
        hasil.extend(blok)
        penghitung += 1
    return bytes(hasil[:panjang])


def enkripsi(kunci: bytes, nonce: bytes, data: bytes) -> bytes:
    """Enkripsi XOR dengan keystream dari kunci + nonce."""
    if not kunci:
        raise ValueError("Kunci enkripsi kosong")
    if not nonce:
        raise ValueError("Nonce tidak boleh kosong")
    stream = _keystream(kunci, nonce, len(data))
    return bytes(a ^ b for a, b in zip(data, stream))


def dekripsi(kunci: bytes, nonce: bytes, data: bytes) -> bytes:
    """XOR bersifat simetris: dekripsi memakai fungsi yang sama."""
    return enkripsi(kunci, nonce, data)


def hitung_tag(kunci_mac: bytes, nonce: bytes, data: bytes) -> str:
    """HMAC-SHA256 hex atas nonce + ciphertext (mengikat keduanya)."""
    return hmac.new(kunci_mac, nonce + data, hashlib.sha256).hexdigest()


def verifikasi_tag(kunci_mac: bytes, nonce: bytes, data: bytes, tag: str) -> bool:
    """Bandingkan tag secara constant-time agar tidak bocor lewat waktu."""
    tag_harapan = hitung_tag(kunci_mac, nonce, data)
    return hmac.compare_digest(tag_harapan, tag)


def buat_verifier(kunci_mac: bytes) -> str:
    """Penanda untuk membedakan 'password salah' dari 'file dirusak'."""
    return hmac.new(kunci_mac, LABEL_VERIFIER, hashlib.sha256).hexdigest()


def cek_verifier(kunci_mac: bytes, verifier: str) -> bool:
    return hmac.compare_digest(buat_verifier(kunci_mac), verifier)
