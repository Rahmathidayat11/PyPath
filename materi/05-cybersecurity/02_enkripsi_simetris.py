"""
MODUL 05 - CYBER SECURITY
File 02: Enkripsi Simetris (XOR stream cipher edukasi + Fernet)

Tujuan:
1. Memahami ide enkripsi simetris: satu kunci dipakai untuk enkripsi dan dekripsi.
2. Membuat stream cipher XOR berbasis kunci hanya dengan standard library.
3. Melihat tiga kelemahan fatal XOR sederhana:
   - kunci dipakai ulang (keystream reuse),
   - tidak ada autentikasi (data diubah tanpa terdeteksi),
   - kunci yang lemah/pendek mudah ditebak.
4. Membandingkan dengan Fernet (AES-128-CBC + HMAC-SHA256) yang
   aman, terautentikasi, dan menolak kunci salah.
5. Menangani error saat kunci salah atau ciphertext diubah.

Peringatan:
Materi ini untuk EDUKASI KEAMANAN. Kode XOR di file ini TIDAK AMAN untuk
produksi. Gunakan hanya pada sistem milik sendiri atau yang Anda punya izin
tertulis. Menyalahgunakan teknik ini pada sistem orang lain adalah ilegal.

Cara menjalankan:
    python 02_enkripsi_simetris.py

Opsional (demo Fernet):
    pip install cryptography
"""

import hashlib
import os
import secrets

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")

# Semua baris yang dicetak juga dikumpulkan untuk disimpan ke _output
catatan = []


def tulis(teks: str = "") -> None:
    """Cetak ke layar sekaligus catat ke daftar untuk file output."""
    print(teks)
    catatan.append(teks)


# ============================================================
tulis("=== 1. Konsep enkripsi simetris ===")
tulis("Enkripsi simetris = satu kunci untuk mengunci dan membuka pesan.")
tulis("")
tulis("  plaintext + kunci --> [ enkripsi ] --> ciphertext")
tulis("  ciphertext + kunci --> [ dekripsi ] --> plaintext")
tulis("")
tulis("Kunci harus tetap rahasia dan dibagikan lewat kanal aman (key exchange).")
tulis("Kelebihan: cepat, cocok untuk data besar. Kelemahan: distribusi kunci.")


# ============================================================
tulis("\n=== 2. Stream cipher XOR (edukasi, TIDAK aman untuk produksi) ===")
tulis("Kunci pendek diperluas menjadi keystream panjang lewat SHA-256 + counter.")
tulis("Ciphertext = plaintext XOR keystream. XOR bersifat simetris, jadi")
tulis("operasi yang sama dipakai untuk enkripsi maupun dekripsi.")


def keystream(kunci: bytes, panjang: int) -> bytes:
    """Memperluas kunci menjadi keystream sepanjang data (SHA-256 + counter)."""
    blok = bytearray()
    counter = 0
    while len(blok) < panjang:
        counter_bytes = counter.to_bytes(8, "big")
        blok.extend(hashlib.sha256(kunci + counter_bytes).digest())
        counter += 1
    return bytes(blok[:panjang])


def xor_cipher(data: bytes, kunci: bytes) -> bytes:
    """Enkripsi/dekripsi XOR: ciphertext = data XOR keystream."""
    aliran = keystream(kunci, len(data))
    return bytes(a ^ b for a, b in zip(data, aliran))


kunci_demo = b"kunci-demo-modul05"
pesan = b"Transfer 1250000 ke rekening 1234567890"

ciphertext = xor_cipher(pesan, kunci_demo)
kembali = xor_cipher(ciphertext, kunci_demo)

tulis(f"Kunci      : {kunci_demo.decode()!r} ({len(kunci_demo)} byte)")
tulis(f"Plaintext  : {pesan.decode()}")
tulis(f"Ciphertext : {ciphertext.hex()}")
tulis(f"Dekripsi    : {kembali.decode()}")
tulis(f"Utuh?       : {kembali == pesan}")


# ============================================================
tulis("\n=== 3. Kelemahan A: keystream dipakai ulang ===")
tulis("Enkripsi dua pesan dengan kunci yang sama, lalu XOR kedua ciphertext.")
tulis("Hasilnya = XOR kedua plaintext, sehingga kunci saling menghapus.")

pesan_a = b"Transfer 1250000 ke rekening 1234567890"
pesan_b = b"Transfer 9000000 ke rekening 9999999999"

ct_a = xor_cipher(pesan_a, kunci_demo)
ct_b = xor_cipher(pesan_b, kunci_demo)
gabungan = bytes(x ^ y for x, y in zip(ct_a, ct_b))
pulih_b = bytes(x ^ y for x, y in zip(gabungan, pesan_a))

tulis(f"Plaintext A         : {pesan_a.decode()}")
tulis(f"Plaintext B         : {pesan_b.decode()}")
tulis(f"CT_A XOR CT_B       : {gabungan.hex()}")
tulis(f"Pulihkan B tanpa kunci: {pulih_b.decode()}")
tulis(f"Berhasil?           : {pulih_b == pesan_b}")
tulis("")
tulis("Penyerang yang tahu/menebak salah satu plaintext langsung mendapat")
tulis("plaintext lainnya. Ini sebabnya stream cipher wajib memakai nonce/IV")
tulis("unik dan tidak boleh mengulang keystream (one-time pad rule).")


# ============================================================
tulis("\n=== 4. Kelemahan B: tidak ada autentikasi ===")
tulis("Ubah satu byte ciphertext. Dekripsi tetap berjalan tanpa error,")
tulis("hanya hasilnya rusak. Tidak ada cara mendeteksi manipulasi.")

