"""
MODUL 05 - CYBER SECURITY
File 11: Demo SQL Injection & XSS (versi rentan vs versi aman)

Tujuan:
1. Membuat "aplikasi rentan" lokal memakai sqlite3 di memori.
2. Membuktikan SQL Injection lewat query yang disusun dengan f-string.
3. Membuktikan XSS lewat komentar yang dirender tanpa escape.
4. Menunjukkan versi aman: parameterized query (?) dan html.escape().
5. Menjelaskan mitigasi untuk masing-masing kerentanan.

Peringatan:
Materi ini untuk EDUKASI. Aplikasi di sini palsu, berjalan di memori, dan
hanya menyerang dirinya sendiri. Jangan pernah menguji injeksi pada situs
atau sistem yang bukan milik Anda / tanpa izin tertulis. Melakukannya adalah
tindakan ilegal.

Cara menjalankan:
    python 11_web_vuln_demo.py
"""

import html
import json
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "_output")

DATA_USER = [
    (1, "budi", "kopi123", "user"),
    (2, "sari", "teh456", "user"),
    (3, "admin", "admin-rahasia", "admin"),
]


# ============================================================
print("PERINGATAN: materi edukasi. Hanya uji sistem milik sendiri atau yang")
print("Anda punya izin tertulis. Demo ini berjalan sepenuhnya di memori.\n")


# ============================================================
print("=== 1. Menyiapkan database contoh (sqlite3 in-memory) ===")


def siapkan_db():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE users ("
        "id INTEGER PRIMARY KEY, username TEXT UNIQUE, "
        "password TEXT, role TEXT)"
    )
    conn.executemany("INSERT INTO users VALUES (?, ?, ?, ?)", DATA_USER)
    conn.commit()
    return conn


conn = siapkan_db()
print("Tabel users:")
contoh_baris = conn.execute("SELECT id, username, role FROM users").fetchall()
for baris in contoh_baris:
    print(f"  id={baris[0]} username={baris[1]:<6} role={baris[2]}")
print("\nCatatan: password disimpan plaintext HANYA agar demo ini fokus pada")
print("injeksi. Penyimpanan password yang benar ada di file 01 (PBKDF2+salt).")


# ============================================================
print("\n=== 2. Login VERSI RENTAN (query disusun dengan f-string) ===")


