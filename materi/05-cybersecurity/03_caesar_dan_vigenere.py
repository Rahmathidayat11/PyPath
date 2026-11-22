"""
MODUL 05 - CYBER SECURITY
File 03: Cipher Klasik - Caesar dan Vigenere

Tujuan:
1. Menerapkan cipher Caesar (geser alfabet) beserta enkripsi/dekripsinya.
2. Melakukan brute force 26 kemungkinan pergeseran Caesar.
3. Melakukan frequency analysis sederhana untuk menebak kunci Caesar.
4. Menerapkan cipher Vigenere (Caesar berulang dengan kunci kata).
5. Mengukur indeks koinsiden (index of coincidence) untuk menunjukkan
   bahwa Vigenere menyamarkan distribusi huruf lebih baik daripada Caesar.
6. Menjelaskan kenapa cipher klasik tidak aman untuk data modern.

Peringatan:
Materi ini untuk EDUKASI. Gunakan hanya pada sistem milik sendiri atau
yang Anda punya izin tertulis.

Cara menjalankan:
    python 03_caesar_dan_vigenere.py
"""

import os
import re
from collections import Counter

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")

catatan = []


def tulis(teks: str = "") -> None:
    """Cetak ke layar sekaligus catat ke daftar untuk file output."""
    print(teks)
    catatan.append(teks)


# ============================================================
tulis("=== 1. Cipher Caesar ===")
tulis("Ide: setiap huruf digeser sejauh n posisi dalam alfabet (mod 26).")
tulis("Huruf non-alfabet, spasi, dan tanda baca dibiarkan apa adanya.")
tulis("")


def caesar(teks: str, geser: int) -> str:
    """Enkripsi/dekripsi Caesar. geser positif = enkripsi, negatif = dekripsi."""
    hasil = []
    for huruf in teks:
        if huruf.isascii() and huruf.isalpha():
            basis = ord("A") if huruf.isupper() else ord("a")
            posisi = (ord(huruf) - basis + geser) % 26
            hasil.append(chr(posisi + basis))
        else:
            hasil.append(huruf)
    return "".join(hasil)


asli = "SERANGAN FAJAR TIBA SAAT KOTA MASIH TIDUR"
kunci_caesar = 7

terenkripsi = caesar(asli, kunci_caesar)
terdekripsi = caesar(terenkripsi, -kunci_caesar)

tulis(f"Plaintext  : {asli}")
tulis(f"Geser      : {kunci_caesar}")
tulis(f"Ciphertext : {terenkripsi}")
tulis(f"Dekripsi    : {terdekripsi}")
tulis(f"Utuh?       : {terdekripsi == asli}")


# ============================================================
tulis("\n=== 2. Bruteforce 26 kemungkinan pergeseran ===")
tulis("Kunci Caesar hanya 26 kemungkinan, jadi bisa dicoba semuanya")
tulis("dalam waktu kurang dari satu milidetik. Tidak perlu kunci sama sekali.")

for geser in range(26):
    calon = caesar(terenkripsi, -geser)
    tanda = "  <-- kunci benar" if geser == kunci_caesar else ""
    tulis(f"  geser {geser:2d}: {calon[:34]:<34}{tanda}")

tulis("")
tulis("Mata manusia langsung menemukan baris yang 'bermakna'. Komputer bisa")
tulis("melakukannya otomatis dengan memberi skor setiap calon (lihat bagian 3).")


# ============================================================
tulis("\n=== 3. Pemberian skor otomatis ===")
tulis("Skor = jumlah kemunculan kata umum Indonesia/Inggris yang ditemukan.")
tulis("Semakin banyak kata yang cocok, semakin besar kemungkinan kunci benar.")

KATA_UMUM = {
    "yang", "dan", "di", "ke", "dari", "untuk", "dengan", "pada", "ini", "itu",
    "tidak", "akan", "sudah", "bisa", "ada", "kota", "saat", "masih", "tiba",
    "serangan", "fajar", "tidur", "pagi", "malam", "rumah", "jalan", "orang",
    "kamu", "saya", "kami", "mereka", "hari", "tahun", "waktu", "besar",
    "the", "and", "of", "to", "in", "is", "that", "attack", "dawn", "city",
}


