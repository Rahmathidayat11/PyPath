"""
PROYEK AKHIR 04 - PASSWORD VAULT
Modul: vault.py - brankas kredensial terenkripsi di satu berkas JSON

Struktur berkas (semua rahasia dalam bentuk hex):
    versi, kdf, iterasi, salt, nonce, data, hmac, verifier

Alur kerja:
1. Master password -> PBKDF2(salt, iterasi) -> kunci enkripsi + kunci MAC.
2. Entri {layanan: {username, password}} diubah ke JSON lalu dienkripsi XOR.
3. HMAC atas nonce + ciphertext disimpan untuk mendeteksi perubahan berkas.
4. `verifier` membedakan dua kegagalan: password salah vs berkas dirusak.

Peringatan: ini demo edukasi (lihat docstring crypto.py), bukan pengganti
password manager sungguhan.

Tujuan:
1. Melatih penyimpanan rahasia dengan format berkas yang eksplisit.
2. Membiasakan penulisan berkas secara atomik (tidak setengah jadi).
3. Memberi pesan kesalahan yang tepat: PasswordSalah vs IntegritasError.

Cara menjalankan:
    (modul ini dipakai oleh main.py; lihat: python main.py)
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path

from crypto import (
    ITERASI_DEFAULT,
    PANJANG_NONCE,
    PANJANG_SALT,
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

VERSI = 1
MASTER_MINIMAL = 8


class VaultError(Exception):
    """Kesalahan umum pada brankas."""


class PasswordSalah(VaultError):
    """Master password tidak cocok dengan verifier berkas."""


class IntegritasError(VaultError):
    """Berkas berubah setelah terakhir disimpan (HMAC tidak cocok)."""


def _tulis_atomik(path: Path, teks: str) -> None:
    """Tulis ke berkas sementara lalu os.replace agar tidak pernah setengah."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, nama_sementara = tempfile.mkstemp(
        dir=str(path.parent), prefix=".tmp_vault_", suffix=".json"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as berkas:
            berkas.write(teks)
            berkas.flush()
            os.fsync(berkas.fileno())
        os.replace(nama_sementara, path)
    except Exception:
        if os.path.exists(nama_sementara):
            os.unlink(nama_sementara)
        raise


class Vault:
    """Brankas kredensial; setiap perubahan langsung disimpan ke berkas."""

    def __init__(
        self,
        path: str | Path,
        master: str,
        iterasi: int = ITERASI_DEFAULT,
    ) -> None:
        if len(master) < MASTER_MINIMAL:
            raise ValueError(f"Master password minimal {MASTER_MINIMAL} karakter")
        self.path = Path(path)
        self.iterasi = iterasi
        self._master = master
        self._entri: dict[str, dict[str, str]] = {}
        if self.path.exists():
            self._muat()
        else:
            self._salt = acak_byte(PANJANG_SALT)
            kunci = turunkan_kunci(master, self._salt, self.iterasi)
            self._kunci_enkripsi, self._kunci_mac = pisahkan_kunci(kunci)

    # ---------------------------------------------------------- baca berkas
    def _muat(self) -> None:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            raise VaultError(f"File vault tidak bisa dibaca: {e}") from e
        try:
            salt = bytes.fromhex(data["salt"])
            nonce = bytes.fromhex(data["nonce"])
            cipher = bytes.fromhex(data["data"])
            tag = data["hmac"]
            verifier = data["verifier"]
            self.iterasi = int(data["iterasi"])
        except (KeyError, TypeError, ValueError) as e:
            raise VaultError("Struktur file vault tidak valid") from e

        kunci = turunkan_kunci(self._master, salt, self.iterasi)
        kunci_enkripsi, kunci_mac = pisahkan_kunci(kunci)

        if not cek_verifier(kunci_mac, verifier):
            raise PasswordSalah("Master password salah")
        if not verifikasi_tag(kunci_mac, nonce, cipher, tag):
            raise IntegritasError(
                "Integritas file vault rusak: HMAC tidak cocok dengan isi berkas"
            )

        try:
            isi = json.loads(dekripsi(kunci_enkripsi, nonce, cipher).decode("utf-8"))
            entri = isi["entri"]
            if not isinstance(entri, dict):
                raise TypeError("entri bukan objek")
        except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError) as e:
            raise IntegritasError("Isi vault tidak bisa didekripsi dengan benar") from e

        self._salt = salt
        self._kunci_enkripsi = kunci_enkripsi
        self._kunci_mac = kunci_mac
        self._entri = entri

    # ---------------------------------------------------------- tulis berkas
    def simpan(self) -> None:
        """Enkripsi seluruh entri lalu tulis ke berkas secara atomik."""
        payload = json.dumps(
            {"versi": VERSI, "entri": self._entri}, ensure_ascii=False, sort_keys=True
        ).encode("utf-8")
        nonce = acak_byte(PANJANG_NONCE)
        cipher = enkripsi(self._kunci_enkripsi, nonce, payload)
        berkas = {
            "versi": VERSI,
            "kdf": "pbkdf2-hmac-sha256",
            "iterasi": self.iterasi,
            "salt": self._salt.hex(),
            "nonce": nonce.hex(),
            "data": cipher.hex(),
            "hmac": hitung_tag(self._kunci_mac, nonce, cipher),
            "verifier": buat_verifier(self._kunci_mac),
        }
        _tulis_atomik(
            self.path, json.dumps(berkas, ensure_ascii=False, indent=2) + "\n"
        )

    # ---------------------------------------------------------- operasi entri
    def tambah(self, layanan: str, username: str, password: str) -> None:
        layanan = layanan.strip()
        username = username.strip()
        if not layanan:
            raise ValueError("Nama layanan tidak boleh kosong")
        if not username:
            raise ValueError("Username tidak boleh kosong")
        if not password:
            raise ValueError("Password tidak boleh kosong")
        if layanan.lower() in (k.lower() for k in self._entri):
            raise ValueError(f"Layanan '{layanan}' sudah ada di vault")
        self._entri[layanan] = {"username": username, "password": password}
        self.simpan()

    def ambil(self, layanan: str) -> dict:
        """Ambil satu entri lengkap (termasuk password)."""
        for nama, isi in self._entri.items():
            if nama.lower() == layanan.strip().lower():
                return {"layanan": nama, **isi}
        raise KeyError(f"Layanan '{layanan}' tidak ditemukan")

    def hapus(self, layanan: str) -> None:
        for nama in list(self._entri):
            if nama.lower() == layanan.strip().lower():
                del self._entri[nama]
                self.simpan()
                return
        raise KeyError(f"Layanan '{layanan}' tidak ditemukan")

    def daftar(self) -> list[dict]:
        """Daftar entri tanpa password, diurutkan menurut nama layanan."""
        return [
            {"layanan": nama, "username": self._entri[nama]["username"]}
            for nama in sorted(self._entri, key=str.lower)
        ]

    def __len__(self) -> int:
        return len(self._entri)
