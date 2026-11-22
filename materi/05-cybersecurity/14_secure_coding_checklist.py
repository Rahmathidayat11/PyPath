"""
MODUL 05 - CYBER SECURITY
File 14: Secure Coding Checklist (kode salah vs kode benar)

Tujuan:
1. Membandingkan contoh kode TIDAK aman dan AMAN untuk topik penting.
2. Topik: validasi input, manajemen secret, least privilege, logging aman,
   penanganan error, dan dependency pinning.
3. Menjalankan demo kecil untuk tiap topik agar perbedaannya terlihat nyata.
4. Menghitung skor checklist dan menyimpannya ke folder _output.

Peringatan:
Materi ini untuk EDUKASI. Terapkan pada kode/sistem milik sendiri atau yang
Anda punya izin tertulis. Contoh kode rentan di sini hanya untuk pembelajaran,
jangan dipakai di aplikasi produksi.

Cara menjalankan:
    python 14_secure_coding_checklist.py
"""

import json
import os
import re
import traceback
import uuid

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "_output")


# ============================================================
print("PERINGATAN: materi edukasi. Jangan pakai contoh rentan di produksi.\n")


def judul(nomor, teks):
    print(f"\n=== {nomor}. {teks} ===")


def tampilkan_kode(label, kode):
    """Mencetak potongan kode dengan indentasi agar mudah dibaca."""
    print(f"{label}:")
    for baris in kode.strip("\n").splitlines():
        print("    " + baris)


# ============================================================
judul(1, "Validasi input di sisi server")

KODE_VALIDASI_SALAH = '''
# SALAH: input langsung dipercaya
def simpan_umur(umur_dari_form):
    umur = int(umur_dari_form)      # ValueError bila bukan angka
    simpan_ke_database(umur)        # bisa negatif atau 99999
'''

KODE_VALIDASI_BENAR = '''
# BENAR: whitelist + batas nilai + tipe data
def validasi_umur(nilai: str) -> int:
    teks = nilai.strip()
    if not teks.isdigit():
        raise ValueError("umur harus angka bulat positif")
    umur = int(teks)
    if not 1 <= umur <= 120:
        raise ValueError("umur di luar rentang wajar")
    return umur
'''

tampilkan_kode("Kode SALAH", KODE_VALIDASI_SALAH)
tampilkan_kode("Kode BENAR", KODE_VALIDASI_BENAR)


def validasi_umur(nilai):
    """Validasi umur: hanya digit, dalam rentang 1-120."""
    teks = str(nilai).strip()
    if not teks.isdigit():
        raise ValueError("umur harus angka bulat positif")
    umur = int(teks)
    if not 1 <= umur <= 120:
        raise ValueError("umur di luar rentang wajar")
    return umur


POLA_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")

print("\nDemo validasi:")
for input_uji in ["25", "0", "999", "dua puluh", " 42 ", "-7"]:
    try:
        print(f"  umur={input_uji!r:<14} -> valid, nilai={validasi_umur(input_uji)}")
    except ValueError as err:
        print(f"  umur={input_uji!r:<14} -> DITOLAK: {err}")

for email in ["budi@contoh.id", "sari@contoh", "bukan-email"]:
    status = "valid" if POLA_EMAIL.match(email) else "DITOLAK"
    print(f"  email={email!r:<18} -> {status}")


# ============================================================
judul(2, "Manajemen secret (jangan hardcode)")

KODE_SECRET_SALAH = '''
# SALAH: secret masuk ke repository & riwayat git selamanya
API_KEY = "sk-live-9f2c8a1d7b3e4f60"
DB_PASSWORD = "SuperRahasia123!"
'''

KODE_SECRET_BENAR = '''
# BENAR: ambil dari environment, gagal cepat bila tidak ada
import os

def ambil_api_key() -> str:
    kunci = os.environ.get("APP_API_KEY", "").strip()
    if not kunci:
        raise RuntimeError("APP_API_KEY belum di-set di environment")
    return kunci
'''

tampilkan_kode("Kode SALAH", KODE_SECRET_SALAH)
tampilkan_kode("Kode BENAR", KODE_SECRET_BENAR)


def ambil_api_key():
    """Membaca secret dari environment; gagal cepat bila kosong."""
    kunci = os.environ.get("APP_API_KEY", "").strip()
    if not kunci:
        raise RuntimeError("APP_API_KEY belum di-set di environment")
    return kunci


print("\nDemo secret management:")
os.environ.pop("APP_API_KEY", None)
try:
    ambil_api_key()
except RuntimeError as err:
    print(f"  env kosong  -> gagal cepat: {err}")

os.environ["APP_API_KEY"] = "kunci-demo-dari-env-123"
kunci = ambil_api_key()
print(f"  env terisi  -> berhasil dibaca: {kunci[:6]}...{kunci[-4:]} (disamarkan)")
print("  Catatan: secret asli cukup disimpan di secret manager / .env")
print("  yang masuk .gitignore, tidak pernah di kode sumber.")