def skor_kata(teks: str) -> int:
    """Memberi skor berdasarkan kata umum yang muncul di teks."""
    kata = re.findall(r"[a-z]+", teks.lower())
    skor = 0
    for k in kata:
        if k in KATA_UMUM:
            skor += len(k)
    return skor


peringkat = sorted(
    ((skor_kata(caesar(terenkripsi, -g)), g) for g in range(26)),
    reverse=True,
)
tulis("5 calon teratas berdasarkan skor kata:")
for skor, geser in peringkat[:5]:
    tulis(f"  geser {geser:2d} | skor {skor:3d} | {caesar(terenkripsi, -geser)[:40]}")
tulis(f"Kunci tertebak: {peringkat[0][1]}")


# ============================================================
tulis("\n=== 4. Frequency analysis sederhana ===")
tulis("Dalam bahasa Indonesia, huruf paling sering adalah 'A', lalu 'N'/'E'.")
tulis("Pada cipher Caesar, peringkat frekuensi TIDAK berubah, hanya bergeser.")
tulis("Jadi: huruf tersering di ciphertext - huruf tersering di bahasa biasa")
tulis("= perkiraan nilai geser.")


def frekuensi_huruf(teks: str) -> Counter:
    """Menghitung frekuensi setiap huruf alfabet (tanpa membedakan kapital)."""
    return Counter(c for c in teks.lower() if c.isascii() and c.isalpha())


frekuensi = frekuensi_huruf(terenkripsi)
tulis("Huruf tersering di ciphertext: " + ", ".join(
    f"{h.upper()}={n}" for h, n in frekuensi.most_common(5)
))

huruf_teratas = frekuensi.most_common(1)[0][0]
for asumsi in ("a", "e"):
    dugaan = (ord(huruf_teratas) - ord(asumsi)) % 26
    tulis(f"Jika '{huruf_teratas.upper()}' sebenarnya '{asumsi.upper()}' "
          f"-> geser {dugaan}: {caesar(terenkripsi, -dugaan)[:40]}")
tulis("Hasil dengan asumsi 'a' langsung terbaca sebagai kalimat yang benar.")


# ============================================================
tulis("\n=== 5. Cipher Vigenere ===")
tulis("Ide: Caesar dengan geser yang berubah tiap huruf sesuai kunci kata.")
tulis("Kunci diulang sepanjang plaintext. Contoh kunci 'KUNCI' -> geser K=10,")
tulis("U=20, N=13, C=2, I=8, lalu kembali ke K.")


def vigenere(teks: str, kunci: str) -> str:
    """Enkripsi/dekripsi Vigenere. Huruf non-alfabet tidak memajukan kunci."""
    kunci_bersih = [ord(k.lower()) - ord("a") for k in kunci if k.isalpha()]
    if not kunci_bersih:
        raise ValueError("Kunci Vigenere harus mengandung minimal satu huruf")

    hasil = []
    indeks_kunci = 0
    for huruf in teks:
        if huruf.isascii() and huruf.isalpha():
            basis = ord("A") if huruf.isupper() else ord("a")
            geser = kunci_bersih[indeks_kunci % len(kunci_bersih)]
            posisi = (ord(huruf) - basis + geser) % 26
            hasil.append(chr(posisi + basis))
            indeks_kunci += 1
        else:
            hasil.append(huruf)
    return "".join(hasil)


def vigenere_dekripsi(teks: str, kunci: str) -> str:
    """Dekripsi = Vigenere dengan geser dibalik (26 - geser)."""
    kunci_bersih = [ord(k.lower()) - ord("a") for k in kunci if k.isalpha()]
    hasil = []
    indeks_kunci = 0
    for huruf in teks:
        if huruf.isascii() and huruf.isalpha():
            basis = ord("A") if huruf.isupper() else ord("a")
            geser = kunci_bersih[indeks_kunci % len(kunci_bersih)]
            posisi = (ord(huruf) - basis - geser) % 26
            hasil.append(chr(posisi + basis))
            indeks_kunci += 1
        else:
            hasil.append(huruf)
    return "".join(hasil)


