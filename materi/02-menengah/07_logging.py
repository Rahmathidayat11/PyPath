"""
MODUL 02 - MENENGAH PYTHON
File 07: Logging

Tujuan:
1. Memahami level logging: DEBUG, INFO, WARNING, ERROR, CRITICAL.
2. Mengatur level dan format log dengan logging.basicConfig.
3. Membuat logger per modul memakai getLogger(__name__).
4. Menambahkan StreamHandler dan FileHandler ke folder _output.
5. Mengenal RotatingFileHandler untuk membatasi ukuran berkas log.
6. Mencatat exception lengkap memakai logger.exception.
7. Membersihkan berkas log sementara di akhir program.

Cara menjalankan:
    python 07_logging.py
"""
from __future__ import annotations

import logging
import shutil
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

FOLDER_OUTPUT = Path(__file__).with_name("_output")
BERKAS_LOG = FOLDER_OUTPUT / "aplikasi.log"


def siapkan_logger() -> logging.Logger:
    """Membuat logger 'toko' dengan dua handler: konsol dan berkas."""
    logger = logging.getLogger("toko")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    if logger.handlers:
        return logger

    format_teks = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%H:%M:%S",
    )

    konsol = logging.StreamHandler(sys.stdout)
    konsol.setLevel(logging.INFO)
    konsol.setFormatter(format_teks)

    berkas = logging.FileHandler(BERKAS_LOG, mode="w", encoding="utf-8")
    berkas.setLevel(logging.DEBUG)
    berkas.setFormatter(format_teks)

    logger.addHandler(konsol)
    logger.addHandler(berkas)
    return logger


# ============================================================
print("=== basicConfig dan level ===")
logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)-8s | %(message)s",
    stream=sys.stdout,
    force=True,
)
logging.debug("pesan DEBUG tidak tampil karena di bawah WARNING")
logging.info("pesan INFO juga tidak tampil")
logging.warning("pesan WARNING tampil")
logging.error("pesan ERROR tampil")
logging.critical("pesan CRITICAL tampil")

# basicConfig menempel pada root logger, bersihkan agar tidak mengganggu contoh berikut.
for handler_root in list(logging.root.handlers):
    handler_root.close()
    logging.root.removeHandler(handler_root)

# ============================================================
print("\n=== logger per modul dengan dua handler ===")
FOLDER_OUTPUT.mkdir(exist_ok=True)
log = siapkan_logger()

log.debug("DEBUG masuk ke berkas, tidak tampil di konsol")
log.info("aplikasi toko dijalankan")

gudang = logging.getLogger("toko.gudang")
gudang.info("stok awal 10 unit")

kasir = logging.getLogger("toko.kasir")
kasir.warning("diskon melebihi batas, permintaan ditinjau ulang")

print("berkas log dibuat :", BERKAS_LOG.name)

# ============================================================
print("\n=== RotatingFileHandler ===")
BERKAS_PUTAR = FOLDER_OUTPUT / "putar.log"
pemutar = RotatingFileHandler(
    BERKAS_PUTAR, maxBytes=500, backupCount=2, encoding="utf-8"
)
pemutar.setFormatter(logging.Formatter("%(message)s"))

logger_putar = logging.getLogger("toko.putar")
logger_putar.setLevel(logging.INFO)
logger_putar.propagate = False
logger_putar.addHandler(pemutar)

for nomor in range(1, 21):
    logger_putar.info("baris log ke-%02d dengan sedikit pengisi agar berkas cepat penuh", nomor)

pemutar.close()
logger_putar.removeHandler(pemutar)

berkas_rotasi = sorted(p.name for p in FOLDER_OUTPUT.glob("putar.log*"))
print("berkas rotasi     :", berkas_rotasi)

# ============================================================
print("\n=== mencatat exception ===")


def bagi(angka: int, pembagi: int) -> float:
    return angka / pembagi


try:
    bagi(10, 0)
except ZeroDivisionError:
    log.exception("gagal membagi angka")

# ============================================================
print("\n=== isi berkas log ===")
baris_log = BERKAS_LOG.read_text(encoding="utf-8").splitlines()
print("jumlah baris     :", len(baris_log))
print("baris pertama    :", baris_log[0])
print("baris terakhir   :", baris_log[-1])

# ============================================================
print("\n=== membersihkan berkas log ===")
for handler in list(log.handlers):
    handler.close()
    log.removeHandler(handler)

shutil.rmtree(FOLDER_OUTPUT, ignore_errors=True)
print("folder _output dihapus:", not FOLDER_OUTPUT.exists())
print("\nselesai")
