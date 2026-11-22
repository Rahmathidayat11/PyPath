"""
MODUL 01 - DASAR PYTHON
File 01: Hello World & Cara Kerja Program

Tujuan:
1. Menjalankan program Python pertama.
2. Memahami komentar, docstring, dan escape character.
3. Memahami output ke terminal.

Cara menjalankan:
    python 01_hello_world.py
"""

# Ini adalah komentar satu baris. Komentar tidak dijalankan oleh Python.

# Docstring (di awal file/fungsi/class) dipakai sebagai dokumentasi.
# Bisa dibaca lewat: print(__doc__)

print("Hello, World!")
print("Saya sedang belajar Python.")

# print() bisa menerima banyak argumen dan pemisah (sep) serta akhir baris (end)
print("Python", "itu", "menyenangkan", sep=" | ")
print("Baris ini tidak pindah baris...", end=" ")
print("...lanjutan di baris yang sama.")

# Escape character di dalam string
print("Tab:\t> di sini ada tab")
print("Baris baru:\n> ini baris kedua")
print("Tanda kutip: \"Python\" dan 'Python'")

# Raw string: backslash dianggap karakter biasa (berguna untuk Windows path & regex)
print(r"C:\Users\WIN11\Desktop")

# f-string: cara modern menyisipkan variabel ke dalam teks
nama = "Pemula"
tahun = 2026
print(f"Halo {nama}, selamat belajar di tahun {tahun}!")

# Beberapa baris string dengan triple quotes
pesan = """Ini string
yang terdiri dari
beberapa baris."""
print(pesan)

# Melihat versi Python yang dipakai
import sys

print(f"\nVersi Python: {sys.version.split()[0]}")
print(f"Platform    : {sys.platform}")
