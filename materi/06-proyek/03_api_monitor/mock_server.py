"""
PROYEK AKHIR 03 - API MONITOR
Modul: mock_server.py - server lokal untuk diuji (bukan internet)

Endpoint yang disediakan:
    GET /sehat      -> 200 JSON, respons normal
    GET /lambat     -> 200 JSON setelah jeda (simulasi endpoint lambat)
    GET /error      -> 500 JSON (simulasi server bermasalah)
    GET /flaky      -> 503 lalu 200 bergantian (simulasi gagal sesaat)
    GET /           -> daftar endpoint

Tujuan:
1. Menyediakan lawan uji yang deterministik tanpa jaringan internet.
2. Bisa dinyalakan di thread latar (port 0 = port acak) untuk demo dan test.
3. Menunjukkan cara membuat beberapa perilaku berbeda dalam satu server.

Cara menjalankan:
    python mock_server.py        -> server di http://127.0.0.1:8050
    (biasanya dipakai lewat: python main.py --serve)
"""

from __future__ import annotations

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import urlparse

JEDA_LAMBAT = 0.35  # detik, cukup terasa lambat tanpa membuat demo menunggu lama


class ServerMock(ThreadingHTTPServer):
    """ThreadingHTTPServer dengan handler daemon agar mudah dimatikan."""

    daemon_threads = True
    allow_reuse_address = True


class HandlerMock(BaseHTTPRequestHandler):
    server_version = "MockServer/1.0"
    jeda_lambat: float = JEDA_LAMBAT
    _kunci = threading.Lock()
    _hit_flaky: int = 0

    def log_message(self, format: str, *args: Any) -> None:
        # Log bawaan dimatikan supaya output demo/test bersih.
        pass

    def _kirim_json(self, status: int, data: dict) -> None:
        isi = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(isi)))
        self.end_headers()
        self.wfile.write(isi)

    def do_GET(self) -> None:
        jalur = urlparse(self.path).path.rstrip("/") or "/"

        if jalur == "/":
            self._kirim_json(
                200,
                {
                    "status": "ok",
                    "endpoint": ["/sehat", "/lambat", "/error", "/flaky"],
                },
            )
            return

        if jalur == "/sehat":
            self._kirim_json(200, {"status": "ok", "pesan": "Endpoint sehat"})
            return

        if jalur == "/lambat":
            time.sleep(self.jeda_lambat)
            self._kirim_json(200, {"status": "ok", "pesan": "Respons lambat"})
            return

        if jalur == "/error":
            self._kirim_json(500, {"status": "error", "pesan": "Kesalahan internal simulasi"})
            return

        if jalur == "/flaky":
            with self._kunci:
                # Atribut kelas harus diubah lewat kelasnya, bukan lewat self.
                HandlerMock._hit_flaky += 1
                urutan = HandlerMock._hit_flaky
            if urutan % 2 == 1:
                self._kirim_json(503, {"status": "error", "pesan": "Gagal sesaat, coba lagi"})
            else:
                self._kirim_json(200, {"status": "ok", "pesan": "Berhasil setelah percobaan"})
            return

        self._kirim_json(404, {"status": "error", "pesan": f"Jalur '{jalur}' tidak ada"})


def buat_server(host: str = "127.0.0.1", port: int = 0) -> ServerMock:
    """Membuat server mock (belum berjalan). port=0 berarti port acak."""
    return ServerMock((host, port), HandlerMock)


def reset_hitungan() -> None:
    """Kembalikan penghitung /flaky ke awal agar demo/test deterministik."""
    with HandlerMock._kunci:
        HandlerMock._hit_flaky = 0


def jalankan_server(host: str = "127.0.0.1", port: int = 8050) -> None:
    server = buat_server(host, port)
    print(f"Mock server berjalan di http://{host}:{server.server_address[1]}")
    print("Endpoint: /sehat /lambat /error /flaky")
    print("Tekan Ctrl+C untuk berhenti.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
    finally:
        server.server_close()


if __name__ == "__main__":
    jalankan_server()
