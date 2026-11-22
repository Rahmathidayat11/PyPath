"""
MODUL 05 - CYBER SECURITY
File 01: Hashing Password (hashlib, salt, PBKDF2, compare_digest)

Tujuan:
1. Membedakan hash MD5, SHA-1, SHA-256, dan SHA-512.
2. Memahami kenapa hash cepat (MD5/SHA) TIDAK aman untuk menyimpan password.
3. Menerapkan salt acak agar hash password yang sama tetap berbeda.
4. Memakai PBKDF2-HMAC untuk memperlambat brute force.
5. Membandingkan hash dengan hmac.compare_digest (waktu konstan).
6. Mensimulasikan alur daftar akun dan verifikasi login.

Peringatan:
Materi ini untuk EDUKASI KEAMANAN DEFENSIF. Gunakan hanya pada sistem
milik sendiri atau yang Anda punya izin tertulis. Menyalahgunakan teknik
ini untuk mengakses sistem orang lain adalah tindakan ilegal.

Cara menjalankan:
    python 01_hashing_password.py
"""

import hashlib
import hmac
import json
import os
import secrets
import time

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")


# ============================================================
print("=== 1. Hash cepat: MD5, SHA-1, SHA-256, SHA-512 ===")
print("Hash = sidik jari digital. Input sama -> output sama. Satu arah.")

contoh = [
    "password",
    "password123",
    "Password123!",
]

print()
print(f"{'Password':<14}{'MD5 (32 hex)':<36}{'SHA-256 (64 hex)':<36}")
print("-" * 86)
for p in contoh:
    md5 = hashlib.md5(p.encode()).hexdigest()
    sha = hashlib.sha256(p.encode()).hexdigest()
    print(f"{p:<14}{md5:<36}{sha[:34] + '..':<36}")

print()
print("Perhatikan: 'password' dan 'password123' menghasilkan hash yang")
print("sama sekali berbeda. Namun hash-nya DETERMINISTIK: siapa pun yang")
print("punya tabel kata sandi umum bisa menebak hash ini secara instan.")


# ============================================================
print("\n=== 2. Kenapa MD5/SHA-1 TIDAK aman untuk password? ===")

# Tabel "rainbow" mini: hash MD5 dari password umum
kamus = ["123456", "password", "admin", "qwerty", "letmein", "rahasia"]
tabel_md5 = {hashlib.md5(k.encode()).hexdigest(): k for k in kamus}

target = hashlib.md5(b"password").hexdigest()
print("Hash target :", target)
print("Hasil tebak :", tabel_md5.get(target, "tidak ditemukan"))
print("Waktu tebak : < 1 milidetik (hanya lookup dictionary)")

# Ukur kecepatan hash: makin cepat, makin murah brute force
n = 50_000
mulai = time.perf_counter()
for _ in range(n):
    hashlib.md5(b"contoh-password").digest()
durasi_md5 = time.perf_counter() - mulai

mulai = time.perf_counter()
for _ in range(n):
    hashlib.sha256(b"contoh-password").digest()
durasi_sha = time.perf_counter() - mulai

print(f"\n{n:,} hash MD5     : {durasi_md5 * 1000:.1f} ms")
print(f"{n:,} hash SHA-256 : {durasi_sha * 1000:.1f} ms")
print("Di GPU modern, MD5 bisa mencapai miliaran tebakan per detik.")
print("Alasan MD5/SHA-1 buruk untuk password:")
print("  - terlalu CEPAT (dirancang untuk checksum, bukan password)")
print("  - tanpa salt -> rainbow table langsung berlaku")
print("  - MD5 & SHA-1 sudah terbukti punya tabrakan (collision)")


# ============================================================
print("\n=== 3. Salt: satu password, hash berbeda untuk tiap user ===")

salt_a = secrets.token_bytes(16)
salt_b = secrets.token_bytes(16)
password = "password123"

hash_a = hashlib.sha256(salt_a + password.encode()).hexdigest()
hash_b = hashlib.sha256(salt_b + password.encode()).hexdigest()

print("Salt user A :", salt_a.hex())
print("Hash user A :", hash_a[:40] + "...")
print("Salt user B :", salt_b.hex())
print("Hash user B :", hash_b[:40] + "...")
print("Hash sama?  :", hash_a == hash_b, "(dua user berpassword sama tetap beda hash)")
print()
print("Salt harus acak (secrets.token_bytes), unik per user, dan disimpan")
print("bersama hash di database. Salt TIDAK perlu dirahasiakan.")


# ============================================================
print("\n=== 4. PBKDF2-HMAC: hash yang sengaja dibuat lambat ===")

ITERASI = 120_000


