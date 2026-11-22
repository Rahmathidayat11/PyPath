"""
MODUL 05 - CYBER SECURITY
File 06: TCP Connect Port Scanner (socket + ThreadPoolExecutor, mode demo lokal)

Tujuan:
1. Memahami port scanning sebagai teknik enumerasi layanan yang terbuka.
2. Membuat TCP connect scan memakai socket.connect_ex dan timeout kecil.
3. Mempercepat pemindaian dengan ThreadPoolExecutor.
4. Menjalankan mode demo otomatis: menyalakan beberapa server TCP lokal di
   port acak, memindai, lalu mematikan server dan memindai ulang.
5. Membatasi target hanya localhost secara default dan menolak target lain.

Peringatan:
Materi ini untuk EDUKASI KEAMANAN DEFENSIF. Memindai jaringan atau server
tanpa izin tertulis dapat melanggar hukum. Skrip ini secara sengaja hanya
mengizinkan 127.0.0.1 / localhost / ::1. Gunakan hanya pada sistem milik
sendiri atau yang Anda punya izin tertulis.

Cara menjalankan:
    python 06_port_scanner.py
    python 06_port_scanner.py --target 127.0.0.1 --ports 8000-8010
"""

import argparse
import os
import socket
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")

TARGET_DIIZINKAN = {"127.0.0.1", "localhost", "::1"}

catatan = []


def tulis(teks: str = "") -> None:
    """Cetak ke layar sekaligus catat ke daftar untuk file output."""
    print(teks)
    catatan.append(teks)


# ============================================================
class ServerUji:
    """Server TCP lokal sederhana untuk keperluan demo."""

    def __init__(self, alamat: str = "127.0.0.1") -> None:
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.socket.bind((alamat, 0))
        self.socket.listen(8)
        self.socket.settimeout(0.2)
        self.port = self.socket.getsockname()[1]
        self._berhenti = threading.Event()
        self.thread = threading.Thread(target=self._layani, daemon=True)
        self.thread.start()

    def _layani(self) -> None:
        """Menerima koneksi sampai dihentikan; cukup tutup tanpa balasan."""
        while not self._berhenti.is_set():
            try:
                koneksi, _ = self.socket.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            try:
                koneksi.settimeout(0.3)
                koneksi.recv(256)
            except OSError:
                pass
            finally:
                koneksi.close()

    def tutup(self) -> None:
        """Menghentikan server dengan rapi agar tidak ada thread menggantung."""
        self._berhenti.set()
        try:
            self.socket.close()
        except OSError:
            pass
        self.thread.join(timeout=2)


