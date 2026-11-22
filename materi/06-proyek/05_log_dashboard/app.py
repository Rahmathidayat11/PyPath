"""
PROYEK AKHIR 05 - LOG DASHBOARD
Modul: app.py - dashboard HTML dari standard library

Endpoint:
    GET /               -> halaman dashboard (auto-refresh 10 detik)
    GET /api/ringkasan  -> angka ringkasan dalam JSON
    GET /health         -> status server

Tujuan:
1. Menyajikan data log sebagai HTML tanpa framework dan tanpa file statis.
2. Menggambar tabel status, top endpoint, dan grafik batang per jam dengan CSS.
3. Menyediakan buat_server() agar mudah dipakai test dan mode --serve.

Cara menjalankan:
    python main.py --serve   -> http://127.0.0.1:8000
"""

from __future__ import annotations

import html
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from log_parser import parse_file, ringkasan

_CSS = """
* { box-sizing: border-box; }
body { margin: 0; padding: 24px; font-family: "Segoe UI", Tahoma, sans-serif;
       background: #0f172a; color: #e2e8f0; }
h1 { margin: 0 0 4px; font-size: 24px; }
.sub { color: #94a3b8; font-size: 13px; margin-bottom: 20px; }
.kartu { display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 24px; }
.kotak { flex: 1 1 180px; background: #1e293b; border: 1px solid #334155;
         border-radius: 10px; padding: 14px 16px; }
.kotak .label { color: #94a3b8; font-size: 12px; text-transform: uppercase; }
.kotak .nilai { font-size: 26px; font-weight: 600; margin-top: 6px; }
.panel { background: #1e293b; border: 1px solid #334155; border-radius: 10px;
         padding: 16px; margin-bottom: 20px; }
.panel h2 { margin: 0 0 12px; font-size: 15px; color: #cbd5e1; }
table { width: 100%; border-collapse: collapse; font-size: 14px; }
th, td { text-align: left; padding: 6px 8px; border-bottom: 1px solid #334155; }
th { color: #94a3b8; font-weight: 500; }
td.angka, th.angka { text-align: right; }
.bar { height: 8px; background: #38bdf8; border-radius: 4px; min-width: 2px; }
.bar.galat { background: #f87171; }
.chart { display: flex; align-items: flex-end; gap: 4px; height: 170px;
         padding-top: 8px; }
.jam { flex: 1; display: flex; flex-direction: column; justify-content: flex-end;
       align-items: center; height: 100%; }
.jam .balok { width: 100%; background: #38bdf8; border-radius: 3px 3px 0 0; }
.jam .tick { color: #64748b; font-size: 9px; margin-top: 4px; }
footer { color: #64748b; font-size: 12px; }
"""


def _persen(bagian: int, total: int) -> float:
    return bagian / total * 100 if total else 0.0


def render_html(data: dict, refresh_detik: int = 10) -> str:
    """Bangun halaman dashboard lengkap dari hasil ringkasan()."""
    total = int(data.get("total", 0))
    error_rate = float(data.get("error_rate", 0.0))
    jumlah_ip = int(data.get("jumlah_ip", 0))
    total_byte = int(data.get("total_byte", 0))

    baris_status = []
    for kode, jumlah in data.get("per_status", {}).items():
        kelas = "bar galat" if int(kode) >= 400 else "bar"
        baris_status.append(
            "<tr>"
            f"<td>{html.escape(str(kode))}</td>"
            f'<td class="angka">{jumlah}</td>'
            f'<td class="angka">{_persen(jumlah, total):.1f}%</td>'
            '<td><div class="{}" style="width:{:.1f}%"></div></td>'
            "</tr>".format(kelas, _persen(jumlah, total))
        )
    if not baris_status:
        baris_status.append('<tr><td colspan="4">Belum ada data log.</td></tr>')

    top = data.get("top_endpoint", [])
    maks_top = max((t["jumlah"] for t in top), default=1)
    baris_top = []
    for item in top:
        baris_top.append(
            "<tr>"
            f"<td>{html.escape(item['jalur'])}</td>"
            f'<td class="angka">{item["jumlah"]}</td>'
            '<td><div class="bar" style="width:{:.1f}%"></div></td>'
            "</tr>".format(item["jumlah"] / maks_top * 100)
        )
    if not baris_top:
        baris_top.append('<tr><td colspan="3">Belum ada data log.</td></tr>')

    per_jam = data.get("per_jam", {})
    maks_jam = max(per_jam.values(), default=0)
    kolom_jam = []
    for jam, jumlah in sorted(per_jam.items()):
        tinggi = (jumlah / maks_jam * 100) if maks_jam else 0
        kolom_jam.append(
            f'<div class="jam" title="{jam}:00 - {jumlah} permintaan">'
            f'<div class="balok" style="height:{tinggi:.1f}%"></div>'
            f'<div class="tick">{html.escape(jam)}</div>'
            "</div>"
        )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="{refresh_detik}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dashboard Log Akses</title>
