"""
MODUL 05 - CYBER SECURITY
File 08: Log Analyzer - Deteksi Brute Force dari Log Autentikasi

Tujuan:
1. Membuat log autentikasi contoh (mirip /var/log/auth.log) untuk latihan.
2. Mengurai baris log dengan regex menjadi data terstruktur.
3. Mendeteksi IP yang gagal login berulang (>= 5 kali).
4. Mendeteksi pola "login sukses setelah banyak gagal" (indikasi akun dibobol).
5. Membuat ringkasan aktivitas per jam.
6. Menyimpan laporan analisis ke folder _output dalam bentuk JSON.

Peringatan:
Materi ini untuk EDUKASI KEAMANAN DEFENSIF. Semua log di sini adalah data
sintetis buatan sendiri. Gunakan teknik analisis ini hanya pada sistem
milik sendiri atau yang Anda punya izin tertulis. Memantau log sistem
orang lain tanpa izin adalah tindakan ilegal.

Cara menjalankan:
    python 08_log_analyzer.py
"""

import json
import os
import re
from collections import Counter, defaultdict

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_output")
AMBANG_GAGAL = 5            # IP dianggap brute force bila gagal >= 5 kali
AMBANG_GAGAL_SEBELUM_SUKSES = 3  # gagal sebelum sukses yang dianggap mencurigakan


# ============================================================
print("PERINGATAN: materi edukasi defensif. Hanya untuk sistem milik sendiri")
print("atau yang Anda punya izin tertulis.\n")


# ============================================================
print("=== 1. Membuat log autentikasi contoh ===")

PORT = 40000
PID = 2211


def buat_kejadian(jam, menit, detik, ip, user, jenis, invalid=False):
    """Membuat satu kejadian autentikasi (dict) beserta nomor port-nya."""
    return {
        "jam": jam,
        "menit": menit,
        "detik": detik,
        "ip": ip,
        "user": user,
        "jenis": jenis,          # "GAGAL" atau "SUKSES"
        "invalid": invalid,      # True bila user tidak dikenal
    }


kejadian = [
    # Skenario A: brute force ke user admin, lalu BERHASIL (akun bobol)
    buat_kejadian(2, 10, 1, "203.0.113.45", "admin", "GAGAL"),
    buat_kejadian(2, 10, 18, "203.0.113.45", "admin", "GAGAL"),
    buat_kejadian(2, 10, 39, "203.0.113.45", "admin", "GAGAL"),
    buat_kejadian(2, 11, 2, "203.0.113.45", "admin", "GAGAL"),
    buat_kejadian(2, 11, 25, "203.0.113.45", "admin", "GAGAL"),
    buat_kejadian(2, 11, 51, "203.0.113.45", "admin", "GAGAL"),
    buat_kejadian(2, 12, 40, "203.0.113.45", "admin", "SUKSES"),

    # Skenario B: brute force ke banyak user umum, tidak pernah berhasil
    buat_kejadian(3, 5, 10, "198.51.100.77", "root", "GAGAL"),
    buat_kejadian(3, 5, 26, "198.51.100.77", "oracle", "GAGAL", True),
    buat_kejadian(3, 5, 44, "198.51.100.77", "test", "GAGAL", True),
    buat_kejadian(3, 6, 3, "198.51.100.77", "postgres", "GAGAL", True),
    buat_kejadian(3, 6, 27, "198.51.100.77", "admin", "GAGAL"),

    # Skenario C: user sah salah password 2x lalu berhasil (bukan serangan)
    buat_kejadian(9, 14, 3, "192.0.2.10", "budi", "GAGAL"),
    buat_kejadian(9, 14, 21, "192.0.2.10", "budi", "GAGAL"),
    buat_kejadian(9, 14, 50, "192.0.2.10", "budi", "SUKSES"),

    # Skenario D: login normal
    buat_kejadian(10, 2, 11, "192.0.2.22", "sari", "SUKSES"),

    # Skenario E: satu percobaan gagal saja
    buat_kejadian(11, 30, 9, "203.0.113.99", "andi", "GAGAL"),

    # Skenario F: botnet malam, 5 gagal cepat
    buat_kejadian(23, 41, 2, "198.51.100.200", "root", "GAGAL"),
    buat_kejadian(23, 41, 14, "198.51.100.200", "root", "GAGAL"),
    buat_kejadian(23, 41, 29, "198.51.100.200", "admin", "GAGAL"),
    buat_kejadian(23, 42, 5, "198.51.100.200", "ubuntu", "GAGAL", True),
    buat_kejadian(23, 43, 30, "198.51.100.200", "pi", "GAGAL", True),
]

