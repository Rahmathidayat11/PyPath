"""
PROYEK AKHIR 04 - PASSWORD VAULT
File: test_vault.py - unit test modul crypto dan brankas

Tujuan:
1. Menguji KDF, enkripsi/dekripsi, dan HMAC tanpa bergantung pada berkas.
2. Menguji siklus hidup vault: simpan, buka, verifikasi, ubah, hapus.
3. Memastikan password salah dan berkas yang diruksak ditolak dengan benar.

Cara menjalankan (dari folder ini):
    python test_vault.py
    python -m unittest discover -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from crypto import (  # noqa: E402
    PANJANG_KUNCI,
    acak_byte,
    buat_verifier,
    cek_verifier,
    dekripsi,
    enkripsi,
    hitung_tag,
    pisahkan_kunci,
    turunkan_kunci,
    verifikasi_tag,
)
from vault import (  # noqa: E402
    IntegritasError,
    PasswordSalah,
    Vault,
    VaultError,
)

ITERASI_CEPAT = 1_000  # cukup untuk test, jauh lebih cepat dari nilai produksi
MASTER = "master-test-123"
NONCE = b"nonce-uji-16byte"


class TestCrypto(unittest.TestCase):
    def test_turunkan_kunci_deterministik(self):
        salt = b"salt-uji-16-byte"
        a = turunkan_kunci(MASTER, salt, ITERASI_CEPAT)
        b = turunkan_kunci(MASTER, salt, ITERASI_CEPAT)
        self.assertEqual(a, b)
        self.assertEqual(len(a), PANJANG_KUNCI)

    def test_salt_berbeda_menghasilkan_kunci_berbeda(self):
        a = turunkan_kunci(MASTER, b"salt-uji-aaaaaaaa", ITERASI_CEPAT)
        b = turunkan_kunci(MASTER, b"salt-uji-bbbbbbbb", ITERASI_CEPAT)
        self.assertNotEqual(a, b)

    def test_master_kosong_salt_pendek_iterasi_nol_ditolak(self):
        with self.subTest(kasus="master kosong"):
            with self.assertRaises(ValueError):
                turunkan_kunci("", b"salt-uji-16-byte", ITERASI_CEPAT)
        with self.subTest(kasus="salt pendek"):
            with self.assertRaises(ValueError):
                turunkan_kunci(MASTER, b"pendek", ITERASI_CEPAT)
        with self.subTest(kasus="iterasi nol"):
            with self.assertRaises(ValueError):
                turunkan_kunci(MASTER, b"salt-uji-16-byte", 0)

    def test_pisahkan_kunci(self):
        kunci = acak_byte(PANJANG_KUNCI)
        enkripsi_key, mac_key = pisahkan_kunci(kunci)
        self.assertEqual(len(enkripsi_key), 32)
        self.assertEqual(len(mac_key), 32)
        self.assertEqual(enkripsi_key + mac_key, kunci)
        with self.assertRaises(ValueError):
            pisahkan_kunci(b"pendek")

    def test_enkripsi_dekripsi_bolak_balik(self):
        kunci = acak_byte(32)
        data = "Password rahasia: p@ss-123".encode("utf-8")
        cipher = enkripsi(kunci, NONCE, data)
        self.assertNotEqual(cipher, data)
        self.assertEqual(dekripsi(kunci, NONCE, cipher), data)

    def test_nonce_atau_kunci_berbeda_menghasilkan_cipher_berbeda(self):
        kunci = acak_byte(32)
        data = b"data yang sama"
        cipher1 = enkripsi(kunci, NONCE, data)
        cipher2 = enkripsi(kunci, b"nonce-lain-16byt", data)
        cipher3 = enkripsi(acak_byte(32), NONCE, data)
        self.assertNotEqual(cipher1, cipher2)
        self.assertNotEqual(cipher1, cipher3)

    def test_enkripsi_butuh_kunci_dan_nonce(self):
        with self.assertRaises(ValueError):
            enkripsi(b"", NONCE, b"x")
        with self.assertRaises(ValueError):
            enkripsi(b"kunci", b"", b"x")

    def test_hmac_mendeteksi_perubahan(self):
        kunci_mac = acak_byte(32)
        data = b"ciphertext"
        tag = hitung_tag(kunci_mac, NONCE, data)
        self.assertTrue(verifikasi_tag(kunci_mac, NONCE, data, tag))
        self.assertFalse(verifikasi_tag(kunci_mac, NONCE, data + b"x", tag))
        self.assertFalse(verifikasi_tag(kunci_mac, b"nonce-lain-16byt", data, tag))
        self.assertFalse(verifikasi_tag(kunci_mac, NONCE, data, "0" * 64))

    def test_verifier_hanya_cocok_dengan_kunci_mac_yang_sama(self):
        kunci_mac = acak_byte(32)
        verifier = buat_verifier(kunci_mac)
        self.assertTrue(cek_verifier(kunci_mac, verifier))
        self.assertFalse(cek_verifier(acak_byte(32), verifier))


class TestVault(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self._tmp.name)
        self.berkas = self.folder / "vault.json"

    def tearDown(self):
        self._tmp.cleanup()

    def _vault_baru(self, master: str = MASTER) -> Vault:
        vault = Vault(self.berkas, master, iterasi=ITERASI_CEPAT)
        vault.tambah("GitHub", "budi.dev", "rahasia-github")
        vault.tambah("Email", "budi@example.com", "rahasia-email")
        return vault

    def test_vault_baru_kosong_dan_belum_menulis_berkas(self):
        vault = Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)
        self.assertEqual(len(vault), 0)
        self.assertEqual(vault.daftar(), [])
        self.assertFalse(self.berkas.exists())

    def test_simpan_terenkripsi_di_berkas(self):
        vault = self._vault_baru()
        self.assertTrue(self.berkas.exists())
        mentah = self.berkas.read_text(encoding="utf-8")
        self.assertNotIn("rahasia-github", mentah)
        self.assertNotIn("budi.dev", mentah)
        data = json.loads(mentah)
        for kunci in ("versi", "kdf", "iterasi", "salt", "nonce", "data", "hmac", "verifier"):
            self.assertIn(kunci, data)
        self.assertEqual(data["kdf"], "pbkdf2-hmac-sha256")

    def test_buka_dengan_password_benar(self):
        self._vault_baru()
        vault = Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)
        self.assertEqual(len(vault), 2)
        entri = vault.ambil("github")  # pencarian tidak peka huruf besar/kecil
        self.assertEqual(entri["layanan"], "GitHub")
        self.assertEqual(entri["username"], "budi.dev")
        self.assertEqual(entri["password"], "rahasia-github")

    def test_password_salah_ditolak(self):
        self._vault_baru()
        with self.assertRaises(PasswordSalah):
            Vault(self.berkas, "password-salah-999", iterasi=ITERASI_CEPAT)

    def test_master_terlalu_pendek_ditolak(self):
        with self.assertRaises(ValueError):
            Vault(self.berkas, "pendek", iterasi=ITERASI_CEPAT)

    def test_tambah_duplikat_ditolak(self):
        self._vault_baru()
        vault = Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)
        with self.assertRaises(ValueError):
            vault.tambah("github", "lain", "sandi-lain")

    def test_input_kosong_ditolak(self):
        vault = Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)
        with self.subTest(field="layanan"):
            with self.assertRaises(ValueError):
                vault.tambah("   ", "user", "sandi")
        with self.subTest(field="username"):
            with self.assertRaises(ValueError):
                vault.tambah("Layanan", "  ", "sandi")
        with self.subTest(field="password"):
            with self.assertRaises(ValueError):
                vault.tambah("Layanan", "user", "")

    def test_ambil_dan_hapus(self):
        vault = self._vault_baru()
        vault.hapus("Email")
        self.assertEqual(len(vault), 1)
        with self.assertRaises(KeyError):
            vault.ambil("Email")
        with self.assertRaises(KeyError):
            vault.hapus("Email")

        # Perubahan harus ikut tersimpan ke berkas.
        vault_lagi = Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)
        self.assertEqual(len(vault_lagi), 1)
        self.assertEqual(vault_lagi.ambil("GitHub")["password"], "rahasia-github")

    def test_daftar_terurut_tanpa_password(self):
        vault = Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)
        vault.tambah("Zul", "zul", "sandi-z")
        vault.tambah("andi", "andi", "sandi-a")
        daftar = vault.daftar()
        self.assertEqual([e["layanan"] for e in daftar], ["andi", "Zul"])
        for entri in daftar:
            self.assertNotIn("password", entri)

    def test_tamper_ciphertext_terdeteksi(self):
        self._vault_baru()
        data = json.loads(self.berkas.read_text(encoding="utf-8"))
        hex_asli = data["data"]
        data["data"] = ("00" if hex_asli[:2] != "00" else "01") + hex_asli[2:]
        self.berkas.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(IntegritasError):
            Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)

    def test_tamper_hmac_terdeteksi(self):
        self._vault_baru()
        data = json.loads(self.berkas.read_text(encoding="utf-8"))
        data["hmac"] = "0" * 64
        self.berkas.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(IntegritasError):
            Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)

    def test_berkas_bukan_json_ditolak(self):
        self.berkas.write_text("bukan json", encoding="utf-8")
        with self.assertRaises(VaultError):
            Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)

    def test_struktur_berkas_tidak_lengkap_ditolak(self):
        self.berkas.write_text(json.dumps({"versi": 1}), encoding="utf-8")
        with self.assertRaises(VaultError):
            Vault(self.berkas, MASTER, iterasi=ITERASI_CEPAT)

    def test_salt_berbeda_untuk_vault_berbeda(self):
        self._vault_baru()
        salt_a = json.loads(self.berkas.read_text(encoding="utf-8"))["salt"]

        lain = self.folder / "vault2.json"
        vault = Vault(lain, MASTER, iterasi=ITERASI_CEPAT)
        vault.tambah("X", "x", "sandi-x")
        salt_b = json.loads(lain.read_text(encoding="utf-8"))["salt"]
        self.assertNotEqual(salt_a, salt_b)

    def test_tidak_ada_berkas_sementara_tertinggal(self):
        self._vault_baru()
        sisa = [p.name for p in self.folder.iterdir() if p.name.startswith(".tmp_vault_")]
        self.assertEqual(sisa, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