def buat_hash_password(password: str, iterasi: int = ITERASI) -> dict:
    """Membuat record hash password dengan salt acak + PBKDF2-HMAC-SHA256."""
    salt = secrets.token_bytes(16)
    turunan = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterasi)
    return {
        "algo": "pbkdf2_sha256",
        "iterasi": iterasi,
        "salt": salt.hex(),
        "hash": turunan.hex(),
    }


def verifikasi_password(password: str, record: dict) -> bool:
    """Menghitung ulang hash dengan salt tersimpan lalu membandingkan."""
    salt = bytes.fromhex(record["salt"])
    turunan = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt, record["iterasi"]
    )
    return hmac.compare_digest(turunan.hex(), record["hash"])


mulai = time.perf_counter()
record = buat_hash_password(password)
durasi = (time.perf_counter() - mulai) * 1000

print(f"Iterasi     : {record['iterasi']:,}")
print(f"Salt        : {record['salt']}")
print(f"Hash        : {record['hash'][:48]}...")
print(f"Waktu hitung: {durasi:.1f} ms per percobaan")
print()
print("Dengan 120.000 iterasi, satu tebakan butuh puluhan milidetik.")
print("Menebak miliaran kombinasi menjadi sangat mahal bagi penyerang.")


# ============================================================
print("\n=== 5. Perbandingan waktu konstan: hmac.compare_digest ===")

hash_benar = record["hash"]
hash_salah = "0" * len(hash_benar)

print("Perbandingan ==             :", hash_benar == hash_salah)
print("hmac.compare_digest(benar)  :", hmac.compare_digest(hash_benar, hash_benar))
print("hmac.compare_digest(salah)  :", hmac.compare_digest(hash_benar, hash_salah))
print()
print("Operator == berhenti di karakter pertama yang beda (short-circuit),")
print("sehingga waktu eksekusinya bisa membocorkan berapa banyak karakter")
print("awal yang sudah benar. compare_digest selalu memeriksa seluruh isi.")


# ============================================================
print("\n=== 6. Simulasi registrasi dan login ===")

db = {}


def daftar(username: str, password: str) -> None:
    db[username] = buat_hash_password(password)
    print(f"  [daftar] {username:<8} -> record PBKDF2 tersimpan")


# Record dummy agar waktu respons saat username tidak ada tetap seragam
RECORD_DUMMY = buat_hash_password(secrets.token_urlsafe(16))


def login(username: str, password: str) -> tuple[bool, str]:
    record_user = db.get(username)
    if record_user is None:
        # Tetap jalankan verifikasi agar waktu respons tidak membocorkan
        # apakah username tersebut terdaftar (anti user enumeration).
        verifikasi_password(password, RECORD_DUMMY)
        return False, "username atau password salah"

    if verifikasi_password(password, record_user):
        return True, "login berhasil"
    return False, "username atau password salah"


daftar("budi", "KopiSusu#2026")
daftar("sari", "KopiSusu#2026")   # password sama, hash tetap berbeda
daftar("andi", "qwerty")

print("\nHash budi:", db["budi"]["hash"][:32] + "...")
print("Hash sari:", db["sari"]["hash"][:32] + "...")
print("Karena salt acak, kedua hash berbeda walau password-nya sama.\n")

percobaan = [
    ("budi", "KopiSusu#2026"),
    ("budi", "kopisusu#2026"),
    ("sari", "KopiSusu#2026"),
    ("tamu", "apa-saja"),
    ("andi", "qwerty"),
]

for user, pw in percobaan:
    berhasil, pesan = login(user, pw)
    status = "OK  " if berhasil else "GAGAL"
    print(f"  [{status}] {user:<6} / {pw:<14} -> {pesan}")

print()
print("Catatan: pesan error sengaja dibuat umum ('username atau password'")
print("salah'), tidak membedakan mana yang keliru. Ini mencegah penyerang")
print("menebak daftar username yang valid.")


# ============================================================
print("\n=== 7. Menyimpan record hash ke _output ===")

os.makedirs(OUTPUT_DIR, exist_ok=True)
path_record = os.path.join(OUTPUT_DIR, "01_contoh_record.json")
with open(path_record, "w", encoding="utf-8") as f:
    json.dump(db, f, indent=2)

print("File:", path_record)
print("Isi satu record (contoh format penyimpanan yang benar):")
print(json.dumps(db["budi"], indent=2))

print()
print("RINGKASAN PRAKTIK AMAN:")
print("  1. Jangan pernah menyimpan password dalam bentuk teks biasa.")
print("  2. Gunakan algoritma lambat: PBKDF2, bcrypt, scrypt, atau Argon2.")
print("  3. Selalu pakai salt acak unik per user.")
print("  4. Bandingkan hash dengan hmac.compare_digest.")
print("  5. Naikkan iterasi seiring waktu; simpan parameter di record.")
print("  6. Jangan pakai MD5/SHA-1 untuk password.")
