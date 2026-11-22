"""
MODUL 05 - CYBER SECURITY
File 13: Informasi Jaringan dengan Standard Library

Tujuan:
1. Menampilkan hostname dan FQDN mesin lokal.
2. Melakukan resolusi nama lokalhost lewat getaddrinfo (IPv4 & IPv6).
3. Menemukan IP lokal dengan trik UDP socket (tanpa mengirim paket).
4. Mendaftar nama interface memakai socket.if_nameindex() bila tersedia.
5. Menjelaskan konsep port dan protokol (TCP/UDP) beserta contohnya.
6. Melakukan DNS lookup lokal dengan penanganan error yang rapi.

Peringatan:
Materi ini untuk EDUKASI. Pemindaian port atau pengintaian jaringan hanya
boleh dilakukan pada jaringan/perangkat milik sendiri atau yang Anda punya
izin tertulis. Memindai jaringan orang lain tanpa izin adalah tindakan ilegal.

Cara menjalankan:
    python 13_jaringan_info.py
"""

import json
import os
import platform
import socket
import sys
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "_output")

NAMA_KELUARGA = {
    socket.AF_INET: "IPv4",
    socket.AF_INET6: "IPv6",
    getattr(socket, "AF_UNIX", -1): "Unix socket",
}
NAMA_TIPE = {
    socket.SOCK_STREAM: "TCP (SOCK_STREAM)",
    socket.SOCK_DGRAM: "UDP (SOCK_DGRAM)",
    getattr(socket, "SOCK_RAW", -1): "RAW",
}


# ============================================================
print("PERINGATAN: materi edukasi. Hanya periksa jaringan/perangkat milik")
print("sendiri atau yang Anda punya izin tertulis.\n")


# ============================================================
print("=== 1. Informasi platform & hostname ===")

info_platform = {
    "sistem": platform.system(),
    "rilis": platform.release(),
    "arsitektur": platform.machine(),
    "python": sys.version.split()[0],
}

for kunci, nilai in info_platform.items():
    print(f"  {kunci:<12}: {nilai}")

try:
    hostname = socket.gethostname()
    print(f"  {'hostname':<12}: {hostname}")
except OSError as err:
    hostname = "tidak-diketahui"
    print(f"  hostname    : gagal diambil ({err})")

try:
    print(f"  {'fqdn':<12}: {socket.getfqdn()}")
except OSError as err:
    print(f"  fqdn        : gagal diambil ({err})")


# ============================================================
print("\n=== 2. Resolusi nama 'localhost' dengan getaddrinfo ===")
print("getaddrinfo = fungsi pusat: dari nama+port menjadi daftar alamat.")


def tampilkan_getaddrinfo(host, port):
    """Menampilkan hasil getaddrinfo secara ringkas; return daftar dict."""
    baris = []
    try:
        hasil = socket.getaddrinfo(host, port, proto=socket.IPPROTO_TCP)
    except socket.gaierror as err:
        print(f"  [GAGAL] {host}:{port} -> {err}")
        return baris

    print(f"  {host}:{port} menghasilkan {len(hasil)} kandidat:")
    for keluarga, tipe, proto, _canon, sockaddr in hasil:
        ip = sockaddr[0]
        keterangan = NAMA_KELUARGA.get(keluarga, str(keluarga))
        print(f"    - {keterangan:<5} {ip}")
        baris.append({"host": host, "port": port, "ip": ip, "keluarga": keterangan})
    return baris


hasil_localhost = tampilkan_getaddrinfo("localhost", 80)


# ============================================================
print("\n=== 3. Menemukan IP lokal dengan trik UDP socket ===")
print("Socket UDP 'connect' tidak mengirim paket; hanya memilih route keluar.")


