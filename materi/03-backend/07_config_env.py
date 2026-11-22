"""
MODUL 03 - BACKEND PYTHON
File 07: Konfigurasi Aplikasi dari Environment Variable dan File .env

Tujuan:
  1. Membaca konfigurasi dari environment variable (12-Factor App).
  2. Membuat parser file .env sendiri tanpa library tambahan.
  3. Memberi nilai default dan validasi tipe (int, bool, pilihan).
  4. Menyembunyikan (masking) secret sebelum dicetak ke log.

Cara menjalankan:
  python 07_config_env.py

Catatan:
  - Prioritas nilai: environment variable > file .env > nilai default.
  - Semua yang ditulis ke disk hanya data contoh, bukan secret asli.
  - File .env dan folder _output dibuat di folder file ini lalu dibersihkan.
"""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional

BASE = Path(__file__).parent / "_output"
FILE_ENV = BASE / ".env.contoh"


# =============================================================================
# BAGIAN 1: Parser .env sederhana
# =============================================================================


def baca_dotenv(path: Path) -> Dict[str, str]:
    """Baca file .env dan kembalikan dict.

    Aturan yang didukung:
      - baris kosong dan komentar (#) dilewati
      - awalan "export " diperbolehkan
      - nilai boleh dibungkus tanda kutip tunggal atau ganda
      - isi setelah tanda "=" tidak diubah selain pemangkasan spasi
    """
    hasil: Dict[str, str] = {}
    if not path.exists():
        return hasil

    for nomor, baris in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        baris = baris.strip()
        if not baris or baris.startswith("#"):
            continue
        if baris.startswith("export "):
            baris = baris[len("export "):].strip()
        if "=" not in baris:
            raise ValueError(f"Baris {nomor} tidak punya tanda '=': {baris!r}")

        kunci, nilai = baris.split("=", 1)
        kunci = kunci.strip()
        nilai = nilai.strip()
        if len(nilai) >= 2 and nilai[0] == nilai[-1] and nilai[0] in ("'", '"'):
            nilai = nilai[1:-1]
        if not kunci:
            raise ValueError(f"Baris {nomor} tidak punya nama variabel.")
        hasil[kunci] = nilai

    return hasil


