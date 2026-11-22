# Kurikulum Python Lengkap — Dari Nol sampai Backend & Cyber Security

Kumpulan modul belajar Python yang semuanya **bisa langsung dijalankan**. Setiap file bersifat mandiri, berisi penjelasan di docstring, komentar berbahasa Indonesia, dan output contoh saat dieksekusi.

- Python yang dipakai: **3.10+** (diuji dengan Python 3.12 di Windows)
- Sebagian besar materi memakai **standard library** (tanpa install apa pun)
- Materi lanjutan (Flask, FastAPI, pandas, numpy, matplotlib, openpyxl, BeautifulSoup, cryptography) bersifat **opsional** dan punya fallback, jadi tetap jalan walau belum di-install

---

## Struktur Folder

```
python/
├── 01-dasar/            Fondasi Python: sintaks, tipe data, fungsi, OOP, file
├── 02-menengah/         Type hint, decorator, generator, testing, concurrency, async
├── 03-backend/          REST API, HTTP server, SQLite, Flask/FastAPI, auth token
├── 04-data/             CSV, JSON, statistik, scraping, otomasi file, ETL
├── 05-cybersecurity/    Hashing, kriptografi, scanner, log analysis, forensik
└── 06-proyek/           5 proyek akhir lengkap dengan unit test
```

Urutan belajar yang disarankan: **01 → 02 → (03 atau 04) → 05 → 06**.

---

## Cara Menjalankan

Jalankan dari terminal, di dalam folder modul:

```powershell
cd 01-dasar
python 01_hello_world.py
```

Untuk file yang punya menu interaktif, gunakan flag:

```powershell
python 04_input_output.py --interactive
python 15_mini_project.py --interactive
```

Semua file lain **tanpa argumen = mode demo otomatis** (langsung selesai, aman untuk uji cepat).

Cek semua file dalam satu folder sekaligus:

```powershell
Get-ChildItem -Filter *.py | ForEach-Object { python $_.FullName }
```

---

## 01-dasar — Fondasi

| File | Materi |
|---|---|
| `01_hello_world.py` | print, komentar, docstring, escape, f-string |
| `02_variabel_dan_tipe.py` | int/float/complex/bool/str/None, casting, `type()` |
| `03_operator.py` | aritmatika, perbandingan, logika, bitwise, prioritas |
| `04_input_output.py` | `input()`, format angka & tabel, argumen CLI |
| `05_percabangan.py` | if/elif/else, truthiness, ternary, `match-case` |
| `06_perulangan.py` | for, while, range, break/continue/else, nested loop |
| `07_struktur_data.py` | list, tuple, set, dict, slicing, copy vs reference |
| `08_string.py` | method string, slicing, regex slug, encoding |
| `09_fungsi.py` | parameter, `*args`/`**kwargs`, scope, rekursi, closure |
| `10_file_dan_exception.py` | file teks/JSON/CSV, `pathlib`, try/except, custom exception |
| `11_oop.py` | class, inheritance, property, abstract class, dataclass |
| `12_modul_paket.py` | import, package, `__name__ == "__main__"` |
| `13_fitur_lanjutan.py` | comprehension, lambda, generator, decorator, iterator |
| `14_standard_library.py` | datetime, random, collections, itertools, re, hashlib |
| `15_mini_project.py` | kalkulator, konversi suhu, to-do list, cek prima |
| `paket_matematika/` | contoh package: geometri & statistik |

Latihan: ubah nilai di dalam file, jalankan ulang, lalu prediksi output sebelum melihat hasil.

---

## 02-menengah — Naik Level

| File | Materi |
|---|---|
| `01_type_hint_dataclass.py` | type hint, TypedDict, Enum, Protocol, dataclass |
| `02_context_manager.py` | `with`, `__enter__`/`__exit__`, `contextmanager` |
| `03_decorator_lanjutan.py` | decorator berargumen, class decorator, cache, retry |
| `04_generator_iterator.py` | yield, pipeline, `yield from`, lazy evaluation |
| `05_regex_lanjutan.py` | named group, lookahead, parsing log, validasi |
| `06_collections_itertools.py` | Counter, defaultdict, deque, ChainMap, itertools |
| `07_logging.py` | logger, level, handler, file log, exception logging |
| `08_testing_unittest.py` | assert, setUp/tearDown, subTest, mock |
| `09_threading_concurrency.py` | Thread, Lock, Queue, ThreadPoolExecutor, GIL |
| `10_multiprocessing.py` | ProcessPoolExecutor untuk CPU-bound |
| `11_async_await.py` | coroutine, `gather`, TaskGroup, timeout |
| `12_design_patterns.py` | Singleton, Factory, Strategy, Observer, Repository |
| `13_clean_code_refactor.py` | refactor kode buruk → rapi (DRY, KISS) |
| `latihan/` | 3 paket soal + jawaban dengan `assert` |

---

## 03-backend — Web & API

