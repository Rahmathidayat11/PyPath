"""
MODUL 05 - CYBER SECURITY
File 05: Pengukur Kekuatan Password (skor 0-100, entropi, saran perbaikan)

Tujuan:
1. Menilai kekuatan password dengan skor 0-100 yang dapat dijelaskan.
2. Mempertimbangkan panjang, variasi jenis karakter, dan keragaman huruf.
3. Memberi penalti untuk kata umum, pola berulang, dan urutan keyboard/angka.
4. Menghitung estimasi entropi (bit) dan perkiraan waktu brute force.
5. Menampilkan saran perbaikan yang spesifik untuk tiap password.
6. Menguji contoh password lemah, sedang, dan kuat.

Peringatan:
Materi ini untuk EDUKASI. Skor di sini adalah heuristik kasar, bukan jaminan.
Gunakan hanya pada sistem milik sendiri atau yang Anda punya izin tertulis.

Cara menjalankan:
    python 05_password_strength.py
"""

import math
import os
import re
import secrets
import string

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")

catatan = []


def tulis(teks: str = "") -> None:
    """Cetak ke layar sekaligus catat ke daftar untuk file output."""
    print(teks)
    catatan.append(teks)


# ============================================================
tulis("=== 1. Dasar penilaian ===")
tulis("Panjang > kompleksitas. Password 16 karakter acak lebih kuat daripada")
tulis("8 karakter yang 'rumit' tetapi berpola dan mudah ditebak.")
tulis("")
tulis("Komponen skor:")
tulis("  - panjang          : maksimal 35 poin")
tulis("  - variasi karakter : maksimal 30 poin (huruf kecil/besar, angka, simbol)")
tulis("  - keragaman huruf  : maksimal 15 poin (rasio karakter unik)")
tulis("  - bonus dasar      : 20 poin")
tulis("  - penalti          : kata umum, pola berulang, urutan angka/keyboard")
tulis("Skor akhir juga dibatasi oleh estimasi entropi password.")

KATA_UMUM = [
    "password", "passw0rd", "qwerty", "admin", "administrator", "letmein",
    "welcome", "iloveyou", "monkey", "dragon", "master", "login", "abc123",
    "123456", "12345678", "123456789", "111111", "000000", "rahasia",
    "sayang", "cinta", "indonesia", "jakarta", "bandung", "surabaya",
    "bismillah", "kucing", "anjing", "juanda", "tanggal", "ulangtahun",
]

URUTAN = [
    "abcdefghijklmnopqrstuvwxyz",
    "0123456789",
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
]


def jenis_karakter(password: str) -> list[str]:
    """Mendaftar jenis karakter yang muncul di password."""
    jenis = []
    if any(c.islower() and c.isascii() for c in password):
        jenis.append("huruf kecil")
    if any(c.isupper() and c.isascii() for c in password):
        jenis.append("huruf besar")
    if any(c.isdigit() for c in password):
        jenis.append("angka")
    if any(not c.isalnum() and c.isascii() for c in password):
        jenis.append("simbol")
    return jenis


def ukuran_kumpulan(password: str) -> int:
    """Menghitung besar kumpulan karakter (charset) yang mungkin dipakai."""
    ukuran = 0
    if any(c.islower() and c.isascii() for c in password):
        ukuran += len(string.ascii_lowercase)
    if any(c.isupper() and c.isascii() for c in password):
        ukuran += len(string.ascii_uppercase)
    if any(c.isdigit() for c in password):
        ukuran += len(string.digits)
    if any(not c.isalnum() and c.isascii() for c in password):
        ukuran += len(string.punctuation)
    return ukuran


def entropi_bit(password: str) -> float:
    """Estimasi entropi = panjang * log2(ukuran kumpulan karakter)."""
    ukuran = ukuran_kumpulan(password)
    if ukuran == 0 or not password:
        return 0.0
    return len(password) * math.log2(ukuran)