<style>{_CSS}</style>
</head>
<body>
<h1>Dashboard Log Akses</h1>
<div class="sub">Diperbarui otomatis setiap {refresh_detik} detik &middot; sumber: access.log</div>

<div class="kartu">
  <div class="kotak"><div class="label">Total permintaan</div>
    <div class="nilai">{total}</div></div>
  <div class="kotak"><div class="label">Error rate</div>
    <div class="nilai">{error_rate:.2f}%</div></div>
  <div class="kotak"><div class="label">Alamat IP unik</div>
    <div class="nilai">{jumlah_ip}</div></div>
  <div class="kotak"><div class="label">Total byte</div>
    <div class="nilai">{total_byte:,}</div></div>
</div>

<div class="panel">
  <h2>Status code</h2>
  <table>
    <thead><tr><th>Kode</th><th class="angka">Jumlah</th>
      <th class="angka">Porsi</th><th>Distribusi</th></tr></thead>
    <tbody>{"".join(baris_status)}</tbody>
  </table>
</div>

<div class="panel">
  <h2>Top 5 endpoint</h2>
  <table>
    <thead><tr><th>Endpoint</th><th class="angka">Permintaan</th><th>Porsi</th></tr></thead>
    <tbody>{"".join(baris_top)}</tbody>
  </table>
</div>

<div class="panel">
  <h2>Aktivitas per jam</h2>
  <div class="chart">{"".join(kolom_jam)}</div>
</div>

<footer>Dibuat dengan http.server dari standard library Python.</footer>
</body>
</html>
"""


class ServerDashboard(ThreadingHTTPServer):
    """ThreadingHTTPServer dengan handler daemon agar shutdown cepat."""

    daemon_threads = True
    allow_reuse_address = True


class HandlerDashboard(BaseHTTPRequestHandler):
    server_version = "LogDashboard/1.0"
    path_log: Path = Path("data/access.log")

    def log_message(self, format: str, *args: Any) -> None:
        pass

    def _kirim(self, status: int, isi: bytes, tipe: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", tipe)
        self.send_header("Content-Length", str(len(isi)))
        self.end_headers()
        self.wfile.write(isi)

    def _kirim_json(self, status: int, data: dict) -> None:
        isi = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self._kirim(status, isi, "application/json; charset=utf-8")

    def do_GET(self) -> None:
        jalur = urlparse(self.path).path
        try:
            entri = parse_file(self.path_log)
        except OSError:
            entri = []
        data = ringkasan(entri)

        if jalur in ("/", "/index.html"):
            isi = render_html(data).encode("utf-8")
            self._kirim(200, isi, "text/html; charset=utf-8")
            return
        if jalur.rstrip("/") == "/api/ringkasan":
            self._kirim_json(200, data)
            return
        if jalur == "/health":
            self._kirim_json(200, {"status": "ok", "total": data["total"]})
            return
        self._kirim_json(404, {"error": "Halaman tidak ditemukan"})


def buat_server(
    host: str = "127.0.0.1",
    port: int = 0,
    path_log: str | Path = "data/access.log",
) -> ServerDashboard:
    """Membuat server dashboard (belum berjalan)."""
    kelas = type("HandlerAktif", (HandlerDashboard,), {"path_log": Path(path_log)})
    return ServerDashboard((host, port), kelas)


def jalankan_server(host: str, port: int, path_log: str | Path) -> None:
    server = buat_server(host, port, path_log)
    print(f"Dashboard berjalan di http://{host}:{server.server_address[1]}")
    print(f"Sumber log: {Path(path_log)}")
    print("Tekan Ctrl+C untuk berhenti.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
    finally:
        server.server_close()
