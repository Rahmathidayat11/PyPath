"""
MODUL 01 - DASAR PYTHON
File 15: Mini Project CLI (gabungan semua materi dasar)

Fitur:
1. Kalkulator
2. Konversi suhu
3. To-Do List (disimpan ke JSON)
4. Cek bilangan prima

Cara menjalankan:
    python 15_mini_project.py            -> menu interaktif
    python 15_mini_project.py --demo     -> demo otomatis semua fitur
"""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "_output" / "todo.json"


# ============================================================
# Bagian 1: Logika (mudah diuji tanpa input)
# ============================================================
def kalkulator(a: float, operator: str, b: float) -> float:
    """Menghitung dua angka berdasarkan operator."""
    operasi = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y,
    }
    if operator not in operasi:
        raise ValueError(f"Operator tidak dikenal: {operator}")
    if operator == "/" and b == 0:
        raise ZeroDivisionError("Tidak bisa membagi dengan nol")
    return operasi[operator](a, b)


def konversi_suhu(nilai: float, dari: str, ke: str) -> float:
    """Konversi suhu antara C, F, K."""
    dari, ke = dari.upper(), ke.upper()
    if dari == ke:
        return nilai

    # Normalisasi ke Celsius dulu
    if dari == "C":
        celsius = nilai
    elif dari == "F":
        celsius = (nilai - 32) * 5 / 9
    elif dari == "K":
        celsius = nilai - 273.15
    else:
        raise ValueError(f"Satuan tidak dikenal: {dari}")

    if ke == "C":
        return celsius
    if ke == "F":
        return celsius * 9 / 5 + 32
    if ke == "K":
        return celsius + 273.15
    raise ValueError(f"Satuan tidak dikenal: {ke}")


def is_prima(n: int) -> bool:
    """Mengecek bilangan prima dengan optimasi akar kuadrat."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


class TodoList:
    """To-Do list sederhana dengan penyimpanan JSON."""

    def __init__(self, path: Path = DATA_FILE):
        self.path = path
        self.items: list[dict] = []
        self.muat()

    def muat(self):
        if self.path.exists():
            try:
                self.items = json.loads(self.path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                self.items = []
        else:
            self.items = []

    def simpan(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(self.items, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    def tambah(self, tugas: str) -> dict:
        tugas = tugas.strip()
        if not tugas:
            raise ValueError("Tugas tidak boleh kosong")
        item = {"id": len(self.items) + 1, "tugas": tugas, "selesai": False}
        self.items.append(item)
        self.simpan()
        return item

    def selesai(self, id_tugas: int) -> bool:
        for item in self.items:
            if item["id"] == id_tugas:
                item["selesai"] = True
                self.simpan()
                return True
        return False

    def hapus(self, id_tugas: int) -> bool:
        awal = len(self.items)
        self.items = [i for i in self.items if i["id"] != id_tugas]
        if len(self.items) != awal:
            # rapikan ulang id
            for index, item in enumerate(self.items, start=1):
                item["id"] = index
            self.simpan()
            return True
        return False

    def daftar(self) -> list[dict]:
        return self.items


# ============================================================
# Bagian 2: Tampilan CLI
# ============================================================
def tampilkan_menu():
    print("""
+-----------------------------+
|      MINI PROJECT PYTHON    |
+-----------------------------+
| 1. Kalkulator               |
| 2. Konversi Suhu            |
| 3. To-Do List               |
| 4. Cek Bilangan Prima       |
| 0. Keluar                   |
+-----------------------------+""")


def menu_kalkulator():
    try:
        a = float(input("Angka pertama: "))
        op = input("Operator (+ - * /): ").strip()
        b = float(input("Angka kedua: "))
        print(f"Hasil: {kalkulator(a, op, b)}")
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}")


def menu_suhu():
    try:
        nilai = float(input("Nilai suhu: "))
        dari = input("Dari (C/F/K): ")
        ke = input("Ke (C/F/K): ")
        print(f"Hasil: {konversi_suhu(nilai, dari, ke):.2f}°{ke.upper()}")
    except ValueError as e:
        print(f"Error: {e}")


def menu_todo(todo: TodoList):
    while True:
        print("\nTo-Do List:")
        if not todo.daftar():
            print("  (kosong)")
        for item in todo.daftar():
            tanda = "[x]" if item["selesai"] else "[ ]"
            print(f"  {item['id']}. {tanda} {item['tugas']}")
        print("  a=tambah, s=selesai, h=hapus, k=kembali")
        pilihan = input("Pilih: ").strip().lower()
        if pilihan == "a":
            todo.tambah(input("Tugas baru: "))
        elif pilihan == "s":
            todo.selesai(int(input("ID yang selesai: ")))
        elif pilihan == "h":
            todo.hapus(int(input("ID yang dihapus: ")))
        elif pilihan == "k":
            break


def menu_prima():
    try:
        n = int(input("Masukkan angka: "))
        print(f"{n} {'adalah' if is_prima(n) else 'bukan'} bilangan prima")
    except ValueError:
        print("Masukkan bilangan bulat")


def jalankan_interaktif():
    todo = TodoList()
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            menu_kalkulator()
        elif pilihan == "2":
            menu_suhu()
        elif pilihan == "3":
            menu_todo(todo)
        elif pilihan == "4":
            menu_prima()
        elif pilihan == "0":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid")


# ============================================================
# Bagian 3: Demo otomatis
# ============================================================
def jalankan_demo():
    print("=== DEMO MINI PROJECT ===\n")

    print("1. Kalkulator")
    for a, op, b in [(10, "+", 5), (10, "-", 5), (10, "*", 5), (10, "/", 4)]:
        print(f"   {a} {op} {b} = {kalkulator(a, op, b)}")
    try:
        kalkulator(1, "/", 0)
    except ZeroDivisionError as e:
        print("   Error tertangani:", e)

    print("\n2. Konversi suhu")
    print(f"   100 C -> F = {konversi_suhu(100, 'C', 'F'):.1f}")
    print(f"   32 F  -> C = {konversi_suhu(32, 'F', 'C'):.1f}")
    print(f"   0 C   -> K = {konversi_suhu(0, 'C', 'K'):.2f}")

    print("\n3. To-Do List")
    demo_path = Path(__file__).parent / "_output" / "todo_demo.json"
    if demo_path.exists():
        demo_path.unlink()
    todo = TodoList(demo_path)
    todo.tambah("Belajar Python dasar")
    todo.tambah("Latihan membuat fungsi")
    todo.tambah("Mengerjakan mini project")
    todo.selesai(1)
    todo.hapus(3)
    for item in todo.daftar():
        print(f"   [{ 'x' if item['selesai'] else ' ' }] {item['tugas']}")
    print("   Tersimpan di:", demo_path.name)
    demo_path.unlink()   # bersihkan setelah demo

    print("\n4. Bilangan prima")
    for n in [1, 2, 7, 9, 17, 21]:
        print(f"   {n:>2} -> {'prima' if is_prima(n) else 'bukan prima'}")

    print("\nSemua fitur berjalan. Jalankan tanpa --demo untuk mencoba interaktif.")


if __name__ == "__main__":
    if "--interactive" in sys.argv:
        jalankan_interaktif()
    else:
        jalankan_demo()