| File | Materi |
|---|---|
| `01_http_server_stdlib.py` | REST CRUD memakai `http.server` + `urllib` |
| `02_sqlite_crud.py` | CRUD database, parameter query, transaction |
| `03_flask_crud.py` | Flask CRUD + error handler |
| `04_fastapi_crud.py` | FastAPI + Pydantic + TestClient |
| `05_auth_jwt.py` | PBKDF2 password hashing + token HMAC (edukasi) |
| `06_rest_client.py` | konsumen API: GET/POST, header, timeout, error |
| `07_config_env.py` | konfigurasi `.env` & environment variable |
| `08_upload_file_stdlib.py` | upload & download file via HTTP |
| `09_api_pagination_filter.py` | pagination, search, sort, validasi query |
| `10_arsitektur_berlapis.py` | Router → Service → Repository → Model |
| `11_validasi_dan_error.py` | validasi body, error JSON konsisten, rate limit |
| `mini_api/` | package API lengkap + 14 unit test |

Menjalankan API sungguhan:

```powershell
python 01_http_server_stdlib.py --serve
python 03_flask_crud.py --serve      # butuh: pip install flask
python 04_fastapi_crud.py            # lihat --help
```

---

## 04-data — Data & Otomasi

| File | Materi |
|---|---|
| `01_csv_laporan.py` | generate CSV, agregasi omzet, laporan |
| `02_json_transformasi.py` | flatten JSON bersarang, grouping, ekspor CSV |
| `03_statistika_stdlib.py` | mean/median/modus/stdev, korelasi, outlier IQR |
| `04_numpy_dasar.py` | array, slicing, broadcasting (fallback list) |
| `05_pandas_analisis.py` | DataFrame, groupby, missing value (fallback CSV) |
| `06_visualisasi.py` | grafik matplotlib → PNG (fallback grafik ASCII) |
| `07_web_scraping_stdlib.py` | parsing HTML dengan `html.parser` |
| `08_web_scraping_bs4.py` | BeautifulSoup (fallback stdlib) |
| `09_otomasi_file.py` | rapikan folder berdasarkan ekstensi + rename |
| `10_excel_openpyxl.py` | tulis/baca XLSX (fallback CSV) |
| `11_etl_pipeline.py` | Extract → Transform → Load + metrik kualitas |
| `12_data_quality.py` | deteksi duplikat, missing, tipe salah, outlier |

Semua output ditulis ke `04-data/_output/`.

Install library data (opsional):

```powershell
pip install numpy pandas matplotlib openpyxl beautifulsoup4
```

---

## 05-cybersecurity — Keamanan & Forensik

> **Etika:** seluruh materi hanya untuk edukasi. Gunakan hanya pada sistem milik sendiri atau yang Anda punya izin tertulis. Default semua alat di sini adalah `127.0.0.1`.

| File | Materi |
|---|---|
| `01_hashing_password.py` | MD5/SHA, salt, PBKDF2, `compare_digest` |
| `02_enkripsi_simetris.py` | XOR stream cipher (edukasi), Fernet (opsional) |
| `03_caesar_dan_vigenere.py` | cipher klasik, brute force, frequency analysis |
| `04_encoding_dan_base64.py` | base64, hex, URL encoding, decode JWT |
| `05_password_strength.py` | skor password, entropi, estimasi brute force |
| `06_port_scanner.py` | TCP connect scan + ThreadPoolExecutor (localhost) |
| `07_banner_grabber.py` | ambil & analisis banner service |
| `08_log_analyzer.py` | deteksi brute force & account takeover dari log |
| `09_file_integrity_checker.py` | manifest SHA-256, deteksi file berubah/hilang |
| `10_steganografi_lsb.py` | sisip & ekstrak pesan pada gambar PPM |
| `11_web_vuln_demo.py` | demo SQLi & XSS versi rentan vs versi aman |
| `12_forensik_file.py` | magic bytes, entropi Shannon, ekstraksi string |
| `13_jaringan_info.py` | hostname, IP lokal, interface, port & protokol |
| `14_secure_coding_checklist.py` | checklist kode aman: salah vs benar |

---

## 06-proyek — Proyek Akhir

| Proyek | Fitur | Test |
|---|---|---|
| `01_cli_task_manager` | CLI task manager (add/list/done/delete/stats) + JSON storage | 18 |
| `02_url_shortener` | URL shortener HTTP + SQLite + redirect + statistik | 8 |
| `03_api_monitor` | monitor endpoint, latency, retry, laporan JSON | 16 |
| `04_password_vault` | vault terenkripsi (PBKDF2 + HMAC integrity check) | 24 |
| `05_log_dashboard` | parser log + dashboard HTML + chart per jam | 14 |

Menjalankan:

```powershell
cd 06-proyek\01_cli_task_manager
python main.py            # demo otomatis
python -m unittest -v     # unit test
```

---

## Ringkasan Perintah

```powershell
# 1. Cek versi Python
python --version

# 2. Jalankan satu file
python 01-dasar\09_fungsi.py

# 3. Jalankan semua file di satu modul
Get-ChildItem 01-dasar -Filter *.py | ForEach-Object { python $_.FullName }

# 4. Jalankan semua unit test proyek
Get-ChildItem 06-proyek -Directory | ForEach-Object {
    Push-Location $_.FullName
    python -m unittest discover -v
    Pop-Location
}
```

## Tips Belajar

1. Baca docstring di awal file, lalu jalankan dan cocokkan dengan output.
2. Ubah satu nilai/parameter, jalankan lagi, dan tebak hasilnya lebih dulu.
3. Ketik ulang contoh tanpa melihat (mengetik lebih efektif daripada menyalin).
4. Setelah tiap modul, kerjakan bagian latihan sebelum lanjut.
5. Untuk modul 05, selalu baca bagian etika dan batasan hukumnya.