# ============================================================
judul(3, "Least privilege (hak minimum)")

KODE_PRIVILEGE_SALAH = '''
# SALAH: aplikasi memakai akun superuser untuk semua hal
conn = koneksi("root", password_root)         # boleh DROP database
os.chmod("/etc/app/config.json", 0o777)       # semua orang boleh tulis
'''

KODE_PRIVILEGE_BENAR = '''
# BENAR: akun aplikasi hanya boleh SELECT/INSERT/UPDATE tabel yang perlu
conn = koneksi("app_user", password_app)      # tanpa hak DDL
os.chmod("/etc/app/config.json", 0o600)       # hanya pemilik: baca/tulis
'''

tampilkan_kode("Kode SALAH", KODE_PRIVILEGE_SALAH)
tampilkan_kode("Kode BENAR", KODE_PRIVILEGE_BENAR)


def boleh_hapus(user, pemilik_data):
    """Contoh pemeriksaan hak: hanya admin atau pemilik data."""
    return user["role"] == "admin" or user["id"] == pemilik_data


print("\nDemo pemeriksaan hak:")
pengguna_uji = [
    ({"id": 1, "role": "user"}, 1, "user id=1, data miliknya"),
    ({"id": 1, "role": "user"}, 2, "user id=1, data orang lain"),
    ({"id": 3, "role": "admin"}, 2, "admin id=3, data orang lain"),
]
for user, pemilik, keterangan in pengguna_uji:
    izin = "DIIZINKAN" if boleh_hapus(user, pemilik) else "DITOLAK"
    print(f"  {keterangan:<30} -> {izin}")

print("  Catatan platform: os.chmod(0o600) di Windows hanya mengatur read-only,")
print("  jadi pengaturan izin detail butuh ACL (icacls) pada Windows.")


# ============================================================
judul(4, "Logging aman (jangan log password, token, atau data pribadi)")

KODE_LOG_SALAH = '''
# SALAH: password & token tercatat di file log
logger.info(f"login user={username} password={password} token={token}")
'''

KODE_LOG_BENAR = '''
# BENAR: hanya data yang tidak sensitif, nilai sensitif disamarkan
logger.info("login_attempt user=%s hasil=%s ip=%s", username, hasil, ip)
logger.debug("payload=%s", redaksi({"password": password, "token": token}))
'''

tampilkan_kode("Kode SALAH", KODE_LOG_SALAH)
tampilkan_kode("Kode BENAR", KODE_LOG_BENAR)

KUNCI_SENSITIF = {"password", "passwd", "token", "api_key", "secret", "nip", "nokartu"}


def redaksi(data):
    """Menyamarkan nilai pada kunci yang dianggap sensitif."""
    hasil = {}
    for kunci, nilai in data.items():
        if kunci.lower() in KUNCI_SENSITIF:
            hasil[kunci] = "***DISAMARKAN***"
        elif isinstance(nilai, dict):
            hasil[kunci] = redaksi(nilai)
        else:
            hasil[kunci] = nilai
    return hasil


class LoggerSederhana:
    """Logger mini yang menyimpan baris log di memori agar bisa ditampilkan."""

    def __init__(self):
        self.baris = []

    def info(self, pesan, *args):
        teks = pesan % args if args else pesan
        self.baris.append("[INFO] " + teks)
        return self.baris[-1]


logger = LoggerSederhana()
username, ip, hasil_login = "budi", "192.0.2.10", "gagal"
password, token = "KopiSusu#2026", "tok_9f8e7d6c"

print("\nDemo output log:")
print("  SALAH :", f"login user={username} password={password} token={token}")
print("  BENAR :", logger.info(
    "login_attempt user=%s hasil=%s ip=%s", username, hasil_login, ip
))
print("  BENAR :", "payload=" + json.dumps(
    redaksi({"username": username, "password": password, "token": token})
))
print("  Catatan: log sebaiknya juga dibatasi aksesnya dan dirotasi.")


# ============================================================
judul(5, "Error tidak membocorkan stack trace ke pengguna")

KODE_ERROR_SALAH = '''
# SALAH: detail internal dikirim ke pengguna
except Exception:
    return {"error": traceback.format_exc()}   # membocorkan path & kode
'''

KODE_ERROR_BENAR = '''
# BENAR: detail hanya ke log internal, pengguna dapat pesan umum + kode korelasi
except Exception:
    kode_error = uuid.uuid4().hex[:8]
    logger.exception("kesalahan internal kode=%s", kode_error)
    return {"error": f"Terjadi kesalahan. Hubungi admin dengan kode {kode_error}"}
'''

tampilkan_kode("Kode SALAH", KODE_ERROR_SALAH)
tampilkan_kode("Kode BENAR", KODE_ERROR_BENAR)


def hitung_rata_rata(nilai):
    """Sengaja bisa gagal: pembagian dengan nol bila daftar kosong."""
    return sum(nilai) / len(nilai)


