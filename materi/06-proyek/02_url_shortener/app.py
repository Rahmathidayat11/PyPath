"""
PROYEK AKHIR 02 - URL SHORTENER
Modul: app.py - HTTP server stdlib (http.server)

Endpoint:
    POST /shorten   body JSON {"url": "...", "kode": "opsional"} -> 201
    GET  /{kode}    redirect 302 ke URL asli + menambah hitungan kunjungan
    GET  /stats     ringkasan semua link dan jumlah kunjungan (JSON)
    GET  /          info singkat service

Tujuan:
1. Menunjukkan server HTTP tanpa framework (hanya standard library).
2. Memisahkan logika penyimpanan (db.py) dari lapisan HTTP.
3. Menyediakan buat_server() yang bisa dipakai test dan mode --serve.

Cara menjalankan:
    python main.py --demo    -> skenario + unit test (server dimatikan otomatis)
    python main.py --serve   -> server nyata di http://127.0.0.1:8000
"""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from db import LinkStore, URLTidakValid


class BodyTidakValid(ValueError):
    """Body request bukan JSON objek yang bisa dipakai."""


class ServerShortener(ThreadingHTTPServer):
    """ThreadingHTTPServer dengan thread handler daemon agar shutdown cepat."""

    daemon_threads = True
    allow_reuse_address = True


class HandlerShortener(BaseHTTPRequestHandler):
    server_version = "Shortener/1.0"
    store: LinkStore
    host_publik: str = "http://127.0.0.1"

    # ---------------------------------------------------------- utilitas
    def log_message(self, format: str, *args: Any) -> None:
        # Log bawaan http.server dimatikan supaya demo/test tidak berisik.
        pass

    def _kirim_json(self, status: int, data: dict) -> None:
        isi = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(isi)))
        self.end_headers()
        self.wfile.write(isi)

    def _redirect(self, status: int, tujuan: str) -> None:
        self.send_response(status)
        self.send_header("Location", tujuan)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _baca_json(self) -> dict:
        panjang = int(self.headers.get("Content-Length") or 0)
        if panjang <= 0:
            raise BodyTidakValid('Body kosong, kirim JSON {"url": "..."}')
        mentah = self.rfile.read(panjang)
        try:
            data = json.loads(mentah.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as e:
            raise BodyTidakValid(f"Body bukan JSON valid: {e}") from e
        if not isinstance(data, dict):
            raise BodyTidakValid("Body JSON harus berupa objek")
        return data

    # ---------------------------------------------------------- POST /shorten
    def do_POST(self) -> None:
        jalur = urlparse(self.path).path.rstrip("/") or "/"
        if jalur != "/shorten":
            self._kirim_json(
                404, {"error": "Endpoint tidak dikenal", "petunjuk": "POST /shorten"}
            )
            return
        try:
            data = self._baca_json()
            link = self.store.buat_link(data.get("url", ""), data.get("kode") or None)
        except (URLTidakValid, BodyTidakValid) as e:
            self._kirim_json(400, {"error": str(e)})
            return
        except ValueError as e:
            self._kirim_json(409, {"error": str(e)})
            return
        except Exception as e:  # jaring pengaman agar server tidak mati
            self._kirim_json(500, {"error": f"Kesalahan server: {e}"})
            return

        self._kirim_json(
            201,
            {
                "kode": link["kode"],
                "url": link["url"],
                "short_url": f"{self.host_publik}/{link['kode']}",
                "dibuat": link["dibuat"],
            },
        )

    # ---------------------------------------------------------- GET
    def do_GET(self) -> None:
        jalur = urlparse(self.path).path
        if jalur in ("/", "/health"):
            self._kirim_json(
                200,
                {
                    "status": "ok",
                    "endpoint": ["POST /shorten", "GET /{kode}", "GET /stats"],
                },
            )
            return
        if jalur.rstrip("/") == "/stats":
            self._kirim_json(200, self.store.statistik())
            return

        kode = jalur.strip("/")
        if not kode or "/" in kode:
            self._kirim_json(404, {"error": "Halaman tidak ditemukan"})
            return

        link = self.store.ambil(kode)
        if not link:
            self._kirim_json(404, {"error": f"Kode '{kode}' tidak ditemukan"})
            return

        self.store.catat_kunjungan(kode)
        self._redirect(302, link["url"])


def buat_server(
    host: str = "127.0.0.1",
    port: int = 0,
    db_path: str | Path = "data/links.db",
) -> tuple[ServerShortener, LinkStore]:
    """Membuat server (belum berjalan) dan store-nya."""
    store = LinkStore(db_path)
    kelas_handler = type("HandlerAktif", (HandlerShortener,), {"store": store})
    server = ServerShortener((host, port), kelas_handler)
    kelas_handler.host_publik = f"http://{host}:{server.server_address[1]}"
    return server, store


def jalankan_server(host: str, port: int, db_path: str | Path) -> None:
    server, store = buat_server(host, port, db_path)
    print(f"URL Shortener berjalan di {store.path}")
    print(f"Basis URL : http://{host}:{server.server_address[1]}")
    print("Contoh    : curl -X POST http://127.0.0.1:8000/shorten "
          "-H \"Content-Type: application/json\" -d '{\"url\": \"https://example.com\"}'")
    print("Tekan Ctrl+C untuk berhenti.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
    finally:
        server.server_close()