ct_diubah = bytearray(ciphertext)
ct_diubah[0] ^= 0x01
hasil_ubah = xor_cipher(bytes(ct_diubah), kunci_demo)

tulis(f"Ciphertext asli   : {ciphertext[:12].hex()}...")
tulis(f"Ciphertext diubah : {bytes(ct_diubah)[:12].hex()}... (byte pertama di-flip)")
tulis(f"Hasil dekripsi    : {hasil_ubah.decode(errors='replace')!r}")
tulis("Tidak ada exception sama sekali -> pesan rusak tetap 'diterima'.")
tulis("Solusi: tambahkan MAC/HMAC atau pakai mode AEAD (GCM, ChaCha20-Poly1305).")


# ============================================================
tulis("\n=== 5. Kelemahan C: kunci lemah mudah ditebak ===")
tulis("Kunci pendek/kata kamus bisa di-brute force. Bandingkan kunci lemah vs")
tulis("kunci acak 32 byte (256 bit) yang dibangkitkan secrets.token_bytes.")

kandidat = [b"123456", b"password", b"rahasia", b"kunci"]
tulis("Kandidat yang biasanya dicoba penyerang: " + ", ".join(k.decode() for k in kandidat))
tulis(f"Kunci demo kita ada di daftar? {'ya' if kunci_demo in kandidat else 'tidak (kebetulan)'}")
tulis("")
kunci_kuat = secrets.token_bytes(32)
tulis(f"Kunci acak 256 bit: {kunci_kuat.hex()}")
tulis("Ruang pencarian 2^256 kombinasi: tidak mungkin di-brute force.")
tulis("Kesimpulan: gunakan kunci acak, bukan frasa yang bisa ditebak.")


# ============================================================
tulis("\n=== 6. Pembanding aman: Fernet (AES + HMAC) ===")
tulis("Fernet = AES-128-CBC untuk kerahasiaan + HMAC-SHA256 untuk integritas.")
tulis("Format token menyimpan timestamp dan IV, jadi selalu berbeda tiap enkripsi.")

ADA_FERNET = True
try:
    from cryptography.fernet import Fernet, InvalidToken
except ImportError:
    ADA_FERNET = False

if not ADA_FERNET:
    tulis("")
    tulis("Modul 'cryptography' belum terpasang, jadi demo Fernet dilewati.")
    tulis("File ini tetap selesai dengan sukses memakai demo XOR di atas.")
    tulis("Untuk mencoba Fernet:")
    tulis("    pip install cryptography")
    tulis("lalu jalankan ulang:")
    tulis("    python 02_enkripsi_simetris.py")
else:
    kunci_fernet = Fernet.generate_key()
    f = Fernet(kunci_fernet)

    rahasia = "Nomor kartu: 4111-1111-1111-1111, PIN: 4321".encode()
    token = f.encrypt(rahasia)
    buka = f.decrypt(token)

    tulis("")
    tulis(f"Kunci Fernet : {kunci_fernet.decode()}")
    tulis(f"Plaintext    : {rahasia.decode()}")
    tulis(f"Token        : {token.decode()}")
    tulis(f"Dekripsi     : {buka.decode()}")
    tulis(f"Utuh?        : {buka == rahasia}")

    # Kunci berbeda -> error yang tertangani, bukan crash
    kunci_lain = Fernet.generate_key()
    f_lain = Fernet(kunci_lain)
    try:
        f_lain.decrypt(token)
        tulis("Salah kunci  : (tidak terduga) berhasil didekripsi")
    except InvalidToken:
        tulis("Salah kunci  : InvalidToken -> kunci salah ditolak dengan rapi")

    # Token diubah -> HMAC gagal, manipulasi terdeteksi
    rusak = bytearray(token)
    rusak[-1] ^= 0x01
    try:
        f.decrypt(bytes(rusak))
        tulis("Token diubah : (tidak terduga) tetap diterima")
    except InvalidToken:
        tulis("Token diubah : InvalidToken -> manipulasi terdeteksi (integritas terjaga)")

    tulis("")
    tulis("Perhatikan dua perbedaan penting dari XOR di atas:")
    tulis("  - kunci salah / data diubah SELALU melempar error (authenticated),")
    tulis("  - enkripsi plaintext yang sama dua kali menghasilkan token berbeda,")
    tulis("    karena IV dan timestamp ikut disertakan.")

    token_kedua = f.encrypt(rahasia)
    tulis(f"  enkripsi kedua berbeda? {token_kedua != token}")


# ============================================================
tulis("\n=== 7. Ringkasan ===")
tulis("  - Enkripsi simetris memakai satu kunci; distribusi kunci tetap masalah.")
tulis("  - XOR + SHA-256 hanyalah mainan edukasi: tanpa nonce, tanpa MAC.")
tulis("  - Keystream reuse = bencana; enkripsi harus selalu terautentikasi.")
tulis("  - Gunakan pustaka teruji (Fernet, AES-GCM) dan kunci acak 256 bit.")
tulis("  - Enkripsi bukan pengganti hashing password; keduanya beda tujuan.")


# ============================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)
path_output = os.path.join(OUTPUT_DIR, "02_hasil_enkripsi.txt")
with open(path_output, "w", encoding="utf-8") as berkas:
    berkas.write("\n".join(catatan) + "\n")

print()
print("Catatan lengkap disimpan di:")
print(" ", path_output)