def scan_port(target: str, port: int, timeout: float = 0.25) -> tuple[int, bool]:
    """Mengembalikan (port, terbuka) hasil TCP connect ke satu port."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        kode = s.connect_ex((target, port))
        return port, kode == 0


def scan_ports(target: str, ports: list[int], pekerja: int = 50,
               timeout: float = 0.25) -> dict[int, bool]:
    """Memindai banyak port secara paralel dan mengembalikan port -> status."""
    hasil = {}
    with ThreadPoolExecutor(max_workers=pekerja) as eksekutor:
        tugas = [
            eksekutor.submit(scan_port, target, port, timeout)
            for port in ports
        ]
        for tugas_selesai in as_completed(tugas):
            port, terbuka = tugas_selesai.result()
            hasil[port] = terbuka
    return hasil


def parse_daftar_port(teks: str) -> list[int]:
    """Mengubah '1-1024,8080' menjadi daftar port yang valid dan unik."""
    kumpulan = set()
    for bagian in teks.split(","):
        bagian = bagian.strip()
        if not bagian:
            continue
        if "-" in bagian:
            awal, akhir = bagian.split("-", 1)
            kumpulan.update(range(int(awal), int(akhir) + 1))
        else:
            kumpulan.add(int(bagian))
    return sorted(p for p in kumpulan if 1 <= p <= 65535)


# ============================================================
def jalankan_demo() -> None:
    """Demo: nyalakan server lokal, scan, matikan, lalu scan ulang."""
    tulis("=== 1. Konsep port scanning ===")
    tulis("Port adalah 'pintu' layanan pada sebuah host. Hasil TCP connect:")
    tulis("  - port terbuka  -> ada layanan yang menerima koneksi (connect_ex = 0)")
    tulis("  - port tertutup -> koneksi ditolak (connect_ex != 0)")
    tulis("Scan hanya menghubungkan socket; tidak mengirim data atau eksploitasi.")
    tulis("")

    tulis("=== 2. Menyalakan server TCP lokal untuk demo ===")
    server = [ServerUji() for _ in range(3)]
    port_server = sorted(s.port for s in server)
    tulis("Server demo berjalan di port: " + ", ".join(str(p) for p in port_server))
    tulis("Semua server terikat ke 127.0.0.1 dan hanya hidup selama demo.")

    # Port di sekitar server + beberapa port umum yang biasanya tertutup
    port_uji = set()
    for p in port_server:
        for kandidat in range(p - 2, p + 4):
            if 1 <= kandidat <= 65535:
                port_uji.add(kandidat)
    for p in (22, 80, 443):
        port_uji.add(p)
    port_uji = sorted(port_uji)

    tulis("")
    tulis("=== 3. Memindai 127.0.0.1 ===")
    tulis(f"Jumlah port : {len(port_uji)}")
    tulis("Worker      : 50 thread")
    tulis("Timeout     : 0.25 detik per port")
    tulis("")

    mulai = time.perf_counter()
    hasil = scan_ports("127.0.0.1", port_uji, pekerja=50, timeout=0.25)
    durasi = time.perf_counter() - mulai

    tulis(f"{'Port':<8}{'Status':<10}{'Keterangan'}")
    tulis("-" * 48)
    port_terbuka = []
    for port in port_uji:
        if hasil.get(port):
            port_terbuka.append(port)
            ket = "server demo"
            tulis(f"{port:<8}{'OPEN':<10}{ket}")
        else:
            tulis(f"{port:<8}{'closed':<10}-")
    tulis("")
    tulis(f"Port terbuka ditemukan: {port_terbuka if port_terbuka else 'tidak ada'}")
    tulis(f"Durasi scan             : {durasi * 1000:.0f} ms")
    tulis(f"Sesuai server demo?      : {sorted(port_terbuka) == port_server}")

    tulis("")
    tulis("=== 4. Mematikan server lalu memindai ulang port yang sama ===")
    for s in server:
        s.tutup()
    tulis("Semua server demo sudah ditutup (thread di-join).")

    mulai = time.perf_counter()
    hasil_ulang = scan_ports("127.0.0.1", port_server, pekerja=10, timeout=0.25)
    durasi_ulang = time.perf_counter() - mulai
    masih_terbuka = [p for p in port_server if hasil_ulang.get(p)]

    tulis(f"Port server sekarang terbuka: {masih_terbuka if masih_terbuka else 'tidak ada'}")
    tulis(f"Durasi scan ulang           : {durasi_ulang * 1000:.0f} ms")
    tulis("Setelah server mati, port langsung tertutup dan tidak ada koneksi")
    tulis("yang menggantung di akhir program.")

    tulis("")
    tulis("=== 5. Catatan penting ===")
    tulis("  - TCP connect scan mudah terdeteksi dan tercatat di log server.")
    tulis("  - Scan SYN (half-open) butuh hak istimewa dan sengaja tidak dibuat di sini.")
    tulis("  - Hasil 'closed' bisa berarti ditolak atau disaring firewall.")
    tulis("  - Pemindaian hanya legal pada sistem milik sendiri / berizin.")


# ============================================================
def jalankan_scan_manual(target: str, ports: list[int]) -> None:
    """Mode scan manual, tetap dibatasi untuk localhost."""
    tulis("=== Scan manual (localhost saja) ===")
    tulis(f"Target      : {target}")
    tulis(f"Jumlah port : {len(ports)}")
    tulis("Timeout     : 0.25 detik per port")
    tulis("")

    mulai = time.perf_counter()
    hasil = scan_ports(target, ports, pekerja=50, timeout=0.25)
    durasi = time.perf_counter() - mulai

    terbuka = sorted(p for p, status in hasil.items() if status)
    tulis(f"Port terbuka: {terbuka if terbuka else 'tidak ada'}")
    tulis(f"Durasi      : {durasi * 1000:.0f} ms")
    tulis("")
    tulis("Ingat: pemindaian hanya untuk sistem milik sendiri atau yang berizin.")


# ============================================================
def main() -> None:
    parser = argparse.ArgumentParser(
        description="TCP connect port scanner untuk edukasi (localhost saja)."
    )
    parser.add_argument(
        "--target",
        default="127.0.0.1",
        help="target scan; hanya 127.0.0.1 / localhost / ::1 yang diizinkan",
    )
    parser.add_argument(
        "--ports",
        default="",
        help="daftar port, contoh: '1-1024' atau '22,80,443' (default: mode demo)",
    )
    args = parser.parse_args()

    tulis("PORT SCANNER EDUKASI - HANYA UNTUK SISTEM MILIK SENDIRI / BERIZIN")
    tulis("=" * 62)
    tulis("")

    if args.target not in TARGET_DIIZINKAN:
        tulis(f"Target '{args.target}' DITOLAK.")
        tulis("Skrip ini hanya mengizinkan: " + ", ".join(sorted(TARGET_DIIZINKAN)))
        tulis("Alasannya: memindai host lain tanpa izin tertulis adalah tindakan ilegal.")
        return

    if args.ports:
        try:
            ports = parse_daftar_port(args.ports)
        except ValueError:
            tulis(f"Format port tidak valid: {args.ports!r}")
            tulis("Contoh yang benar: --ports 1-1024 atau --ports 22,80,443")
            return
        if not ports:
            tulis("Tidak ada port valid pada argumen --ports.")
            return
        jalankan_scan_manual(args.target, ports)
    else:
        jalankan_demo()

    tulis("")
    tulis("Selesai. Tidak ada proses atau koneksi yang dibiarkan berjalan.")


if __name__ == "__main__":
    main()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path_output = os.path.join(OUTPUT_DIR, "06_hasil_scan_port.txt")
    with open(path_output, "w", encoding="utf-8") as berkas:
        berkas.write("\n".join(catatan) + "\n")

    print()
    print("Catatan lengkap disimpan di:")
    print(" ", path_output)