# Urutkan berdasarkan waktu supaya analisis urutan "gagal lalu sukses" valid
kejadian.sort(key=lambda e: (e["jam"], e["menit"], e["detik"]))

for i, e in enumerate(kejadian):
    e["port"] = PORT + i * 7


def format_baris(e):
    """Membentuk satu baris log bergaya syslog/auth.log."""
    if e["jenis"] == "GAGAL":
        sasaran = "invalid user " + e["user"] if e["invalid"] else e["user"]
        pesan = (
            f"Failed password for {sasaran} from {e['ip']} "
            f"port {e['port']} ssh2"
        )
    else:
        pesan = (
            f"Accepted password for {e['user']} from {e['ip']} "
            f"port {e['port']} ssh2"
        )
    return (
        f"Nov  1 {e['jam']:02d}:{e['menit']:02d}:{e['detik']:02d} "
        f"server sshd[{PID}]: {pesan}"
    )


baris_log = [format_baris(e) for e in kejadian]

os.makedirs(OUTPUT_DIR, exist_ok=True)
PATH_LOG = os.path.join(OUTPUT_DIR, "08_sample_auth.log")
with open(PATH_LOG, "w", encoding="utf-8") as f:
    f.write("\n".join(baris_log) + "\n")

print(f"Total baris log : {len(baris_log)}")
print(f"File log        : {PATH_LOG}")
print("\nContoh 4 baris pertama:")
for b in baris_log[:4]:
    print("  " + b)
print("\nContoh blok brute force (skenario A):")
for b in [x for x in baris_log if "203.0.113.45" in x][:3]:
    print("  " + b)


# ============================================================
print("\n=== 2. Parser regex: dari teks menjadi data ===")

# Regex untuk "kerangka" baris syslog
POLA_BARIS = re.compile(
    r"^(?P<bulan>[A-Z][a-z]{2})\s+(?P<tanggal>\d{1,2})\s+"
    r"(?P<jam>\d{2}):(?P<menit>\d{2}):(?P<detik>\d{2})\s+"
    r"(?P<host>\S+)\s+sshd\[(?P<pid>\d+)\]:\s+(?P<pesan>.+)$"
)

# Regex untuk isi pesan
POLA_GAGAL = re.compile(
    r"^Failed password for (?:invalid user )?(?P<user>\S+) from "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) port (?P<port>\d+)"
)
POLA_SUKSES = re.compile(
    r"^Accepted password for (?P<user>\S+) from "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) port (?P<port>\d+)"
)


def parse_baris(baris):
    """Mengubah satu baris log menjadi dict, atau None bila tidak dikenali."""
    cocok = POLA_BARIS.match(baris)
    if not cocok:
        return None
    data = cocok.groupdict()
    data["jam"] = int(data["jam"])
    data["menit"] = int(data["menit"])
    data["detik"] = int(data["detik"])
    pesan = data["pesan"]

    gagal = POLA_GAGAL.match(pesan)
    if gagal:
        data.update(gagal.groupdict())
        data["jenis"] = "GAGAL"
        data["invalid"] = "invalid user" in pesan
        return data

    sukses = POLA_SUKSES.match(pesan)
    if sukses:
        data.update(sukses.groupdict())
        data["jenis"] = "SUKSES"
        data["invalid"] = False
        return data

    return None  # jenis pesan lain (misal "Disconnected from ...")


hasil_parse = []
gagal_parse = 0
for b in baris_log:
    item = parse_baris(b)
    if item is None:
        gagal_parse += 1
    else:
        hasil_parse.append(item)

print(f"Baris terbaca   : {len(hasil_parse)}/{len(baris_log)}")
print(f"Baris tak cocok : {gagal_parse}")

print("\nContoh hasil parsing (5 data pertama):")
for d in hasil_parse[:5]:
    print(
        f"  {d['jam']:02d}:{d['menit']:02d}:{d['detik']:02d} "
        f"{d['jenis']:<6} user={d['user']:<9} ip={d['ip']}"
    )


# ============================================================
print(f"\n=== 3. Deteksi IP dengan gagal login berulang (>= {AMBANG_GAGAL}) ===")

gagal_per_ip = Counter(d["ip"] for d in hasil_parse if d["jenis"] == "GAGAL")
sukses_per_ip = Counter(d["ip"] for d in hasil_parse if d["jenis"] == "SUKSES")