def format_waktu(detik: float) -> str:
    """Mengubah durasi dalam detik menjadi teks yang mudah dibaca."""
    if detik < 1e-3:
        return "kurang dari 1 milidetik"
    if detik < 1:
        return f"{detik * 1000:.1f} milidetik"
    if detik < 60:
        return f"{detik:.1f} detik"
    if detik < 3600:
        return f"{detik / 60:.1f} menit"
    if detik < 86400:
        return f"{detik / 3600:.1f} jam"
    if detik < 31_557_600:
        return f"{detik / 86400:.1f} hari"
    tahun = detik / 31_557_600
    if tahun < 1e6:
        return f"{tahun:,.0f} tahun"
    if tahun < 1e9:
        return f"{tahun / 1e6:.1f} juta tahun"
    if tahun < 1e12:
        return f"{tahun / 1e9:.1f} miliar tahun"
    return "praktis tidak terbatas"


def kategori(skor: int) -> str:
    """Label kategori berdasarkan skor 0-100."""
    if skor >= 80:
        return "SANGAT KUAT"
    if skor >= 60:
        return "KUAT"
    if skor >= 40:
        return "SEDANG"
    if skor >= 20:
        return "LEMAH"
    return "SANGAT LEMAH"


def nilai_panjang(n: int) -> int:
    """Poin dari panjang password (maksimal 35)."""
    if n >= 16:
        return 35
    if n >= 14:
        return 30
    if n >= 12:
        return 25
    if n >= 10:
        return 20
    if n >= 8:
        return 15
    if n >= 6:
        return 8
    return n


