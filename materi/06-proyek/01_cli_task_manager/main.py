"""
PROYEK AKHIR 01 - CLI TASK MANAGER
File: main.py - entry point CLI berbasis argparse

Tujuan:
1. Menjadi antarmuka pengguna untuk task.py + storage.py + service.py.
2. Menyediakan subperintah: add, list, done, delete, stats.
3. Menjalankan demo otomatis (--demo) bila dipanggil tanpa argumen.

Cara menjalankan (dari folder ini):
    python main.py --demo
    python main.py add "Belajar Python" --prioritas tinggi
    python main.py list --status belum
    python main.py done 1
    python main.py delete 1
    python main.py stats

Data tersimpan di data/tasks.json dan dibuat otomatis saat pertama dipakai.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from service import TaskNotFoundError, TaskService  # noqa: E402
from storage import JsonStorage, StorageError  # noqa: E402
from task import PRIORITAS_VALID, Task  # noqa: E402

DATA_FILE = BASE_DIR / "data" / "tasks.json"


# ============================================================
# Bantuan tampilan
# ============================================================
def buat_service(path: Path) -> TaskService:
    return TaskService(JsonStorage(path))


def cetak_daftar(daftar: list[Task]) -> None:
    if not daftar:
        print("  (tidak ada task)")
        return
    for task in daftar:
        print("  " + str(task))


def cetak_statistik(stat: dict) -> None:
    print(f"  Total task    : {stat['total']}")
    print(f"  Selesai       : {stat['selesai']} ({stat['persen_selesai']}%)")
    print(f"  Belum selesai : {stat['belum']}")
    for prioritas in PRIORITAS_VALID:
        detail = stat["per_prioritas"][prioritas]
        print(
            f"   - {prioritas:<6} total {detail['total']}, "
            f"selesai {detail['selesai']}, belum {detail['belum']}"
        )
    if stat["prioritas_aktif_dominan"]:
        print(f"  Prioritas aktif terbanyak: {stat['prioritas_aktif_dominan']}")


# ============================================================
# Subperintah
# ============================================================
def perintah_add(args: argparse.Namespace) -> int:
    service = buat_service(Path(args.data))
    judul = " ".join(args.judul)
    try:
        task = service.tambah(judul, args.prioritas)
    except ValueError as e:
        print(f"Gagal menambah task: {e}")
        return 1
    print("Ditambahkan:")
    cetak_daftar([task])
    return 0


def perintah_list(args: argparse.Namespace) -> int:
    service = buat_service(Path(args.data))
    try:
        hasil = service.daftar(status=args.status, prioritas=args.prioritas, cari=args.cari)
    except ValueError as e:
        print(f"Filter tidak valid: {e}")
        return 1
    print(f"Daftar task (status={args.status}):")
    cetak_daftar(hasil)
    return 0


def perintah_done(args: argparse.Namespace) -> int:
    service = buat_service(Path(args.data))
    try:
        task = service.selesai(args.id)
    except TaskNotFoundError as e:
        print(f"Gagal: {e}")
        return 1
    print("Task selesai:")
    cetak_daftar([task])
    return 0


def perintah_delete(args: argparse.Namespace) -> int:
    service = buat_service(Path(args.data))
    try:
        task = service.hapus(args.id)
    except TaskNotFoundError as e:
        print(f"Gagal: {e}")
        return 1
    print("Task dihapus:")
    cetak_daftar([task])
    return 0


def perintah_stats(args: argparse.Namespace) -> int:
    service = buat_service(Path(args.data))
    print("Statistik task:")
    cetak_statistik(service.statistik())
    return 0


# ============================================================
# Demo otomatis
# ============================================================
def jalankan_demo() -> int:
    print("=== DEMO CLI TASK MANAGER ===\n")
    path = BASE_DIR / "data" / "tasks_demo.json"
    path.unlink(missing_ok=True)
    service = buat_service(path)
    print(f"Penyimpanan: {path.relative_to(BASE_DIR)} (dibuat otomatis)\n")

    print("1) Tambah 5 task")
    contoh = [
        ("Selesaikan laporan proyek akhir", "tinggi"),
        ("Belajar unittest", "sedang"),
        ("Rapikan dokumentasi", "rendah"),
        ("Review kode teman", "sedang"),
        ("Backup file latihan", "rendah"),
    ]
    for judul, prioritas in contoh:
        print("   +", service.tambah(judul, prioritas))

    print("\n2) Tandai selesai #2 dan #5")
    for task_id in (2, 5):
        print("   =", service.selesai(task_id))

    print("\n3) Filter: status=belum, prioritas=tinggi")
    cetak_daftar(service.daftar(status="belum", prioritas="tinggi"))

    print("\n4) Filter: cari kata 'kode'")
    cetak_daftar(service.daftar(cari="kode"))

    print("\n5) Statistik")
    cetak_statistik(service.statistik())

    print("\n6) Hapus #3 (Rapikan dokumentasi)")
    print("   -", service.hapus(3))

    print("\n7) Daftar akhir (belum selesai dulu, prioritas tinggi di atas)")
    cetak_daftar(service.daftar())

    # Bersihkan file demo supaya folder tetap rapi
    path.unlink(missing_ok=True)
    try:
        path.parent.rmdir()
    except OSError:
        pass
    print("\nFile demo sudah dihapus. Data CLI nyata memakai data/tasks.json.")
    print("Coba: python main.py add \"Tugas baru\" --prioritas tinggi")
    return 0


# ============================================================
# Argparse
# ============================================================
def bangun_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI Task Manager sederhana (stdlib saja).",
        epilog="Tanpa argumen akan menjalankan demo otomatis.",
    )
    parser.add_argument("--demo", action="store_true", help="jalankan skenario demo lalu keluar")
    parser.add_argument(
        "--data",
        default=str(DATA_FILE),
        help=f"lokasi file data (default: {DATA_FILE})",
    )
    sub = parser.add_subparsers(dest="perintah")

    p_add = sub.add_parser("add", help="tambah task")
    p_add.add_argument("judul", nargs="+", help="judul task")
    p_add.add_argument(
        "--prioritas",
        choices=PRIORITAS_VALID,
        default="sedang",
        help="prioritas task (default: sedang)",
    )
    p_add.set_defaults(fungsi=perintah_add)

    p_list = sub.add_parser("list", help="tampilkan task")
    p_list.add_argument(
        "--status", choices=("semua", "belum", "selesai"), default="semua", help="filter status"
    )
    p_list.add_argument("--prioritas", choices=PRIORITAS_VALID, help="filter prioritas")
    p_list.add_argument("--cari", help="cari kata pada judul")
    p_list.set_defaults(fungsi=perintah_list)

    p_done = sub.add_parser("done", help="tandai task selesai")
    p_done.add_argument("id", type=int, help="ID task")
    p_done.set_defaults(fungsi=perintah_done)

    p_delete = sub.add_parser("delete", help="hapus task")
    p_delete.add_argument("id", type=int, help="ID task")
    p_delete.set_defaults(fungsi=perintah_delete)

    p_stats = sub.add_parser("stats", help="statistik task")
    p_stats.set_defaults(fungsi=perintah_stats)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = bangun_parser()
    args = parser.parse_args(argv)

    if not getattr(args, "perintah", None):
        return jalankan_demo()

    try:
        return args.fungsi(args)
    except StorageError as e:
        print(f"Masalah penyimpanan: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
