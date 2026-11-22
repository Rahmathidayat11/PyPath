"""
MODUL 03 - BACKEND PYTHON
File 02: Database SQLite (CRUD, query berparameter, transaksi)

Tujuan:
1. Membuat tabel dan melakukan CRUD dengan modul sqlite3.
2. Memakai query berparameter (?) agar aman dari SQL injection.
3. Memahami commit, rollback, dan row_factory.
4. Membersihkan file database sementara setelah selesai.

Cara menjalankan:
    python 02_sqlite_crud.py

File database dibuat di folder _output lalu dihapus lagi di akhir.
"""

import sqlite3
from pathlib import Path

BASE = Path(__file__).parent / "_output"
BASE.mkdir(exist_ok=True)
DB = BASE / "latihan_backend.sqlite3"

# Mulai dari kondisi bersih supaya hasil print selalu sama
if DB.exists():
    DB.unlink()

koneksi = sqlite3.connect(DB)
# row_factory membuat hasil query bisa diakses lewat nama kolom
koneksi.row_factory = sqlite3.Row


def jumlah_baris():
    return koneksi.execute("SELECT COUNT(*) AS n FROM buku").fetchone()["n"]


try:
    # ============================================================
    print("=== Membuat tabel ===")
    # CHECK dan NOT NULL adalah lapisan pengaman pertama di level database
    koneksi.execute(
        """
        CREATE TABLE IF NOT EXISTS buku (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            judul  TEXT    NOT NULL,
            penulis TEXT   NOT NULL,
            tahun  INTEGER NOT NULL CHECK (tahun BETWEEN 1000 AND 2100),
            stok   INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    koneksi.execute("CREATE INDEX IF NOT EXISTS idx_buku_penulis ON buku (penulis)")
    koneksi.commit()
    kolom = [baris["name"] for baris in koneksi.execute("PRAGMA table_info(buku)")]
    print("  tabel 'buku' siap dengan kolom:", kolom)

    # ============================================================
    print("\n=== INSERT ===")
    # executemany: banyak baris sekaligus
    koneksi.executemany(
        "INSERT INTO buku (judul, penulis, tahun, stok) VALUES (?, ?, ?, ?)",
        [
            ("Belajar Python", "Budi", 2023, 5),
            ("Backend Modern", "Sari", 2024, 3),
            ("SQL untuk Pemula", "Andi", 2022, 7),
        ],
    )
    koneksi.commit()

    kursor = koneksi.execute(
        "INSERT INTO buku (judul, penulis, tahun, stok) VALUES (?, ?, ?, ?)",
        ("Clean Code", "Robert Martin", 2008, 2),
    )
    koneksi.commit()
    print(f"  lastrowid: {kursor.lastrowid} | rowcount: {kursor.rowcount} | total: {jumlah_baris()}")

    # ============================================================
    print("\n=== SELECT semua (row_factory) ===")
    for baris in koneksi.execute("SELECT id, judul, penulis, tahun, stok FROM buku ORDER BY id"):
        print(f"  id={baris['id']} | {baris['judul']:<20} | {baris['penulis']:<15} | {baris['tahun']} | stok={baris['stok']}")
    print("  dict(baris) contoh:", dict(koneksi.execute("SELECT * FROM buku WHERE id = 1").fetchone()))

    # ============================================================
    print("\n=== SELECT dengan parameter (?) ===")
    tahun_min = 2023
    pola = "%Python%"
    hasil = koneksi.execute(
        "SELECT id, judul, tahun FROM buku WHERE tahun >= ? AND judul LIKE ? ORDER BY tahun",
        (tahun_min, pola),
    ).fetchall()
    print(f"  tahun >= {tahun_min} dan judul LIKE {pola!r}:")
    for baris in hasil:
        print("   ", dict(baris))

    # ============================================================
    print("\n=== UPDATE ===")
    kursor = koneksi.execute("UPDATE buku SET stok = stok + ? WHERE judul = ?", (10, "Belajar Python"))
    koneksi.commit()
    print("  baris terpengaruh:", kursor.rowcount)
    baris = koneksi.execute("SELECT judul, stok FROM buku WHERE judul = ?", ("Belajar Python",)).fetchone()
    print("  stok setelah update:", dict(baris))

    # ============================================================
    print("\n=== DELETE ===")
    kursor = koneksi.execute("DELETE FROM buku WHERE id = ?", (4,))
    koneksi.commit()
    print("  baris terhapus:", kursor.rowcount, "| total sekarang:", jumlah_baris())

    # ============================================================
    print("\n=== Transaksi (commit / rollback) ===")
    # 'with koneksi' otomatis commit bila tidak ada error, rollback bila error.
    try:
        with koneksi:
            koneksi.execute(
                "INSERT INTO buku (judul, penulis, tahun, stok) VALUES (?, ?, ?, ?)",
                ("Buku Transaksi 1", "Sistem", 2024, 1),
            )
            koneksi.execute(
                "INSERT INTO buku (judul, penulis, tahun, stok) VALUES (?, ?, ?, ?)",
                ("Buku Transaksi 2", "Sistem", 2025, 1),
            )
        print("  transaksi sukses, total baris:", jumlah_baris())
    except sqlite3.Error as e:
        print("  transaksi gagal:", e)

    jumlah_sebelum = jumlah_baris()
    try:
        with koneksi:
            koneksi.execute(
                "INSERT INTO buku (judul, penulis, tahun, stok) VALUES (?, ?, ?, ?)",
                ("Buku Dibatalkan", "Sistem", 2026, 1),
            )
            raise RuntimeError("contoh kegagalan di tengah transaksi")
    except RuntimeError as e:
        print("  transaksi dibatalkan:", e)
    jumlah_sesudah = jumlah_baris()
    print(f"  jumlah sebelum={jumlah_sebelum} sesudah={jumlah_sesudah} | rollback bekerja: {jumlah_sebelum == jumlah_sesudah}")

    # ============================================================
    print("\n=== Query berparameter mencegah SQL injection ===")
    jahat = "'; DROP TABLE buku; --"
    # Nilai 'jahat' diperlakukan sebagai DATA, bukan bagian dari perintah SQL.
    jumlah_cocok = koneksi.execute("SELECT COUNT(*) AS n FROM buku WHERE judul = ?", (jahat,)).fetchone()["n"]
    tabel_ada = koneksi.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'buku'"
    ).fetchone() is not None
    print(f"  pencarian input jahat menghasilkan {jumlah_cocok} baris")
    print(f"  tabel 'buku' masih ada: {tabel_ada}")
    print("  Bandingkan dengan f-string SQL: itu yang membuat injeksi berbahaya.")

    # ============================================================
    print("\n=== Metadata database ===")
    daftar_tabel = [
        baris["name"]
        for baris in koneksi.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        )
    ]
    print("  tabel:", daftar_tabel)
    print("  indeks:", [
        baris["name"]
        for baris in koneksi.execute("SELECT name FROM sqlite_master WHERE type = 'index' AND tbl_name = 'buku'")
    ])

    # ============================================================
    print("\n=== row_factory: tuple vs sqlite3.Row ===")
    koneksi.row_factory = None
    tanpa_row = koneksi.execute("SELECT id, judul FROM buku ORDER BY id LIMIT 1").fetchone()
    koneksi.row_factory = sqlite3.Row
    dengan_row = koneksi.execute("SELECT id, judul FROM buku ORDER BY id LIMIT 1").fetchone()
    print("  tanpa row_factory:", tanpa_row, "-> akses pakai indeks [0]")
    print("  dengan row_factory:", dict(dengan_row), "-> akses pakai nama kolom")

finally:
    # ============================================================
    # Bersihkan: koneksi harus ditutup dulu sebelum file bisa dihapus di Windows
    koneksi.close()
    if DB.exists():
        DB.unlink()
    try:
        BASE.rmdir()
    except OSError:
        pass
    print("\nFile database sementara dihapus:", not DB.exists())