paragraf = (
    "Keamanan informasi bukan hanya soal algoritma enkripsi yang kuat. "
    "Banyak kebocoran data terjadi karena kunci disimpan di tempat yang salah, "
    "kata sandi dipakai ulang, dan pembaruan sistem ditunda terlalu lama. "
    "Latihan rutin dan pencatatan kejadian membantu tim merespons insiden "
    "dengan tenang dan terukur."
)
kunci_vigenere = "KUNCI"

ct_vigenere = vigenere(paragraf, kunci_vigenere)
pt_vigenere = vigenere_dekripsi(ct_vigenere, kunci_vigenere)

tulis(f"Plaintext  : {paragraf}")
tulis(f"Kunci      : {kunci_vigenere}")
tulis(f"Ciphertext : {ct_vigenere}")
tulis(f"Dekripsi   : {pt_vigenere}")
tulis(f"Utuh?      : {pt_vigenere == paragraf}")


# ============================================================
tulis("\n=== 6. Indeks koinsiden (index of coincidence) ===")
tulis("Ukuran kerataan distribusi huruf. Nilai tinggi = distribusi mirip")
tulis("bahasa asli; nilai rendah = huruf sudah 'diratakan' oleh cipher.")
tulis("Rumus: jumlah n(n-1) tiap huruf dibagi N(N-1).")


def indeks_koinsiden(teks: str) -> float:
    """Menghitung index of coincidence dari huruf alfabet pada teks."""
    huruf = [c.lower() for c in teks if c.isascii() and c.isalpha()]
    n = len(huruf)
    if n < 2:
        return 0.0
    jumlah = sum(v * (v - 1) for v in Counter(huruf).values())
    return jumlah / (n * (n - 1))


ioc_asli = indeks_koinsiden(paragraf)
ioc_caesar = indeks_koinsiden(caesar(paragraf, 7))
ioc_vigenere = indeks_koinsiden(ct_vigenere)

tulis(f"Plaintext       : {ioc_asli:.4f}  (acuan bahasa Indonesia sekitar 0,07-0,08)")
tulis(f"Caesar (geser 7): {ioc_caesar:.4f}  (sama dengan plaintext: hanya bergeser)")
tulis(f"Vigenere        : {ioc_vigenere:.4f}  (turun, mendekati acak 0,038)")
tulis("")
tulis("Penurunan IoC pada Vigenere terjadi karena satu huruf plaintext bisa")
tulis("menjadi huruf ciphertext yang berbeda-beda. Ini menyulitkan frequency")
tulis("analysis naif, tetapi belum tentu cukup untuk menahan analisis lanjutan.")


# ============================================================
tulis("\n=== 7. Kenapa cipher klasik tidak aman? ===")
tulis("  1. Ruang kunci terlalu kecil: Caesar 26, Vigenere sangat terbatas.")
tulis("  2. Struktur bahasa tetap bocor: frekuensi huruf, pola kata, IoC.")
tulis("  3. Vigenere bisa dipecah dengan Kasiski/friedman untuk menemukan")
tulis("     panjang kunci, lalu tiap kolom dipecah seperti Caesar terpisah.")
tulis("  4. Tidak ada integritas: ciphertext bisa diubah tanpa terdeteksi.")
tulis("  5. Semua operasi hanya substitusi, tidak ada difusi antar-huruf.")
tulis("")
tulis("Untuk data nyata gunakan AES-GCM, ChaCha20-Poly1305, atau Fernet")
tulis("(lihat 02_enkripsi_simetris.py). Cipher klasik hanya untuk puzzle.")


# ============================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)
path_output = os.path.join(OUTPUT_DIR, "03_hasil_cipher.txt")
with open(path_output, "w", encoding="utf-8") as berkas:
    berkas.write("\n".join(catatan) + "\n")

print()
print("Catatan lengkap disimpan di:")
print(" ", path_output)