# ============================================================
def analisis(password: str) -> dict:
    """Menghitung skor, komponen, penalti, dan saran untuk satu password."""
    n = len(password)
    kecil = password.lower()

    poin_panjang = nilai_panjang(n)

    jenis = jenis_karakter(password)
    poin_variasi = {0: 0, 1: 5, 2: 13, 3: 21, 4: 30}[len(jenis)]
    poin_unik = min(15, int(15 * len(set(password)) / n)) if n else 0

    penalti_kata = 0
    kata_ketemu = []
    for kata in KATA_UMUM:
        if kata in kecil:
            kata_ketemu.append(kata)
    if kata_ketemu:
        penalti_kata = -min(40, 25 * len(kata_ketemu))

    pola_berulang = re.findall(r"(.)\1{2,}", password)
    penalti_ulang = -min(30, 15 * len(pola_berulang))

    urutan_ketemu = []
    for pola in URUTAN:
        for i in range(len(pola) - 2):
            potongan = pola[i:i + 3]
            if potongan in kecil:
                urutan_ketemu.append(potongan)
                break
    penalti_urutan = -min(30, 15 * len(urutan_ketemu))

    skor_awal = poin_panjang + poin_variasi + poin_unik + 20
    skor_awal += penalti_kata + penalti_ulang + penalti_urutan
    skor_awal = max(0, min(100, skor_awal))

    bit = entropi_bit(password)
    if bit < 28:
        batas = 30
    elif bit < 36:
        batas = 45
    elif bit < 50:
        batas = 60
    elif bit < 70:
        batas = 80
    else:
        batas = 100

    skor = min(skor_awal, batas)

    saran = []
    if n < 12:
        saran.append("Perpanjang minimal 12-16 karakter (frasa panjang lebih mudah diingat).")
    if len(jenis) < 3:
        saran.append("Campur minimal tiga jenis karakter: huruf kecil, besar, angka, simbol.")
    if kata_ketemu:
        saran.append("Hindari kata umum seperti: " + ", ".join(kata_ketemu) + ".")
    if pola_berulang:
        saran.append("Hindari karakter berulang seperti 'aaa' atau '111'.")
    if urutan_ketemu:
        saran.append("Hindari urutan mudah ditebak: " + ", ".join(sorted(set(urutan_ketemu))) + ".")
    if len(set(password)) < max(4, n // 2):
        saran.append("Gunakan lebih banyak karakter unik, jangan mengulang simbol yang sama.")
    if not saran:
        saran.append("Sudah baik. Simpan di password manager dan aktifkan 2FA.")

    return {
        "password": password,
        "panjang": n,
        "jenis": jenis,
        "poin_panjang": poin_panjang,
        "poin_variasi": poin_variasi,
        "poin_unik": poin_unik,
        "penalti": penalti_kata + penalti_ulang + penalti_urutan,
        "skor_awal": skor_awal,
        "batas_entropi": batas,
        "skor": skor,
        "entropi": bit,
        "saran": saran,
    }


# ============================================================
tulis("\n=== 2. Uji beberapa contoh password ===")

contoh_password = [
    "123456",
    "qwerty123",
    "password",
    "Password1",
    "KopiSusu#2026",
    "Tr0ub4dor&3x!L",
    "aaaaaa111111",
    "Merah#Putih-2026!",
]

hasil = [analisis(p) for p in contoh_password]

tulis(f"{'Password':<22}{'Skor':>5}  {'Entropi':>8}  {'Kategori'}")
tulis("-" * 58)
for h in hasil:
    tampil = h["password"] if len(h["password"]) <= 20 else h["password"][:17] + "..."
    tulis(f"{tampil:<22}{h['skor']:>5}  {h['entropi']:>6.1f} b  {kategori(h['skor'])}")


# ============================================================
tulis("\n=== 3. Rincian per password ===")

for h in hasil:
    tulis("")
    tulis(f"Password : {h['password']!r}  ({h['panjang']} karakter)")
    tulis(f"Jenis    : {', '.join(h['jenis']) if h['jenis'] else 'tidak ada'}")
    tulis(f"Poin     : panjang {h['poin_panjang']}/35, variasi {h['poin_variasi']}/30, "
          f"unik {h['poin_unik']}/15, bonus 20, penalti {h['penalti']}")
    tulis(f"Skor     : {h['skor_awal']} -> batas entropi {h['batas_entropi']} "
          f"-> FINAL {h['skor']} ({kategori(h['skor'])})")
    tulis(f"Entropi  : {h['entropi']:.1f} bit "
          f"(kumpulan karakter {ukuran_kumpulan(h['password'])} simbol)")
    tebakan = (2 ** h["entropi"]) / 2
    detik = tebakan / 1e10  # asumsi 10 miliar tebakan/detik
    tulis(f"Perkiraan waktu brute force (10^10 tebakan/detik): {format_waktu(detik)}")
    tulis("Saran:")
    for s in h["saran"]:
        tulis(f"  - {s}")


# ============================================================
tulis("\n=== 4. Pembanding: password acak dari secrets ===")

acak = secrets.token_urlsafe(16)
h_acak = analisis(acak)
tulis(f"Password acak : {acak}")
tulis(f"Skor          : {h_acak['skor']} ({kategori(h_acak['skor'])})")
tulis(f"Entropi       : {h_acak['entropi']:.1f} bit")
tebakan_acak = (2 ** h_acak["entropi"]) / 2
tulis(f"Waktu brute force: {format_waktu(tebakan_acak / 1e10)}")
tulis("")
tulis("Password acak memang paling kuat, tetapi sulit diingat. Strategi umum:")
tulis("gunakan password manager untuk menyimpan, dan frasa panjang hanya untuk")
tulis("master password yang benar-benar perlu dihafal.")


# ============================================================
tulis("\n=== 5. Ringkasan ===")
tulis("  - Panjang adalah faktor terpenting, disusul variasi karakter.")
tulis("  - Kata umum dan pola (123456, qwerty, aaa) langsung menjatuhkan skor.")
tulis("  - Entropi (bit) memberi gambaran biaya brute force secara kasar.")
tulis("  - Skor tinggi tidak menutupi kebocoran: password sama tetap berbahaya.")
tulis("  - Simpan hash dengan PBKDF2/bcrypt/Argon2 (lihat 01_hashing_password.py).")
tulis("  - Aktifkan 2FA dan jangan memakai ulang password yang sama.")


# ============================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)
path_output = os.path.join(OUTPUT_DIR, "05_hasil_skor_password.txt")
with open(path_output, "w", encoding="utf-8") as berkas:
    berkas.write("\n".join(catatan) + "\n")

print()
print("Catatan lengkap disimpan di:")
print(" ", path_output)