def endpoint_rentan(nilai):
    """Meniru endpoint yang membocorkan traceback ke pengguna."""
    try:
        return {"hasil": hitung_rata_rata(nilai)}
    except Exception:
        return {"error": traceback.format_exc().strip().splitlines()[-1]}


def endpoint_aman(nilai):
    """Meniru endpoint yang menyembunyikan detail internal."""
    try:
        return {"hasil": hitung_rata_rata(nilai)}
    except Exception as err:
        kode_error = uuid.uuid4().hex[:8]
        logger.baris.append(
            f"[ERROR] internal kode={kode_error} tipe={type(err).__name__}: {err}"
        )
        return {
            "error": "Terjadi kesalahan pada server.",
            "kode_error": kode_error,
        }


print("\nDemo penanganan error (input daftar kosong):")
print("  Rentan ->", endpoint_rentan([]))
aman = endpoint_aman([])
print("  Aman   ->", aman)
print("  Log internal ->", logger.baris[-1])
print("  Pengguna hanya menerima kode korelasi, bukan detail internal.")


# ============================================================
judul(6, "Dependency pinning (versi terkunci)")

KODE_DEP_SALAH = '''
# requirements.txt SALAH: rentan "dependency confusion" & update tak terduga
requests
flask>=2.0
cryptography
'''

KODE_DEP_BENAR = '''
# requirements.txt BENAR: versi persis + hash opsional
requests==2.32.3
flask==3.0.3
cryptography==42.0.8
# atau dengan hash:
# requests==2.32.3 --hash=sha256:70761cfe03c773ceb22aa2f671b4757976145175cdfca038c02654d061d6dcc6
'''

tampilkan_kode("Kode SALAH", KODE_DEP_SALAH)
tampilkan_kode("Kode BENAR", KODE_DEP_BENAR)
print("\nCatatan: pin versi + hash, jalankan audit (pip-audit) berkala,")
print("dan perbarui dengan sengaja, bukan otomatis di produksi.")


# ============================================================
judul(7, "Skor checklist")

checklist = [
    {"item": "Validasi input di sisi server", "bobot": 3, "lulus": True},
    {"item": "Secret tidak di-hardcode", "bobot": 3, "lulus": False},
    {"item": "Least privilege pada akses data", "bobot": 2, "lulus": True},
    {"item": "Log tidak memuat password/token", "bobot": 2, "lulus": True},
    {"item": "Error tidak membocorkan stack trace", "bobot": 2, "lulus": True},
    {"item": "Dependency dipin (==)", "bobot": 2, "lulus": False},
    {"item": "HTTPS/TLS dipaksa", "bobot": 3, "lulus": False},
    {"item": "Password di-hash kuat + MFA", "bobot": 3, "lulus": True},
]

print(f"{'Status':<8}{'Bobot':>6}  Item")
print("-" * 56)
skor = 0
maksimal = 0
for butir in checklist:
    status = "[OK]" if butir["lulus"] else "[X]"
    skor += butir["bobot"] if butir["lulus"] else 0
    maksimal += butir["bobot"]
    print(f"{status:<8}{butir['bobot']:>6}  {butir['item']}")

persen = skor / maksimal * 100
if persen >= 90:
    predikat = "SANGAT BAIK"
elif persen >= 75:
    predikat = "BAIK"
elif persen >= 60:
    predikat = "CUKUP"
else:
    predikat = "PERLU PERBAIKAN"

print("-" * 56)
print(f"Skor: {skor}/{maksimal} ({persen:.1f}%) -> {predikat}")

belum_lulus = [b["item"] for b in checklist if not b["lulus"]]
print("\nYang perlu diperbaiki lebih dulu:")
for nomor, item in enumerate(belum_lulus, start=1):
    print(f"  {nomor}. {item}")


# ============================================================
judul(8, "Menyimpan hasil checklist")

os.makedirs(OUTPUT_DIR, exist_ok=True)
hasil = {
    "skor": skor,
    "maksimal": maksimal,
    "persen": round(persen, 1),
    "predikat": predikat,
    "checklist": checklist,
    "belum_lulus": belum_lulus,
}

PATH_HASIL = os.path.join(OUTPUT_DIR, "14_skor_checklist.json")
with open(PATH_HASIL, "w", encoding="utf-8") as f:
    json.dump(hasil, f, indent=2, ensure_ascii=False)

print(f"Disimpan: {PATH_HASIL}")
print()
print("RINGKASAN PRAKTIK AMAN:")
print("  1. Validasi SEMUA input di server, jangan hanya di browser.")
print("  2. Secret dari environment/secret manager, bukan kode sumber.")
print("  3. Beri hak minimum: akun aplikasi terbatas, file 0o600.")
print("  4. Log tanpa password/token; batasi akses & rotasi log.")
print("  5. Pesan error umum untuk pengguna, detail hanya di log internal.")
print("  6. Pin versi dependency, audit berkala, update dengan sengaja.")
