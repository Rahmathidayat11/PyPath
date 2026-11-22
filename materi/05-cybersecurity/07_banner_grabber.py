"""
MODUL 05 - CYBER SECURITY
File 07: Banner Grabber (server TCP lokal sendiri + parsing informasi bocor)

Tujuan:
1. Memahami banner grabbing: membaca teks pembuka layanan setelah koneksi.
2. Membuat server TCP lokal sendiri yang mengirim banner seperti layanan asli.
3. Mengambil banner dengan klien socket dan menangani timeout/penolakan.
4. Mem-parsing banner untuk mengekstrak produk, versi, dan platform.
5. Menjelaskan informasi apa saja yang bocor dan bagaimana menutupnya.

Peringatan:
Materi ini untuk EDUKASI KEAMANAN DEFENSIF. Demo ini hanya menghubungi
server buatan sendiri di 127.0.0.1. Mengambil banner layanan milik orang lain
tanpa izin tertulis dapat melanggar hukum. Gunakan hanya pada sistem milik
sendiri atau yang Anda punya izin tertulis.

Cara menjalankan:
    python 07_banner_grabber.py
"""

import os
import re
import socket
import threading

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")

catatan = []


def tulis(teks: str = "") -> None:
    """Cetak ke layar sekaligus catat ke daftar untuk file output."""
    print(teks)
    catatan.append(teks)


# ============================================================
class ServerBanner:
    """Server TCP lokal yang mengirim banner saat ada klien terhubung."""

    def __init__(self, nama: str, banner: bytes, tunggu_permintaan: bool = False) -> None:
        self.nama = nama
        self.banner = banner
        self.tunggu_permintaan = tunggu_permintaan
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.socket.bind(("127.0.0.1", 0))
        self.socket.listen(8)
        self.socket.settimeout(0.2)
        self.port = self.socket.getsockname()[1]
        self._berhenti = threading.Event()
        self.thread = threading.Thread(target=self._layani, daemon=True)
        self.thread.start()

    def _layani(self) -> None:
        """Melayani koneksi sampai dihentikan."""
        while not self._berhenti.is_set():
            try:
                koneksi, _ = self.socket.accept()
            except socket.timeout:
                continue
            except OSError:
                break

            try:
                koneksi.settimeout(0.5)
                if self.tunggu_permintaan:
                    data = b""
                    while b"\r\n\r\n" not in data and len(data) < 4096:
                        potong = koneksi.recv(512)
                        if not potong:
                            break
                        data += potong
                koneksi.sendall(self.banner)
            except OSError:
                pass
            finally:
                koneksi.close()

    def tutup(self) -> None:
        """Menghentikan server dan memastikan thread benar-benar selesai."""
        self._berhenti.set()
        try:
            self.socket.close()
        except OSError:
            pass
        self.thread.join(timeout=2)


