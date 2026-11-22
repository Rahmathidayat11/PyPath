"""
PROYEK AKHIR 04 - PASSWORD VAULT
File: main.py - entry point (demo otomatis / mode interaktif)

Tujuan:
1. Menunjukkan siklus penuh: buat vault, simpan 3 kredensial, buka kembali.
2. Membuktikan password salah ditolak (PasswordSalah) dan berkas yang
   dimodifikasi terdeteksi (IntegritasError).
3. Memperlihatkan isi berkas yang tersimpan benar-benar terenkripsi.
4. Menyediakan mode --interactive untuk mencoba menyimpan kredensial sendiri.

Cara menjalankan (dari folder ini):
    python main.py                 -> demo (default, memakai folder sementara)
    python main.py --demo          -> demo eksplisit
    python main.py --interactive   -> brankas nyata di data/vault.json

Peringatan: ini proyek edukasi, bukan password manager untuk data sungguhan.
"""

from __future__ import annotations

import argparse
import getpass
import json
import sys
import tempfile
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from vault import (  # noqa: E402
    IntegritasError,
    PasswordSalah,
    Vault,
    VaultError,
)

MASTER_DEMO = "kunci-utama-2026"


def jalankan_test() -> bool:
    suite = unittest.TestLoader().discover(str(BASE_DIR), pattern="test_*.py")
    hasil = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)
    return hasil.wasSuccessful()


def _rusak_data(berkas: Path) -> None:
    """Ubah satu byte ciphertext agar HMAC tidak cocok (simulasi tampering)."""
    data = json.loads(berkas.read_text(encoding="utf-8"))
    hex_asli = data["data"]
    byte_baru = "00" if hex_asli[:2] != "00" else "01"
    data["data"] = byte_baru + hex_asli[2:]
    berkas.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def jalankan_demo() -> int:
    print("=== DEMO PASSWORD VAULT (EDUKASI) ===\n")
    with tempfile.TemporaryDirectory() as tmp:
        berkas = Path(tmp) / "vault.json"

        print("1) Buat vault baru dan simpan 3 kredensial")
        vault = Vault(berkas, MASTER_DEMO)
        vault.tambah("GitHub", "budi.dev", "rahasia-github-123")
        vault.tambah("Email", "budi@example.com", "sandi-email-456")
        vault.tambah("Database", "admin", "db-pass-789")
        for entri in vault.daftar():
            print(f"   {entri['layanan']:<10} {entri['username']}")
        print(f"   Total entri: {len(vault)}")

        mentah = berkas.read_text(encoding="utf-8")
        print("\n2) Isi berkas di disk (rahasia tidak terlihat):")
        tersimpan = json.loads(mentah)
        print(f"   kdf     : {tersimpan['kdf']} ({tersimpan['iterasi']} iterasi)")
        print(f"   salt    : {tersimpan['salt'][:24]}...")
        print(f"   nonce   : {tersimpan['nonce'][:24]}...")
        print(f"   data    : {tersimpan['data'][:48]}...")
        print(f"   hmac    : {tersimpan['hmac'][:24]}...")
        for bocor in ("rahasia-github-123", "sandi-email-456", "db-pass-789"):
            assert bocor not in mentah, "password bocor di berkas!"
        print("   Password asli tidak ditemukan di berkas: OK")

        print("\n3) Buka dengan master password BENAR")
        vault_benar = Vault(berkas, MASTER_DEMO)
        for nama in ("GitHub", "Email", "Database"):
            entri = vault_benar.ambil(nama)
            print(f"   {entri['layanan']:<10} {entri['username']:<22} {entri['password']}")

        print("\n4) Buka dengan master password SALAH")
        try:
            Vault(berkas, "password-asal-asalan")
            print("   TIDAK TERDUGA: password salah diterima")
            return 1
        except PasswordSalah as e:
            print(f"   Ditolak: {e}")

        print("\n5) Berkas diubah dari luar (1 byte ciphertext)")
        _rusak_data(berkas)
        try:
            Vault(berkas, MASTER_DEMO)
            print("   TIDAK TERDUGA: kerusakan tidak terdeteksi")
            return 1
        except IntegritasError as e:
            print(f"   Terdeteksi: {e}")

    print("\nBerkas demo di folder sementara sudah dihapus.")
    print("\nMenjalankan unit test proyek ini...\n")
    ok = jalankan_test()
    print("\nUnit test:", "LULUS" if ok else "GAGAL")
    print("Coba manual: python main.py --interactive")
    return 0 if ok else 1


def jalankan_interaktif() -> int:
    """Mode nyata: brankas di data/vault.json dengan perintah sederhana."""
    berkas = BASE_DIR / "data" / "vault.json"
    master = getpass.getpass("Master password: ")
    try:
        vault = Vault(berkas, master)
    except VaultError as e:
        print(f"Gagal membuka vault: {e}")
        return 1

    print(f"Vault: {berkas} ({len(vault)} entri)")
    print("Perintah: daftar | tambah | ambil <layanan> | hapus <layanan> | keluar")
    while True:
        try:
            baris = input("vault> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not baris:
            continue
        perintah, _, argumen = baris.partition(" ")
        perintah = perintah.lower()
        try:
            if perintah in ("keluar", "exit", "quit"):
                break
            if perintah == "daftar":
                for entri in vault.daftar():
                    print(f"  {entri['layanan']:<12} {entri['username']}")
            elif perintah == "tambah":
                layanan = input("  layanan : ").strip()
                username = input("  username: ").strip()
                password = getpass.getpass("  password: ")
                vault.tambah(layanan, username, password)
                print("  Tersimpan.")
            elif perintah == "ambil":
                entri = vault.ambil(argumen)
                print(f"  {entri['layanan']}: {entri['username']} / {entri['password']}")
            elif perintah == "hapus":
                vault.hapus(argumen)
                print("  Terhapus.")
            else:
                print("  Perintah tidak dikenal.")
        except (VaultError, ValueError, KeyError) as e:
            print(f"  Error: {e}")
    print("Selesai. Isi vault tetap terenkripsi di disk.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Password vault edukasi berbasis stdlib.")
    parser.add_argument("--demo", action="store_true", help="jalankan demo otomatis (default)")
    parser.add_argument(
        "--interactive", action="store_true", help="buka vault nyata secara interaktif"
    )
    args = parser.parse_args(argv)

    if args.interactive:
        return jalankan_interaktif()
    return jalankan_demo()


if __name__ == "__main__":
    raise SystemExit(main())
