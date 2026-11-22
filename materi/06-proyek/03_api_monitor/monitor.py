"""
PROYEK AKHIR 03 - API MONITOR
Modul: monitor.py - mesin pemeriksa endpoint HTTP

Yang diperiksa per endpoint:
1. Status code sesuai harapan (default 200).
2. Isi response mengandung teks tertentu (opsional).
3. Latensi respons dibandingkan threshold (menandai "lambat").
4. Retry otomatis bila percobaan gagal (koneksi gagal / status salah).
5. Hasil dikumpulkan lalu disimpan sebagai laporan JSON.

Tujuan:
1. Melatih pemakaian urllib, penanganan HTTPError/URLError, dan pengukuran waktu.
2. Memisahkan konfigurasi target (Target) dari proses pemeriksaan (cek_endpoint).
3. Menghasilkan laporan yang mudah dibaca mesin maupun manusia.

Cara menjalankan:
    python main.py            -> demo memeriksa mock server sendiri
    python main.py --cek URL  -> periksa endpoint nyata pilihan Anda
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable

MAKS_BACA = 64 * 1024  # byte, cukup untuk memeriksa isi respons kecil


@dataclass
class Target:
    """Konfigurasi satu endpoint yang akan diperiksa."""

    nama: str
    url: str
    status_diharapkan: int = 200
    harus_mengandung: str | None = None
    timeout: float = 2.0
    retry: int = 2
    threshold_ms: float = 500.0

    def __post_init__(self) -> None:
        if not self.nama or not self.nama.strip():
            raise ValueError("Nama target tidak boleh kosong")
        if not self.url.startswith(("http://", "https://")):
            raise ValueError(f"URL harus http:// atau https://, bukan {self.url!r}")
        if not 100 <= self.status_diharapkan <= 599:
            raise ValueError("status_diharapkan harus 100-599")
        if self.timeout <= 0:
            raise ValueError("timeout harus lebih dari 0 detik")
        if self.retry < 0:
            raise ValueError("retry tidak boleh negatif")
        if self.threshold_ms <= 0:
            raise ValueError("threshold_ms harus lebih dari 0")


@dataclass
class HasilCek:
    """Hasil satu pemeriksaan endpoint."""

    nama: str
    url: str
    kode_status: int | None
    sehat: bool
    cocok_status: bool
    cocok_isi: bool
    latensi_ms: float
    percobaan: int
    lambat: bool
    pesan: str

    def ke_dict(self) -> dict:
        return asdict(self)


def _baca_isi(stream) -> str:
    try:
        return stream.read(MAKS_BACA).decode("utf-8", errors="replace")
    except Exception:  # isi respons bukan hal utama, jangan sampai menghentikan cek
        return ""


def cek_endpoint(target: Target) -> HasilCek:
    """Memeriksa satu endpoint, mengulang bila perlu sesuai target.retry."""
    kode: int | None = None
    isi = ""
    galat = ""
    latensi_ms = 0.0
    percobaan_terpakai = 0

    for percobaan in range(1, target.retry + 2):
        percobaan_terpakai = percobaan
        mulai = time.perf_counter()
        kode = None
        isi = ""
        galat = ""
        try:
            with urllib.request.urlopen(target.url, timeout=target.timeout) as resp:
                kode = resp.status
                isi = _baca_isi(resp)
        except urllib.error.HTTPError as e:
            kode = e.code
            isi = _baca_isi(e)
            galat = f"HTTP {e.code}"
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            galat = str(getattr(e, "reason", e))
        latensi_ms = (time.perf_counter() - mulai) * 1000

        cocok_status = kode == target.status_diharapkan
        cocok_isi = target.harus_mengandung is None or (
            target.harus_mengandung.lower() in isi.lower()
        )
        if cocok_status and cocok_isi:
            break
        if percobaan <= target.retry:
            time.sleep(min(0.05 * percobaan, 0.2))

    cocok_status = kode == target.status_diharapkan
    cocok_isi = target.harus_mengandung is None or (
        target.harus_mengandung.lower() in isi.lower()
    )
    sehat = cocok_status and cocok_isi
    lambat = sehat and latensi_ms > target.threshold_ms

    if kode is None:
        pesan = f"Koneksi gagal: {galat}"
    elif not cocok_status:
        pesan = f"Status {kode}, diharapkan {target.status_diharapkan}"
    elif not cocok_isi:
        pesan = f"Isi tidak mengandung {target.harus_mengandung!r}"
    elif lambat:
        pesan = f"Lambat: {latensi_ms:.1f} ms > {target.threshold_ms:.1f} ms"
    else:
        pesan = "OK"

    return HasilCek(
        nama=target.nama,
        url=target.url,
        kode_status=kode,
        sehat=sehat,
        cocok_status=cocok_status,
        cocok_isi=cocok_isi,
        latensi_ms=round(latensi_ms, 1),
        percobaan=percobaan_terpakai,
        lambat=lambat,
        pesan=pesan,
    )


def cek_semua(targets: Iterable[Target]) -> list[HasilCek]:
    """Memeriksa semua target secara berurutan."""
    return [cek_endpoint(t) for t in targets]


def ringkasan(hasil: Iterable[HasilCek]) -> dict:
    """Hitung angka ringkasan dari daftar hasil."""
    daftar = list(hasil)
    total = len(daftar)
    sehat = sum(1 for h in daftar if h.sehat)
    lambat = sum(1 for h in daftar if h.lambat)
    gagal = total - sehat
    latensi = [h.latensi_ms for h in daftar]
    return {
        "total": total,
        "sehat": sehat,
        "gagal": gagal,
        "lambat": lambat,
        "rata_rata_ms": round(sum(latensi) / total, 1) if total else 0.0,
        "maks_ms": round(max(latensi), 1) if latensi else 0.0,
    }


def label_status(hasil: HasilCek) -> str:
    """Label pendek untuk tabel demo."""
    if not hasil.sehat:
        return "GAGAL"
    return "LAMBAT" if hasil.lambat else "SEHAT"


def simpan_laporan(hasil: Iterable[HasilCek], path: str | Path) -> Path:
    """Tulis laporan JSON ke path (folder dibuat bila belum ada)."""
    tujuan = Path(path)
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    daftar = list(hasil)
    laporan = {
        "dibuat": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ringkasan": ringkasan(daftar),
        "hasil": [h.ke_dict() for h in daftar],
    }
    tujuan.write_text(
        json.dumps(laporan, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return tujuan