def gabung_sumber(dotenv: Dict[str, str], lingkungan: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    """Gabungkan sumber konfigurasi. Environment variable menang atas .env."""
    lingkungan = os.environ if lingkungan is None else lingkungan
    hasil = dict(dotenv)
    hasil.update(lingkungan)
    return hasil


# =============================================================================
# BAGIAN 2: Pembacaan nilai bertipe + masking
# =============================================================================


class KonfigurasiError(ValueError):
    """Dilempar saat nilai konfigurasi tidak valid."""


def ambil(sumber: Dict[str, str], kunci: str, default=None, wajib=False):
    nilai = sumber.get(kunci)
    if nilai is None or nilai == "":
        if wajib:
            raise KonfigurasiError(f"Variabel {kunci} wajib diisi.")
        return default
    return nilai


def ambil_int(sumber, kunci, default, minimum=None, maksimum=None) -> int:
    mentah = ambil(sumber, kunci, default)
    if isinstance(mentah, int):
        nilai = mentah
    else:
        try:
            nilai = int(str(mentah).strip())
        except ValueError as galat:
            raise KonfigurasiError(
                f"{kunci} harus berupa angka, bukan {mentah!r}."
            ) from galat
    if minimum is not None and nilai < minimum:
        raise KonfigurasiError(f"{kunci} minimal {minimum}.")
    if maksimum is not None and nilai > maksimum:
        raise KonfigurasiError(f"{kunci} maksimal {maksimum}.")
    return nilai


def ambil_bool(sumber, kunci, default=False) -> bool:
    mentah = ambil(sumber, kunci, default)
    if isinstance(mentah, bool):
        return mentah
    teks = str(mentah).strip().lower()
    if teks in ("1", "true", "ya", "yes", "on"):
        return True
    if teks in ("0", "false", "tidak", "no", "off"):
        return False
    raise KonfigurasiError(f"{kunci} harus bernilai true/false, bukan {mentah!r}.")


def ambil_pilihan(sumber, kunci, pilihan, default) -> str:
    nilai = str(ambil(sumber, kunci, default)).strip().lower()
    if nilai not in pilihan:
        raise KonfigurasiError(
            f"{kunci} harus salah satu dari {', '.join(pilihan)}; diterima {nilai!r}."
        )
    return nilai


def sembunyikan(nilai: str, tampak_awal: int = 3, tampak_akhir: int = 2) -> str:
    """Masking secret: hanya beberapa karakter awal/akhir yang ditampilkan."""
    if not nilai:
        return "(kosong)"
    if len(nilai) <= tampak_awal + tampak_akhir:
        return "*" * len(nilai)
    tengah = "*" * min(12, max(3, len(nilai) - tampak_awal - tampak_akhir))
    return f"{nilai[:tampak_awal]}{tengah}{nilai[-tampak_akhir:]}"


def sembunyikan_url(url: str) -> str:
    """Sembunyikan password pada URL seperti postgresql://user:pass@host/db."""
    if "://" not in url or "@" not in url:
        return url
    skema, sisa = url.split("://", 1)
    kredensial, host = sisa.split("@", 1)
    if ":" not in kredensial:
        return url
    pengguna, _ = kredensial.split(":", 1)
    return f"{skema}://{pengguna}:***@{host}"


# =============================================================================
# BAGIAN 3: Objek konfigurasi
# =============================================================================


@dataclass
class Konfigurasi:
    nama_app: str
    mode: str
    host: str
    port: int
    debug: bool
    database_url: str
    secret_key: str
    log_level: str
    batas_permintaan_per_menit: int

    @classmethod
    def dari_sumber(cls, sumber: Dict[str, str]) -> "Konfigurasi":
        mode = ambil_pilihan(sumber, "APP_MODE", ("dev", "prod", "test"), "dev")
        return cls(
            nama_app=ambil(sumber, "APP_NAME", "mini-api"),
            mode=mode,
            host=ambil(sumber, "APP_HOST", "127.0.0.1"),
            port=ambil_int(sumber, "APP_PORT", 8000, minimum=1, maksimum=65535),
            debug=ambil_bool(sumber, "APP_DEBUG", mode != "prod"),
            database_url=ambil(
                sumber, "DATABASE_URL", "sqlite:///data_dev.sqlite3"
            ),
            secret_key=ambil(sumber, "SECRET_KEY", "", wajib=(mode == "prod")),
            log_level=ambil_pilihan(
                sumber, "LOG_LEVEL", ("debug", "info", "warning", "error"), "info"
            ),
            batas_permintaan_per_menit=ambil_int(
                sumber, "RATE_LIMIT", 60, minimum=1
            ),
        )

    def tampil_aman(self) -> str:
        """Representasi konfigurasi yang aman dicetak ke log."""
        baris = [
            ("APP_NAME", self.nama_app),
            ("APP_MODE", self.mode),
            ("APP_HOST", self.host),
            ("APP_PORT", str(self.port)),
            ("APP_DEBUG", str(self.debug)),
            ("DATABASE_URL", sembunyikan_url(self.database_url)),
            ("SECRET_KEY", sembunyikan(self.secret_key)),
            ("LOG_LEVEL", self.log_level),
            ("RATE_LIMIT", str(self.batas_permintaan_per_menit)),
        ]
        lebar = max(len(kunci) for kunci, _ in baris)
        return "\n".join(f"  {kunci.ljust(lebar)} : {nilai}" for kunci, nilai in baris)


# =============================================================================
# BAGIAN 4: Demo
# =============================================================================

ISI_ENV_CONTOH = """\
# Contoh file .env - JANGAN simpan secret asli di repositori
APP_NAME=mini-api-belajar
APP_MODE=dev
APP_HOST=127.0.0.1
APP_PORT=8000
APP_DEBUG=true
DATABASE_URL=postgresql://siswa:rahasia123@localhost:5432/belajar
SECRET_KEY=dev-secret-jangan-dipakai-di-produksi
LOG_LEVEL=debug
RATE_LIMIT=30
"""


def jalankan_demo():
    print("=== DEMO KONFIGURASI DARI ENV & .env ===")

    BASE.mkdir(parents=True, exist_ok=True)
    try:
        FILE_ENV.write_text(ISI_ENV_CONTOH, encoding="utf-8")

        # 1. Parser .env
        print("\n--- 1. Isi file .env.contoh ---")
        print(FILE_ENV.read_text(encoding="utf-8").rstrip())
        dotenv = baca_dotenv(FILE_ENV)
        print("\nHasil parsing:", len(dotenv), "variabel")
        for kunci, nilai in dotenv.items():
            print(f"  {kunci} = {nilai}")

        # 2. Environment variable menang atas .env
        print("\n--- 2. Environment variable menimpa .env ---")
        lingkungan = {"APP_PORT": "9090", "LOG_LEVEL": "warning"}
        sumber = gabung_sumber(dotenv, lingkungan)
        print("APP_PORT dari env :", sumber["APP_PORT"], "(isi .env: 8000)")
        print("LOG_LEVEL dari env:", sumber["LOG_LEVEL"], "(isi .env: debug)")

        # 3. Konfigurasi mode dev
        print("\n--- 3. Konfigurasi dev (nilai aman dicetak) ---")
        dev = Konfigurasi.dari_sumber(sumber)
        print(dev.tampil_aman())

        # 4. Konfigurasi mode prod tanpa file .env (hanya default + env)
        print("\n--- 4. Konfigurasi prod dari environment ---")
        env_prod = {
            "APP_MODE": "prod",
            "APP_DEBUG": "false",
            "SECRET_KEY": "prod-rahasia-panjang-sekali-0123456789",
            "DATABASE_URL": "postgresql://app:supersecret@db.internal:5432/produksi",
            "RATE_LIMIT": "120",
        }
        prod = Konfigurasi.dari_sumber(env_prod)
        print(prod.tampil_aman())

        # 5. Validasi: nilai tidak valid
        print("\n--- 5. Validasi nilai tidak valid ---")
        for kasus in (
            {"APP_PORT": "abc"},
            {"APP_MODE": "staging"},
            {"APP_DEBUG": "kadang"},
        ):
            try:
                Konfigurasi.dari_sumber(kasus)
                print(kasus, "-> lolos (tidak diharapkan)")
            except KonfigurasiError as galat:
                print(kasus, "-> ditolak:", galat)

        # 6. Validasi: secret wajib di mode prod
        print("\n--- 6. Secret wajib di mode prod ---")
        try:
            Konfigurasi.dari_sumber({"APP_MODE": "prod"})
            print("lolos (tidak diharapkan)")
        except KonfigurasiError as galat:
            print("ditolak:", galat)

        # 7. Masking
        print("\n--- 7. Contoh masking ---")
        contoh = [
            "rahasia123",
            "prod-rahasia-panjang-sekali-0123456789",
            "postgresql://app:supersecret@db.internal:5432/produksi",
        ]
        for teks in contoh:
            if "://" in teks:
                print(f"  {teks}  ->  {sembunyikan_url(teks)}")
            else:
                print(f"  {teks}  ->  {sembunyikan(teks)}")

        print("\n=== SELESAI ===")
    finally:
        if FILE_ENV.exists():
            FILE_ENV.unlink()
        try:
            BASE.rmdir()
        except OSError:
            pass
        print("File contoh .env dibersihkan.")


if __name__ == "__main__":
    jalankan_demo()