def login_rentan(koneksi, username, password):
    """SENGAJA RENTAN: input pengguna ditempel langsung ke dalam SQL."""
    kueri = (
        f"SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    try:
        hasil = koneksi.execute(kueri).fetchall()
    except (sqlite3.Error, sqlite3.Warning) as err:
        # Beberapa injeksi multi-statement ditolak sqlite3 (bukan berarti aman)
        return None, kueri, f"error database: {err}"
    return hasil, kueri, None


# ============================================================
print("\n=== 3. Login VERSI AMAN (parameterized query dengan ?) ===")


def login_aman(koneksi, username, password):
    """AMAN: nilai dikirim terpisah sebagai parameter, tidak pernah jadi SQL."""
    kueri = (
        "SELECT id, username, role FROM users "
        "WHERE username = ? AND password = ?"
    )
    hasil = koneksi.execute(kueri, (username, password)).fetchall()
    return hasil, kueri, None


# ============================================================
print("\n=== 4. Perbandingan: login normal ===")

for username, password, keterangan in [
    ("budi", "kopi123", "kredensial benar"),
    ("budi", "salah", "password salah"),
]:
    print(f"\nSkenario: {keterangan} ({username} / {password})")
    hasil_r, kueri_r, _ = login_rentan(conn, username, password)
    hasil_a, _, _ = login_aman(conn, username, password)
    print(f"  Query rentan : {kueri_r}")
    print(f"  Rentan  -> {hasil_r if hasil_r else 'LOGIN GAGAL'}")
    print(f"  Aman    -> {hasil_a if hasil_a else 'LOGIN GAGAL'}")
    print("  Hasil sama-sama benar pada input normal.")


# ============================================================
print("\n=== 5. Serangan SQL Injection ===")

serangan = [
    ("' OR '1'='1' --", "apa-saja", "Bypass login sebagai user pertama"),
    ("admin' --", "apa-saja", "Login sebagai admin tanpa tahu password"),
    ("' UNION SELECT 999,'palsu','admin' --", "x",
     "Menyuntik baris palsu lewat UNION"),
    ("'; DROP TABLE users; --", "x", "Upaya menghapus tabel"),
]

for username, password, tujuan in serangan:
    print(f"\n[Serangan] {tujuan}")
    print(f"  Input username: {username}")

    hasil_r, kueri_r, err_r = login_rentan(conn, username, password)
    print(f"  Query rentan  : {kueri_r}")
    if err_r:
        print(f"  Rentan        : DITOLAK -> {err_r}")
    elif hasil_r:
        print(f"  Rentan        : BERHASIL MASUK -> {hasil_r}")
    else:
        print("  Rentan        : LOGIN GAGAL")

    hasil_a, kueri_a, _ = login_aman(conn, username, password)
    print(f"  Aman          : {'BERHASIL -> ' + str(hasil_a) if hasil_a else 'LOGIN GAGAL'}")
    print(f"  Alasan aman   : '{username}' diperlakukan sebagai teks biasa,")
    print("                  bukan bagian dari perintah SQL.")

sisa_tabel = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()
print(f"\nTabel yang masih ada: {[b[0] for b in sisa_tabel]}")
print("sqlite3 menolak banyak statement sekaligus, tetapi database lain")
print("(mis. MySQL dengan multi-statement) bisa benar-benar mengeksekusinya.")


# ============================================================
print("\n=== 6. XSS: komentar pengguna dirender ke HTML ===")


def render_rentan(komentar):
    """SENGAJA RENTAN: teks pengguna dimasukkan apa adanya ke HTML."""
    return f'<div class="komentar">{komentar}</div>'


def render_aman(komentar):
    """AMAN: karakter berbahaya diubah menjadi entitas HTML."""
    return f'<div class="komentar">{html.escape(komentar)}</div>'


payload_xss = [
    "<script>alert('XSS')</script>",
    "<img src=x onerror=alert(document.cookie)>",
    '" onmouseover="alert(1)',
]

for payload in payload_xss:
    print(f"\nInput komentar : {payload}")
    print(f"  Rentan -> {render_rentan(payload)}")
    print(f"  Aman   -> {render_aman(payload)}")

print()
print("Pada versi rentan, browser MENJALANKAN script tersebut. Penyerang bisa")
print("mencuri cookie sesi, mengubah tampilan, atau bertindak atas nama korban.")


# ============================================================
print("\n=== 7. Mitigasi ===")

mitigasi = [
    "SQL Injection:",
    "  - Selalu gunakan parameterized query / prepared statement (? atau %s).",
    "  - Jangan menyusun SQL dengan f-string, format(), atau konkatenasi.",
    "  - Batasi hak user database (jangan pakai root/sa untuk aplikasi).",
    "  - Validasi & batasi panjang input; tolak karakter tak wajar bila perlu.",
    "  - Pakai ORM yang menangani escaping, tapi tetap pahami query-nya.",
    "",
    "XSS:",
    "  - Escape output sesuai konteks (html.escape untuk body HTML).",
    "  - Gunakan Content-Security-Policy yang ketat (tanpa 'unsafe-inline').",
    "  - Set cookie dengan HttpOnly + Secure + SameSite.",
    "  - Jangan pernah memakai innerHTML / insertAdjacentHTML untuk input user.",
    "  - Sanitasi HTML dengan library tepercaya bila memang butuh rich text.",
]
for baris in mitigasi:
    print(baris)


# ============================================================
print("\n=== 8. Menyimpan laporan demo ===")

laporan = {
    "jumlah_user": len(DATA_USER),
    "skenario_normal": 2,
    "skenario_injeksi": len(serangan),
    "skenario_xss": len(payload_xss),
    "temuan": [
        "login_rentan: bypass autentikasi lewat ' OR '1'='1' --",
        "login_rentan: login sebagai admin lewat admin' --",
        "login_rentan: data palsu dapat disuntik lewat UNION",
        "render_rentan: script dari komentar dieksekusi browser",
    ],
    "perbaikan": [
        "parameterized query (?) pada login_aman",
        "html.escape() pada render_aman",
    ],
}

os.makedirs(OUTPUT_DIR, exist_ok=True)
PATH_LAPORAN = os.path.join(OUTPUT_DIR, "11_laporan_web_vuln.json")
with open(PATH_LAPORAN, "w", encoding="utf-8") as f:
    json.dump(laporan, f, indent=2, ensure_ascii=False)

conn.close()
print(f"Laporan disimpan: {PATH_LAPORAN}")
print("Kesimpulan: input pengguna SELALU tidak dipercaya. Escape di sisi output,")
print("parameterisasi di sisi query, dan jangan menampilkan error mentah ke user.")