def ip_lokal():
    """Mengambil IP lokal yang dipakai untuk keluar jaringan."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.settimeout(0.5)
        s.connect(("8.8.8.8", 80))  # tidak ada paket yang dikirim
        return s.getsockname()[0], None
    except OSError as err:
        # Fallback: resolusi hostname sendiri (bisa gagal bila tanpa jaringan)
        try:
            return socket.gethostbyname(socket.gethostname()), None
        except OSError:
            return None, str(err)
    finally:
        s.close()


ip, err_ip = ip_lokal()
if ip:
    print(f"  IP lokal terdeteksi: {ip}")
else:
    print(f"  IP lokal tidak terdeteksi (tanpa jaringan?): {err_ip}")


# ============================================================
print("\n=== 4. Daftar interface jaringan ===")

interface = []
BATAS_TAMPIL = 12
if hasattr(socket, "if_nameindex"):
    try:
        for indeks, nama in socket.if_nameindex():
            interface.append({"indeks": indeks, "nama": nama})
            if len(interface) <= BATAS_TAMPIL:
                print(f"  [{indeks}] {nama}")
        sisa = len(interface) - BATAS_TAMPIL
        if sisa > 0:
            print(f"  ... dan {sisa} interface lain (lengkap ada di file JSON)")
    except OSError as err:
        print(f"  if_nameindex gagal: {err}")
else:
    print("  socket.if_nameindex() tidak tersedia di platform ini.")
    print("  (Windows lama / sebagian Python build tidak menyediakannya.)")

if not interface:
    print("  Tidak ada interface yang bisa didaftar, lanjut ke bagian berikutnya.")


# ============================================================
print("\n=== 5. Port dan protokol ===")
print("Port = nomor pintu layanan pada sebuah IP (0-65535).")
print("  - Well-known : 0-1023 (butuh hak admin untuk mengikat)")
print("  - Registered : 1024-49151")
print("  - Dinamis    : 49152-65535 (port klien sementara)\n")

daftar_port = [
    (22, "tcp", "SSH - akses remote terenkripsi"),
    (53, "udp", "DNS - menerjemahkan nama domain ke IP"),
    (80, "tcp", "HTTP - web tanpa enkripsi"),
    (443, "tcp", "HTTPS - web terenkripsi TLS"),
    (3306, "tcp", "MySQL"),
    (5432, "tcp", "PostgreSQL"),
]

print(f"{'Port':<7}{'Protokol':<10}{'Layanan'}")
print("-" * 56)
for port, protokol, keterangan in daftar_port:
    print(f"{port:<7}{protokol.upper():<10}{keterangan}")

print("\nCek port dari database layanan sistem (socket.getservbyname):")
for nama_layanan in ("http", "https", "domain", "ssh"):
    try:
        port = socket.getservbyname(nama_layanan)
        print(f"  {nama_layanan:<8} -> {port}")
    except OSError:
        print(f"  {nama_layanan:<8} -> tidak terdaftar di sistem ini")


# ============================================================
print("\n=== 6. DNS lookup lokal ===")

target_lokal = [hostname, "localhost"]
hasil_dns = []
for nama in target_lokal:
    print(f"  Mencari '{nama}':")
    try:
        alamat = socket.gethostbyname_ex(nama)
        print(f"    nama kanonik : {alamat[0]}")
        print(f"    alias        : {alamat[1] or '(tidak ada)'}")
        print(f"    alamat IPv4  : {alamat[2]}")
        hasil_dns.append({"nama": nama, "ip": alamat[2]})
    except socket.gaierror as err:
        print(f"    gagal: {err}")

print("\nUji penanganan error untuk nama yang tidak ada:")
try:
    socket.getaddrinfo("tidak-ada-host.invalid", 80)
except socket.gaierror as err:
    print(f"  [tertangkap] gaierror: {err}")

print("\nUji lookup publik (butuh internet, aman bila gagal):")
mulai = time.perf_counter()
try:
    hasil = socket.getaddrinfo("example.com", 443, proto=socket.IPPROTO_TCP)
    ip_publik = sorted({item[4][0] for item in hasil})
    print(f"  example.com -> {ip_publik} "
          f"({(time.perf_counter() - mulai) * 1000:.0f} ms)")
    dns_publik = ip_publik
except (socket.gaierror, OSError) as err:
    print(f"  Tidak dapat melakukan lookup publik (offline/DNS diblokir): {err}")
    dns_publik = []


# ============================================================
print("\n=== 7. Menyimpan ringkasan ===")

ringkasan = {
    "platform": info_platform,
    "hostname": hostname,
    "ip_lokal": ip,
    "interface": interface,
    "localhost": hasil_localhost,
    "dns_lokal": hasil_dns,
    "dns_publik_example_com": dns_publik,
    "port_referensi": [
        {"port": p, "protokol": pr, "layanan": ket} for p, pr, ket in daftar_port
    ],
}

os.makedirs(OUTPUT_DIR, exist_ok=True)
PATH_RINGKASAN = os.path.join(OUTPUT_DIR, "13_info_jaringan.json")
with open(PATH_RINGKASAN, "w", encoding="utf-8") as f:
    json.dump(ringkasan, f, indent=2, ensure_ascii=False)

print(f"Ringkasan disimpan: {PATH_RINGKASAN}")
print()
print("CATATAN PENTING:")
print("  - Informasi ini hanya deskriptif; tidak ada pemindaian port.")
print("  - IP lokal bisa berubah (DHCP) dan bukan alamat publik Anda.")
print("  - Untuk mengetahui IP publik dibutuhkan layanan eksternal.")
print()
print("RINGKASAN PRAKTIK AMAN:")
print("  - Tutup port yang tidak dipakai; firewall default-deny.")
print("  - Jangan ekspos database (3306/5432) ke internet.")
print("  - Pakai HTTPS (443), bukan HTTP (80), untuk data sensitif.")
print("  - Pemindaian port hanya pada host milik sendiri / berizin.")
