"""
MODUL 01 - DASAR PYTHON
File 03: Operator

Tujuan:
1. Operator aritmatika, perbandingan, logika, bitwise, dan assignment.
2. Memahami urutan prioritas (precedence).
3. Operator keanggotaan dan identitas.

Cara menjalankan:
    python 03_operator.py
"""

print("=== Aritmatika ===")
a, b = 17, 5
print(f"{a} + {b}  = {a + b}")
print(f"{a} - {b}  = {a - b}")
print(f"{a} * {b}  = {a * b}")
print(f"{a} / {b}  = {a / b}   -> selalu float")
print(f"{a} // {b} = {a // b}  -> floor division (pembulatan ke bawah)")
print(f"{a} % {b}  = {a % b}   -> sisa bagi (modulo)")
print(f"{a} ** {b} = {a ** b}  -> pangkat")

# Modulo berguna untuk cek ganjil/genap dan siklus
print(f"17 ganjil? {17 % 2 != 0}")

# ============================================================
print("\n=== Perbandingan ===")
print(10 == 10, 10 != 5, 10 > 5, 10 < 5, 10 >= 10, 10 <= 9)
# Perbandingan berantai (chaining) seperti di matematika
nilai = 85
print(f"80 <= {nilai} <= 90 -> {80 <= nilai <= 90}")

# ============================================================
print("\n=== Logika (and, or, not) ===")
punya_tiket = True
umur = 20
print(punya_tiket and umur >= 18)   # True
print(punya_tiket or umur >= 18)    # True
print(not punya_tiket)              # False

# Short-circuit: ekspresi kanan tidak dievaluasi bila hasil sudah pasti
def cek():
    print("  fungsi cek() dipanggil")
    return True

print("False and cek() ->", False and cek())
print("True or cek()   ->", True or cek())
print("True and cek()  ->", True and cek())

# Operator logika mengembalikan nilai operand, bukan selalu bool
print(0 or "default", "nilai" and 99, "" or None)

# ============================================================
print("\n=== Operator Assignment ===")
n = 10
n += 5;  print(f"n += 5  -> {n}")
n -= 3;  print(f"n -= 3  -> {n}")
n *= 2;  print(f"n *= 2  -> {n}")
n //= 4; print(f"n //= 4 -> {n}")
n **= 3; print(f"n **= 3 -> {n}")
n %= 7;  print(f"n %%= 7  -> {n}")

# Walrus operator (Python 3.8+): assign sekaligus pakai nilainya
if (panjang := len("Python")) > 3:
    print(f"Walrus: panjang = {panjang}")

# ============================================================
print("\n=== Bitwise ===")
p, q = 0b1010, 0b0110   # 10 dan 6
print(f"p & q  = {p & q:04b}  (AND)  = {p & q}")
print(f"p | q  = {p | q:04b}  (OR)   = {p | q}")
print(f"p ^ q  = {p ^ q:04b}  (XOR)  = {p ^ q}")
print(f"~p     = {~p}  (NOT, hasilnya -p-1)")
print(f"p << 1 = {p << 1}  (geser kiri = x2)")
print(f"p >> 1 = {p >> 1}  (geser kanan = /2)")

# ============================================================
print("\n=== Keanggotaan & Identitas ===")
buah = ["apel", "jeruk", "mangga"]
print("apel" in buah, "durian" not in buah)
print("py" in "python")

# 'is' membandingkan identitas objek, '==' membandingkan nilai
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1
print(f"list1 == list2 : {list1 == list2}  (nilai sama)")
print(f"list1 is list2 : {list1 is list2}  (objek beda)")
print(f"list1 is list3 : {list1 is list3}  (objek sama)")

# ============================================================
print("\n=== Prioritas Operator ===")
# Urutan (dari tinggi ke rendah, disederhanakan):
# **  ->  * / // %  ->  + -  ->  perbandingan  ->  not  ->  and  ->  or
print(f"2 + 3 * 4     = {2 + 3 * 4}")      # 14, bukan 20
print(f"(2 + 3) * 4   = {(2 + 3) * 4}")    # 20
print(f"2 ** 3 ** 2   = {2 ** 3 ** 2}")    # 512 (asosiatif kanan)
print(f"not True or True = {not True or True}")  # True