def ambil_banner(port: int, permintaan: bytes = b"", timeout: float = 1.0) -> str | None:
    """Mengambil banner dari 127.0.0.1:port. Mengembalikan None bila gagal."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect(("127.0.0.1", port))
            if permintaan:
                s.sendall(permintaan)
            potongan = []
            total = 0
            while total < 4096:
                try:
                    data = s.recv(1024)
                except socket.timeout:
                    break
                if not data:
                    break
                potongan.append(data)
                total += len(data)
            return b"".join(potongan).decode("utf-8", errors="replace")
    except (ConnectionRefusedError, socket.timeout, OSError) as kesalahan:
        tulis(f"  Gagal mengambil banner dari port {port}: {kesalahan}")
        return None


# ============================================================
def parse_ssh(banner: str) -> dict:
    """Mem-parsing banner SSH: protokol, produk, versi, dan komentar platform."""
    baris = banner.strip().splitlines()[0] if banner.strip() else ""
    pola = re.match(
        r"SSH-(?P<proto>\d+\.\d+)-(?P<produk>[A-Za-z]+)[_-]"
        r"(?P<versi>[\w.+~-]+)(?:\s+(?P<komentar>.+))?",
        baris,
    )
    if not pola:
        return {"mentah": baris, "catatan": "format banner SSH tidak dikenali"}
    hasil = pola.groupdict()
    hasil["mentah"] = baris
    return hasil


def parse_http(banner: str) -> dict:
    """Mem-parsing banner HTTP: status line, Server, dan X-Powered-By."""
    hasil = {"mentah": banner.strip(), "server": None, "powered_by": None, "status": None}
    for baris in banner.splitlines():
        bersih = baris.strip()
        if re.match(r"^HTTP/\d\.\d\s+\d{3}", bersih):
            hasil["status"] = bersih
        elif bersih.lower().startswith("server:"):
            hasil["server"] = bersih.split(":", 1)[1].strip()
        elif bersih.lower().startswith("x-powered-by:"):
            hasil["powered_by"] = bersih.split(":", 1)[1].strip()
    return hasil


def versi_dari(teks: str | None) -> str | None:
    """Mengambil angka versi pertama dari sebuah string."""
    if not teks:
        return None
    cocok = re.search(r"\d+(?:\.\d+)+[a-z0-9]*", teks, re.IGNORECASE)
    return cocok.group(0) if cocok else None


# ============================================================
tulis("=== 1. Apa itu banner grabbing? ===")
tulis("Banyak layanan langsung mengirim teks pembuka saat koneksi dibuka.")
tulis("Teks itu disebut banner dan sering memuat nama produk + versi + OS.")
tulis("Penyerang memakainya untuk mencocokkan versi dengan celah yang sudah")
tulis("dipublikasikan. Bagi defender, ini pengingat: kurangi informasi yang")
tulis("dibocorkan dan selalu tambal perangkat lunak.")
tulis("")

tulis("=== 2. Menyalakan dua server lokal tiruan ===")

banner_ssh = b"SSH-2.0-OpenSSH_7.4p1 Debian-10+deb9u7\r\n"
banner_http = (
    b"HTTP/1.1 200 OK\r\n"
    b"Server: Apache/2.4.29 (Ubuntu)\r\n"
    b"X-Powered-By: PHP/7.2.24\r\n"
    b"Content-Type: text/html; charset=iso-8859-1\r\n"
    b"Connection: close\r\n"
    b"\r\n"
    b"<html><body><h1>Demo lokal</h1></body></html>"
)

server_ssh = ServerBanner("SSH tiruan", banner_ssh)
server_http = ServerBanner("HTTP tiruan", banner_http, tunggu_permintaan=True)

tulis(f"Server SSH  tiruan -> 127.0.0.1:{server_ssh.port}")
tulis(f"Server HTTP tiruan -> 127.0.0.1:{server_http.port}")
tulis("Kedua server hanya hidup selama skrip ini berjalan.")


# ============================================================
tulis("\n=== 3. Mengambil banner SSH ===")
banner_ssh_teks = ambil_banner(server_ssh.port)

if banner_ssh_teks is None:
    tulis("Banner SSH tidak berhasil diambil.")
else:
    tulis("Banner mentah:")
    tulis("  " + banner_ssh_teks.strip().replace("\r", ""))
    data_ssh = parse_ssh(banner_ssh_teks)
    tulis("Hasil parsing:")
    tulis(f"  protokol : SSH {data_ssh.get('proto', '?')}")
    tulis(f"  produk   : {data_ssh.get('produk', '?')}")
    tulis(f"  versi    : {data_ssh.get('versi', '?')}")
    tulis(f"  platform : {data_ssh.get('komentar', '-')}")
    tulis("")
    tulis("Informasi yang bocor:")
    tulis("  - nama produk dan versi persis (OpenSSH 7.4p1) -> mudah dicari CVE-nya")
    tulis("  - distribusi dan paket turunan (Debian-10+deb9u7) -> menebak patch level")
    tulis("  - protokol SSH 2.0 -> memastikan layanan yang dilawan memang SSH")


# ============================================================
tulis("\n=== 4. Mengambil banner HTTP ===")
permintaan_http = (
    b"GET / HTTP/1.1\r\n"
    b"Host: 127.0.0.1\r\n"
    b"User-Agent: modul05-demo\r\n"
    b"Connection: close\r\n"
    b"\r\n"
)
banner_http_teks = ambil_banner(server_http.port, permintaan=permintaan_http)

if banner_http_teks is None:
    tulis("Banner HTTP tidak berhasil diambil.")
else:
    tulis("Banner mentah (baris pertama):")
    tulis("  " + banner_http_teks.strip().splitlines()[0])
    data_http = parse_http(banner_http_teks)
    tulis("Hasil parsing:")
    tulis(f"  status       : {data_http['status']}")
    tulis(f"  server       : {data_http['server']}")
    tulis(f"  x-powered-by : {data_http['powered_by']}")
    tulis("Versi yang terekstrak:")
    tulis(f"  Apache : {versi_dari(data_http['server'])}")
    tulis(f"  PHP    : {versi_dari(data_http['powered_by'])}")
    tulis("")
    tulis("Informasi yang bocor:")
    tulis("  - web server + versi (Apache 2.4.29) -> pencocokan daftar kerentanan")
    tulis("  - teknologi backend (PHP 7.2.24) -> versi ini sudah tidak didukung")
    tulis("  - sistem operasi (Ubuntu) -> mempersempit tebakan paket dan kernel")
    tulis("  - header X-Powered-By memang tidak perlu dikirim ke publik")


# ============================================================
tulis("\n=== 5. Setelah server dimatikan: koneksi gagal ===")
tulis("Server yang mati tidak lagi menerima koneksi. Tergantung sistem operasi,")
tulis("socket bisa langsung mendapat 'connection refused' atau menunggu timeout.")
server_ssh.tutup()
server_http.tutup()
tulis("Kedua server demo sudah ditutup.")

sisa_ssh = ambil_banner(server_ssh.port, timeout=0.5)
sisa_http = ambil_banner(server_http.port, timeout=0.5)
tulis(f"Banner SSH  setelah tutup : {sisa_ssh if sisa_ssh is not None else 'tidak ada'}")
tulis(f"Banner HTTP setelah tutup : {sisa_http if sisa_http is not None else 'tidak ada'}")
tulis("Tidak ada thread atau koneksi yang dibiarkan terbuka di akhir program.")


# ============================================================
tulis("\n=== 6. Dampak dan cara menutup kebocoran banner ===")
tulis("Dampak:")
tulis("  - versi yang bocor mempersingkat pekerjaan pencarian celah (recon).")
tulis("  - penyerang bisa memilih eksploit yang paling cocok tanpa menebak.")
tulis("  - informasi OS/teknologi membantu menyusun serangan lanjutan.")
tulis("")
tulis("Mitigasi di sisi defender:")
tulis("  - Apache: ServerTokens Prod dan ServerSignature Off.")
tulis("  - PHP: expose_php = Off agar X-Powered-By tidak dikirim.")
tulis("  - SSH: Banner kustom yang netral, atau batasi akses lewat firewall.")
tulis("  - Kirim header minimum; jangan tampilkan versi di halaman error.")
tulis("  - Selalu perbarui perangkat lunak; versi lama bukan hanya 'bocor',")
tulis("    tetapi juga benar-benar rentan.")
tulis("  - Batasi layanan yang terbuka ke internet dan catat percobaan koneksi.")
tulis("")
tulis("Catatan etika:")
tulis("  - Banner grabbing sepenuhnya hanya membaca teks yang dikirim server.")
tulis("  - Tetap hanya lakukan pada sistem milik sendiri atau yang berizin.")
tulis("  - Simpan hasil pemindaian sebagai bukti izin dan dokumentasi.")


# ============================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)
path_output = os.path.join(OUTPUT_DIR, "07_hasil_banner.txt")
with open(path_output, "w", encoding="utf-8") as berkas:
    berkas.write("\n".join(catatan) + "\n")

print()
print("Catatan lengkap disimpan di:")
print(" ", path_output)