print(f"{'IP':<18}{'Gagal':>6}{'Sukses':>8}   Status")
print("-" * 56)
ip_mencurigakan = []
for ip, jumlah in gagal_per_ip.most_common():
    if jumlah >= AMBANG_GAGAL:
        status = "BRUTE FORCE"
        ip_mencurigakan.append(
            {"ip": ip, "gagal": jumlah, "sukses": sukses_per_ip.get(ip, 0)}
        )
    else:
        status = "normal"
    print(f"{ip:<18}{jumlah:>6}{sukses_per_ip.get(ip, 0):>8}   {status}")


# ============================================================
print("\n=== 4. Login sukses SETELAH banyak gagal ===")
print("Urutan kejadian diperiksa per IP: berapa gagal sebelum sukses pertama.\n")

jejak_per_ip = defaultdict(list)
for d in hasil_parse:
    jejak_per_ip[d["ip"]].append(d)

temuan_sukses_setelah_gagal = []
for ip, jejak in jejak_per_ip.items():
    jumlah_gagal = 0
    for d in jejak:
        if d["jenis"] == "GAGAL":
            jumlah_gagal += 1
        elif d["jenis"] == "SUKSES":
            if jumlah_gagal >= AMBANG_GAGAL_SEBELUM_SUKSES:
                temuan_sukses_setelah_gagal.append(
                    {
                        "ip": ip,
                        "user": d["user"],
                        "jam": f"{d['jam']:02d}:{d['menit']:02d}:{d['detik']:02d}",
                        "gagal_sebelumnya": jumlah_gagal,
                    }
                )
                print(
                    f"  [ALERT] {ip:<16} sukses sebagai '{d['user']}' pada "
                    f"{int(d['jam']):02d}:{int(d['menit']):02d}:{int(d['detik']):02d} "
                    f"setelah {jumlah_gagal} kegagalan"
                )
            jumlah_gagal = 0

if not temuan_sukses_setelah_gagal:
    print("  Tidak ada pola mencurigakan.")
else:
    print(
        f"\n  Kesimpulan: {len(temuan_sukses_setelah_gagal)} akun berpotensi "
        "sudah diambil alih. Segera reset password & blokir IP."
    )


# ============================================================
print("\n=== 5. Ringkasan aktivitas per jam ===")

per_jam = defaultdict(lambda: {"GAGAL": 0, "SUKSES": 0})
for d in hasil_parse:
    per_jam[int(d["jam"])][d["jenis"]] += 1

print(f"{'Jam':<6}{'Gagal':>7}{'Sukses':>8}{'Total':>7}   Grafik kegagalan")
print("-" * 58)
for jam in sorted(per_jam):
    g = per_jam[jam]["GAGAL"]
    s = per_jam[jam]["SUKSES"]
    print(f"{jam:02d}:00 {g:>7}{s:>8}{g + s:>7}   {'#' * g}")


# ============================================================
print("\n=== 6. Menyimpan laporan analisis ke JSON ===")

laporan = {
    "sumber_log": os.path.basename(PATH_LOG),
    "total_baris": len(baris_log),
    "total_terbaca": len(hasil_parse),
    "ambang_gagal_brute_force": AMBANG_GAGAL,
    "statistik": {
        "gagal": sum(gagal_per_ip.values()),
        "sukses": sum(sukses_per_ip.values()),
        "ip_unik": len(jejak_per_ip),
        "user_unik": len({d["user"] for d in hasil_parse}),
    },
    "ip_brute_force": ip_mencurigakan,
    "sukses_setelah_banyak_gagal": temuan_sukses_setelah_gagal,
    "ringkasan_per_jam": {
        f"{jam:02d}:00": per_jam[jam] for jam in sorted(per_jam)
    },
}

PATH_LAPORAN = os.path.join(OUTPUT_DIR, "08_laporan_analisis_log.json")
with open(PATH_LAPORAN, "w", encoding="utf-8") as f:
    json.dump(laporan, f, indent=2, ensure_ascii=False)

print(f"Laporan disimpan: {PATH_LAPORAN}")
print(f"IP brute force  : {[i['ip'] for i in ip_mencurigakan]}")
print(f"Insiden takeover: {len(temuan_sukses_setelah_gagal)}")

print()
print("RINGKASAN PRAKTIK AMAN:")
print("  1. Batasi percobaan login per IP dan per akun (rate limiting).")
print("  2. Pakai autentikasi kunci (SSH key) dan nonaktifkan login root.")
print("  3. Kirim log ke server terpusat agar tidak bisa dihapus penyerang.")
print("  4. Buat alert otomatis untuk pola gagal berulang dan takeover.")
print("  5. Parse log dengan regex yang ketat, jangan asal split spasi.")
