/* ============================================================
   UNIT LANJUTAN — melengkapi modul dasar:
   File & Exception, OOP, Modul & Paket, Fitur Lanjutan,
   Standard Library, Mini Project, dan NumPy & Pandas.
   Setiap pelajaran berisi soal dengan kelima tipe:
   choice, input, order, truefalse, match.
   ============================================================ */

const UNITS_EXT = [
  {
    id: "unit9",
    icon: "📁",
    title: "File & Exception",
    subtitle: "Membaca file, menangani error, dan menjaga program tetap hidup",
    color: "#0ea5e9",
    dark: "#0284c7",
    soft: "#e0f2fe",
    lessons: [
      {
        id: "u9l1",
        title: "Membaca dan menulis file",
        icon: "📄",
        questions: [
          {
            type: "choice",
            prompt: "Fungsi bawaan untuk membuka file di Python adalah...",
            options: ["open()", "read()", "file()", "load()"],
            answer: 0,
            explain: "open() membuka file dan mengembalikan objek file yang bisa dibaca atau ditulis."
          },
          {
            type: "choice",
            prompt: "Apa isi berkas setelah kode berikut dijalankan?",
            code: 'with open("catatan.txt", "w") as f:\n    f.write("Halo")',
            options: ["Halo", "catatan.txt", "Kosong", "Error"],
            answer: 0,
            explain: "Mode w membuka file untuk menulis; f.write menuliskan teks Halo ke dalam file."
          },
          {
            type: "input",
            prompt: "Mode apa yang dipakai untuk MENAMBAH isi file tanpa menghapus isi lama?",
            placeholder: "satu huruf mode",
            answers: ["a", "'a'", '"a"'],
            explain: "Mode a (append) menambahkan di akhir file, sedangkan w menghapus isi lama."
          },
          {
            type: "input",
            prompt: "Method apa yang membaca SELURUH isi file menjadi satu teks?",
            placeholder: "nama method",
            answers: ["read", "read()"],
            explain: "f.read() mengembalikan seluruh isi file sebagai satu string."
          },
          {
            type: "order",
            prompt: "Susun kode membaca file lalu mencetaknya",
            tokens: ['with open("data.txt") as f:', "    isi = f.read()", "print(isi)"],
            answer: ['with open("data.txt") as f:', "    isi = f.read()", "print(isi)"],
            explain: "Buka file dengan with, baca isinya ke variabel, lalu cetak di luar blok with."
          },
          {
            type: "truefalse",
            prompt: "Mode w membuka file dan mempertahankan isi lamanya.",
            answer: false,
            explain: "Salah. Mode w menimpa (menghapus) isi lama. Untuk mempertahankan isi lama gunakan mode a."
          },
          {
            type: "match",
            prompt: "Jodohkan mode file dengan fungsinya",
            pairs: [
              { left: 'open("f.txt", "r")', right: "Hanya membaca" },
              { left: 'open("f.txt", "w")', right: "Menulis, isi lama dihapus" },
              { left: 'open("f.txt", "a")', right: "Menambah di akhir file" }
            ],
            explain: "r = read, w = write (timpa), a = append (tambah)."
          }
        ]
      },
      {
        id: "u9l2",
        title: "with dan penutupan file",
        icon: "🔒",
        questions: [
          {
            type: "choice",
            prompt: "Mengapa disarankan memakai with saat membuka file?",
            options: [
              "File otomatis ditutup walau terjadi error",
              "File terbuka lebih cepat",
              "File menjadi terenkripsi",
              "with wajib untuk semua fungsi"
            ],
            answer: 0,
            explain: "with menjamin file ditutup otomatis, termasuk ketika terjadi exception di dalam blok."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'with open("a.txt", "w") as f:\n    f.write("baris1")\nwith open("a.txt", "a") as f:\n    f.write("baris2")\nwith open("a.txt") as f:\n    print(f.read())',
            options: ["baris1baris2", "baris2", "baris1", "Error"],
            answer: 0,
            explain: "Tulisan kedua ditambahkan (append) sehingga isi akhirnya baris1baris2 tanpa baris baru."
          },
          {
            type: "input",
            prompt: "Method untuk menulis lalu menambahkan baris baru otomatis adalah writelines / write? Tulis nama method yang menulis satu baris teks.",
            placeholder: "nama method",
            answers: ["write", "write()"],
            explain: "f.write() menulis satu teks. Untuk baris baru tambahkan \\n sendiri."
          },
          {
            type: "order",
            prompt: "Susun kode menulis dua baris ke file",
            tokens: ['with open("log.txt", "w") as f:', '    f.write("satu\\n")', '    f.write("dua\\n")'],
            answer: ['with open("log.txt", "w") as f:', '    f.write("satu\\n")', '    f.write("dua\\n")'],
            explain: "Setiap write dengan \\n membuat baris baru di dalam file."
          },
          {
            type: "truefalse",
            prompt: "Setelah blok with selesai, file otomatis tertutup meski ada exception.",
            answer: true,
            explain: "Benar. Itulah keunggulan with dibanding open() manual."
          },
          {
            type: "match",
            prompt: "Jodohkan pernyataan dengan hasilnya",
            pairs: [
              { left: 'f.write("abc")', right: "Menulis tanpa baris baru" },
              { left: 'f.write("abc\\n")', right: "Menulis satu baris" },
              { left: "f.read()", right: "Membaca seluruh isi" }
            ],
            explain: "\\n adalah karakter baris baru; read() membaca semuanya sekaligus."
          }
        ]
      },
      {
        id: "u9l3",
        title: "try, except, else, finally",
        icon: "🛡️",
        questions: [
          {
            type: "choice",
            prompt: "Blok mana yang berjalan hanya jika TIDAK ada error?",
            options: ["else", "except", "finally", "try"],
            answer: 0,
            explain: "else pada try berjalan ketika blok try selesai tanpa exception."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print("tidak bisa")',
            options: ["tidak bisa", "Error", "0", "10"],
            answer: 0,
            explain: "Pembagian nol memicu ZeroDivisionError, lalu blok except menanganinya."
          },
          {
            type: "input",
            prompt: "Blok yang SELALU dijalankan, baik ada error maupun tidak, adalah...",
            placeholder: "nama blok",
            answers: ["finally"],
            explain: "finally selalu dieksekusi, cocok untuk membersihkan sumber daya."
          },
          {
            type: "input",
            prompt: "Error apa yang muncul saat int('abc') dijalankan?",
            placeholder: "contoh: ValueError",
            answers: ["ValueError", "valueerror"],
            explain: "Nilai teks tidak bisa dikonversi ke int, jadi Python melempar ValueError."
          },
          {
            type: "order",
            prompt: "Susun blok try-except-finally",
            tokens: ["try:", "    angka = int('x')", "except ValueError:", "    print('gagal')", "finally:", "    print('selesai')"],
            answer: ["try:", "    angka = int('x')", "except ValueError:", "    print('gagal')", "finally:", "    print('selesai')"],
            explain: "Urutan blok: try, except untuk menangani, finally untuk penutup."
          },
          {
            type: "truefalse",
            prompt: "Satu blok except hanya bisa menangani satu jenis error.",
            answer: false,
            explain: "Salah. Kamu bisa menulis beberapa except berurutan untuk jenis error berbeda."
          },
          {
            type: "match",
            prompt: "Jodohkan blok dengan perannya",
            pairs: [
              { left: "try", right: "Kode yang mungkin error" },
              { left: "except", right: "Penanganan error" },
              { left: "finally", right: "Selalu dijalankan" }
            ],
            explain: "Ketiganya bekerja bersama untuk membuat program tetap aman."
          }
        ]
      },
      {
        id: "u9l4",
        title: "Membuat dan melempar exception",
        icon: "🚨",
        questions: [
          {
            type: "choice",
            prompt: "Kata kunci untuk melempar error sendiri adalah...",
            options: ["raise", "throw", "error", "except"],
            answer: 0,
            explain: "Python memakai raise, bukan throw seperti JavaScript."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def cek(umur):\n    if umur < 0:\n        raise ValueError("umur negatif")\n    return umur\n\nprint(cek(5))',
            options: ["5", "Error", "umur negatif", "None"],
            answer: 0,
            explain: "5 tidak memenuhi syarat error, sehingga nilai dikembalikan apa adanya."
          },
          {
            type: "input",
            prompt: "Lengkapi kata kunci: ... ValueError('tidak boleh kosong')",
            placeholder: "kata kunci",
            answers: ["raise"],
            explain: "raise dipakai untuk melempar exception secara manual."
          },
          {
            type: "order",
            prompt: "Susun validasi yang melempar error bila nama kosong",
            tokens: ["def cek(nama):", "    if not nama:", "        raise ValueError('kosong')", "    return nama"],
            answer: ["def cek(nama):", "    if not nama:", "        raise ValueError('kosong')", "    return nama"],
            explain: "Blok raise berada di dalam if yang menjorok lebih dalam."
          },
          {
            type: "truefalse",
            prompt: "Exception yang kamu lempar sendiri bisa ditangani dengan except.",
            answer: true,
            explain: "Benar. raise melempar error yang sama seperti error bawaan, dan bisa ditangkap except."
          },
          {
            type: "match",
            prompt: "Jodohkan exception dengan penyebab umum",
            pairs: [
              { left: "ValueError", right: "Nilai tidak sesuai tipe" },
              { left: "ZeroDivisionError", right: "Pembagian dengan nol" },
              { left: "FileNotFoundError", right: "File tidak ditemukan" }
            ],
            explain: "Mengenali jenis error membantu menulis except yang tepat."
          }
        ]
      }
    ]
  },
  {
    id: "unit10",
    icon: "🏛️",
    title: "OOP: Class & Object",
    subtitle: "Membuat cetakan objek dengan class, atribut, dan method",
    color: "#8b5cf6",
    dark: "#7c3aed",
    soft: "#ede9fe",
    lessons: [
      {
        id: "u10l1",
        title: "Class dan object",
        icon: "🧱",
        questions: [
          {
            type: "choice",
            prompt: "Kata kunci untuk membuat class adalah...",
            options: ["class", "def", "object", "struct"],
            answer: 0,
            explain: "class mendefinisikan cetakan; def hanya untuk fungsi."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'class Anjing:\n    suara = "guk"\n\nprint(Anjing.suara)',
            options: ["guk", "Anjing", "Error", "None"],
            answer: 0,
            explain: "Atribut class bisa diakses langsung lewat nama class: Anjing.suara."
          },
          {
            type: "input",
            prompt: "Objek hasil dari class disebut juga... (bahasa Indonesia)",
            placeholder: "satu kata",
            answers: ["instans", "instance", "objek", "object"],
            explain: "Objek adalah instans (instance) dari class."
          },
          {
            type: "order",
            prompt: "Susun class lalu buat satu objeknya",
            tokens: ["class Kucing:", "    suara = 'meong'", "k = Kucing()", "print(k.suara)"],
            answer: ["class Kucing:", "    suara = 'meong'", "k = Kucing()", "print(k.suara)"],
            explain: "Class didefinisikan dulu, lalu objek dibuat dengan memanggil nama class diikuti kurung."
          },
          {
            type: "truefalse",
            prompt: "Satu class hanya boleh menghasilkan satu objek.",
            answer: false,
            explain: "Salah. Satu class bisa membuat banyak objek dengan isi berbeda."
          },
          {
            type: "match",
            prompt: "Jodohkan istilah OOP dengan artinya",
            pairs: [
              { left: "class", right: "Cetakan/blueprint" },
              { left: "object", right: "Hasil nyata dari class" },
              { left: "atribut", right: "Data milik objek" }
            ],
            explain: "Class adalah cetakan, object adalah barangnya, atribut adalah datanya."
          }
        ]
      },
      {
        id: "u10l2",
        title: "__init__ dan method",
        icon: "⚙️",
        questions: [
          {
            type: "choice",
            prompt: "Method yang otomatis dijalankan saat objek dibuat adalah...",
            options: ["__init__", "__new__", "__start__", "constructor"],
            answer: 0,
            explain: "__init__ adalah constructor Python; dipanggil otomatis saat objek dibuat."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'class Siswa:\n    def __init__(self, nama):\n        self.nama = nama\n\ns = Siswa("Rani")\nprint(s.nama)',
            options: ["Rani", "nama", "Siswa", "Error"],
            answer: 0,
            explain: "self.nama menyimpan nilai Rani ke objek, lalu dicetak."
          },
          {
            type: "input",
            prompt: "Parameter pertama pada setiap method instance biasanya bernama...",
            placeholder: "satu kata",
            answers: ["self"],
            explain: "self merujuk ke objek yang sedang dipakai; namanya boleh diganti tapi sebaiknya self."
          },
          {
            type: "order",
            prompt: "Susun class dengan method yang mengembalikan nilai",
            tokens: ["class Persegi:", "    def __init__(self, sisi):", "        self.sisi = sisi", "    def luas(self):", "        return self.sisi * self.sisi"],
            answer: ["class Persegi:", "    def __init__(self, sisi):", "        self.sisi = sisi", "    def luas(self):", "        return self.sisi * self.sisi"],
            explain: "Setiap method di dalam class harus menjorok satu level, isinya satu level lagi."
          },
          {
            type: "truefalse",
            prompt: "Atribut yang diawali self dapat diakses dari luar objek.",
            answer: true,
            explain: "Benar. self.nama pada dasarnya adalah atribut publik yang bisa dibaca sebagai objek.nama."
          },
          {
            type: "match",
            prompt: "Jodohkan kode dengan hasilnya",
            pairs: [
              { left: "self.nama = 'Budi'", right: "Menyimpan atribut" },
              { left: "obj = Kelas()", right: "Membuat objek" },
              { left: "obj.method()", right: "Memanggil method" }
            ],
            explain: "Tiga operasi dasar OOP: menyimpan data, membuat objek, memanggil method."
          }
        ]
      },
      {
        id: "u10l3",
        title: "Pewarisan (inheritance)",
        icon: "🌳",
        questions: [
          {
            type: "choice",
            prompt: "Cara sebuah class mewarisi class lain adalah...",
            options: ["class Anak(Induk):", "class Anak extends Induk:", "class Anak inherits Induk:", "class Anak <- Induk:"],
            answer: 0,
            explain: "Nama parent ditulis di dalam kurung setelah nama class anak."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'class Hewan:\n    def suara(self):\n        return "...!"\n\nclass Kucing(Hewan):\n    pass\n\nprint(Kucing().suara())',
            options: ["...!", "meong", "Error", "None"],
            answer: 0,
            explain: "Kucing mewarisi method suara dari Hewan karena belum mendefinisikannya sendiri."
          },
          {
            type: "input",
            prompt: "Fungsi untuk memanggil method milik class induk adalah...",
            placeholder: "contoh: super()",
            answers: ["super", "super()"],
            explain: "super() merujuk ke class induk sehingga method aslinya tetap bisa dipakai."
          },
          {
            type: "order",
            prompt: "Susun pewarisan yang menambah method baru",
            tokens: ["class Burung(Hewan):", "    def terbang(self):", "        return 'terbang!'"],
            answer: ["class Burung(Hewan):", "    def terbang(self):", "        return 'terbang!'"],
            explain: "Class anak mendapat semua milik induk plus method tambahannya sendiri."
          },
          {
            type: "truefalse",
            prompt: "Class anak otomatis memiliki semua method publik milik class induk.",
            answer: true,
            explain: "Benar. Itulah inti pewarisan: anak mewarisi atribut dan method induk."
          },
          {
            type: "match",
            prompt: "Jodohkan istilah dengan artinya",
            pairs: [
              { left: "class Induk", right: "Class dasar / parent" },
              { left: "class Anak(Induk)", right: "Mewarisi class induk" },
              { left: "super()", right: "Akses method induk" }
            ],
            explain: "super() dipakai saat anak ingin memakai versi method dari induknya."
          }
        ]
      },
      {
        id: "u10l4",
        title: "Method khusus dan property",
        icon: "✨",
        questions: [
          {
            type: "choice",
            prompt: "Method yang menentukan hasil print(obj) adalah...",
            options: ["__str__", "__print__", "__repr__", "__display__"],
            answer: 0,
            explain: "__str__ mengembalikan teks yang ditampilkan saat objek dicetak."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'class Titik:\n    def __init__(self, x):\n        self.x = x\n    def __str__(self):\n        return "Titik " + str(self.x)\n\nprint(Titik(3))',
            options: ["Titik 3", "3", "<Titik object>", "Error"],
            answer: 0,
            explain: "__str__ dipakai print() sehingga hasilnya Titik 3."
          },
          {
            type: "input",
            prompt: "Decorator untuk membuat method bisa dibaca seperti atribut adalah...",
            placeholder: "contoh: @property",
            answers: ["@property", "property"],
            explain: "@property membuat method dipanggil tanpa tanda kurung, seperti atribut."
          },
          {
            type: "order",
            prompt: "Susun class dengan __str__",
            tokens: ["class Buku:", "    def __init__(self, judul):", "        self.judul = judul", "    def __str__(self):", "        return self.judul"],
            answer: ["class Buku:", "    def __init__(self, judul):", "        self.judul = judul", "    def __str__(self):", "        return self.judul"],
            explain: "__str__ harus mengembalikan string, bukan mencetak langsung."
          },
          {
            type: "truefalse",
            prompt: "__str__ harus mengembalikan string.",
            answer: true,
            explain: "Benar. Kalau mengembalikan non-string, Python akan error."
          },
          {
            type: "match",
            prompt: "Jodohkan method khusus dengan fungsinya",
            pairs: [
              { left: "__init__", right: "Saat objek dibuat" },
              { left: "__str__", right: "Saat objek dicetak" },
              { left: "__len__", right: "Saat len(objek)" }
            ],
            explain: "Method dunder (double underscore) dipanggil otomatis oleh operasi tertentu."
          }
        ]
      }
    ]
  },
  {
    id: "unit11",
    icon: "📦",
    title: "Modul & Paket",
    subtitle: "Menggunakan kode dari file lain dan library pihak ketiga",
    color: "#f59e0b",
    dark: "#d97706",
    soft: "#fef3c7",
    lessons: [
      {
        id: "u11l1",
        title: "import dasar",
        icon: "⬇️",
        questions: [
          {
            type: "choice",
            prompt: "Cara mengimpor seluruh isi modul math adalah...",
            options: ["import math", "include math", "using math", "require math"],
            answer: 0,
            explain: "import math membuat semua isi modul dapat diakses lewat math.nama."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'import math\n\nprint(math.sqrt(16))',
            options: ["4.0", "4", "16", "Error"],
            answer: 0,
            explain: "math.sqrt mengembalikan float, sehingga hasilnya 4.0 bukan 4."
          },
          {
            type: "input",
            prompt: "Lengkapi: ... math  (untuk mengimpor modul math)",
            placeholder: "kata kunci",
            answers: ["import"],
            explain: "import diikuti nama modul, tanpa tanda kutip."
          },
          {
            type: "order",
            prompt: "Susun kode mengimpor modul lalu memakainya",
            tokens: ["import random", "angka = random.randint(1, 10)", "print(angka)"],
            answer: ["import random", "angka = random.randint(1, 10)", "print(angka)"],
            explain: "import selalu di bagian atas, lalu fungsi modul dipanggil dengan titik."
          },
          {
            type: "truefalse",
            prompt: "import boleh ditulis di tengah program setelah beberapa baris kode.",
            answer: true,
            explain: "Benar secara teknis, tetapi konvensi menyarankan semua import di bagian atas file."
          },
          {
            type: "match",
            prompt: "Jodohkan modul dengan fungsinya",
            pairs: [
              { left: "math", right: "Perhitungan matematika" },
              { left: "random", right: "Angka acak" },
              { left: "datetime", right: "Tanggal dan waktu" }
            ],
            explain: "Ketiganya modul bawaan Python yang paling sering dipakai."
          }
        ]
      },
      {
        id: "u11l2",
        title: "from, as, dan nama modul",
        icon: "🏷️",
        questions: [
          {
            type: "choice",
            prompt: "Apa bedanya from math import sqrt dengan import math?",
            options: [
              "Yang pertama memanggil sqrt() langsung tanpa math.",
              "Keduanya sama persis.",
              "Yang pertama tidak bisa dipakai.",
              "Yang pertama mengunduh modul."
            ],
            answer: 0,
            explain: "from ... import mengambil nama tertentu sehingga bisa dipakai tanpa awalan modul."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'from math import pi\n\nprint(round(pi, 2))',
            options: ["3.14", "3.14159", "pi", "Error"],
            answer: 0,
            explain: "pi dibulatkan 2 desimal menjadi 3.14."
          },
          {
            type: "input",
            prompt: "Lengkapi agar numpy dipanggil dengan nama np: import numpy ... np",
            placeholder: "kata kunci",
            answers: ["as"],
            explain: "as memberi nama alias agar lebih singkat."
          },
          {
            type: "order",
            prompt: "Susun kode dengan alias modul",
            tokens: ["import datetime as dt", "sekarang = dt.date.today()", "print(sekarang)"],
            answer: ["import datetime as dt", "sekarang = dt.date.today()", "print(sekarang)"],
            explain: "Setelah alias, semua akses memakai dt, bukan datetime."
          },
          {
            type: "truefalse",
            prompt: "Tanda bintang pada from math import * mengimpor semua nama publik modul.",
            answer: true,
            explain: "Benar, tetapi praktik ini dihindari karena bisa menimpa nama yang sudah ada."
          },
          {
            type: "match",
            prompt: "Jodohkan perintah dengan efeknya",
            pairs: [
              { left: "import math", right: "math.sqrt()" },
              { left: "from math import sqrt", right: "sqrt()" },
              { left: "import math as m", right: "m.sqrt()" }
            ],
            explain: "Cara memanggil fungsi mengikuti cara mengimpornya."
          }
        ]
      },
      {
        id: "u11l3",
        title: "Membuat modul sendiri",
        icon: "🧩",
        questions: [
          {
            type: "choice",
            prompt: "Agar file alat.py bisa diimpor, file tersebut harus berada di...",
            options: [
              "Folder yang sama dengan program utama",
              "Folder sistem operasi",
              "Dalam file .txt",
              "Internet"
            ],
            answer: 0,
            explain: "Python mencari modul di direktori kerja dan folder yang ada di sys.path."
          },
          {
            type: "choice",
            prompt: "File alat.py berisi def halo(): return 'hai'. Apa output import?",
            code: 'import alat\n\nprint(alat.halo())',
            options: ["hai", "halo", "Error", "None"],
            answer: 0,
            explain: "Nama file menjadi nama modul, dan fungsi di dalamnya diakses dengan titik."
          },
          {
            type: "input",
            prompt: "Variabel khusus yang bernilai '__main__' saat file dijalankan langsung adalah...",
            placeholder: "__name__",
            answers: ["__name__", "_name_", "name"],
            explain: "Pola if __name__ == '__main__' membuat kode uji hanya jalan saat file dieksekusi langsung."
          },
          {
            type: "order",
            prompt: "Susun file modul dengan penjaga eksekusi",
            tokens: ["def halo():", "    return 'hai'", "if __name__ == '__main__':", "    print(halo())"],
            answer: ["def halo():", "    return 'hai'", "if __name__ == '__main__':", "    print(halo())"],
            explain: "Blok penjaga mencegah kode uji ikut berjalan saat modul diimpor."
          },
          {
            type: "truefalse",
            prompt: "Folder paket harus memiliki file __init__.py agar dikenali sebagai paket.",
            answer: true,
            explain: "Benar (pada konsep klasik). File __init__.py menandai folder sebagai paket Python."
          },
          {
            type: "match",
            prompt: "Jodohkan istilah dengan artinya",
            pairs: [
              { left: "modul", right: "Satu file .py" },
              { left: "paket", right: "Folder berisi modul" },
              { left: "__init__.py", right: "Penanda folder paket" }
            ],
            explain: "Modul adalah file tunggal; paket adalah kumpulan modul dalam folder."
          }
        ]
      },
      {
        id: "u11l4",
        title: "pip dan requirements",
        icon: "📥",
        questions: [
          {
            type: "choice",
            prompt: "Perintah untuk memasang library pihak ketiga adalah...",
            options: ["pip install nama", "python get nama", "import install nama", "pip download nama"],
            answer: 0,
            explain: "pip install memasang paket dari PyPI ke lingkungan Python kamu."
          },
          {
            type: "choice",
            prompt: "File yang mencatat daftar library proyek adalah...",
            options: ["requirements.txt", "package.py", "library.txt", "setup.json"],
            answer: 0,
            explain: "requirements.txt berisi daftar paket dan versinya agar proyek mudah dipasang ulang."
          },
          {
            type: "input",
            prompt: "Perintah untuk memasang semua library dari requirements.txt: pip install ...",
            placeholder: "satu kata/argumen",
            answers: ["-r requirements.txt", "-rrequirements.txt", "requirements.txt"],
            explain: "pip install -r requirements.txt memasang seluruh paket yang tercantum."
          },
          {
            type: "order",
            prompt: "Susun langkah memakai library pihak ketiga",
            tokens: ["pip install requests", "import requests", "print(requests.get('https://example.com').status_code)"],
            answer: ["pip install requests", "import requests", "print(requests.get('https://example.com').status_code)"],
            explain: "Pasang dulu lewat terminal, baru bisa diimpor di kode."
          },
          {
            type: "truefalse",
            prompt: "Virtual environment membuat library proyek terpisah dari library global.",
            answer: true,
            explain: "Benar. venv menjaga tiap proyek memiliki versi library sendiri."
          },
          {
            type: "match",
            prompt: "Jodohkan perintah dengan fungsinya",
            pairs: [
              { left: "pip install x", right: "Memasang paket" },
              { left: "pip list", right: "Melihat paket terpasang" },
              { left: "pip uninstall x", right: "Menghapus paket" }
            ],
            explain: "pip mengelola paket: pasang, lihat, dan hapus."
          }
        ]
      }
    ]
  },
  {
    id: "unit12",
    icon: "⚡",
    title: "Fitur Lanjutan",
    subtitle: "lambda, comprehension, dan trik Python yang mempersingkat kode",
    color: "#ec4899",
    dark: "#db2777",
    soft: "#fce7f3",
    lessons: [
      {
        id: "u12l1",
        title: "Lambda dan fungsi anonim",
        icon: "λ",
        questions: [
          {
            type: "choice",
            prompt: "Lambda adalah...",
            options: ["Fungsi singkat tanpa nama", "Library matematika", "Jenis list", "Kata kunci error"],
            answer: 0,
            explain: "lambda membuat fungsi kecil satu baris tanpa def."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'kali = lambda a, b: a * b\n\nprint(kali(3, 4))',
            options: ["12", "7", "lambda", "Error"],
            answer: 0,
            explain: "Lambda mengalikan dua argumen: 3 * 4 = 12."
          },
          {
            type: "input",
            prompt: "Lengkapi lambda penjumlah: tambah = ... a, b: a + b",
            placeholder: "kata kunci",
            answers: ["lambda"],
            explain: "Sintaks: lambda parameter: ekspresi."
          },
          {
            type: "order",
            prompt: "Susun lambda yang mengembalikan kuadrat",
            tokens: ["kuadrat = lambda x: x * x", "print(kuadrat(5))"],
            answer: ["kuadrat = lambda x: x * x", "print(kuadrat(5))"],
            explain: "Lambda tidak memakai return; hasil ekspresi otomatis dikembalikan."
          },
          {
            type: "truefalse",
            prompt: "Lambda bisa berisi beberapa baris pernyataan.",
            answer: false,
            explain: "Salah. Lambda hanya boleh berisi satu ekspresi, tidak bisa blok multi-baris."
          },
          {
            type: "match",
            prompt: "Jodohkan lambda dengan hasilnya",
            pairs: [
              { left: "lambda x: x + 1", right: "Menambah satu" },
              { left: "lambda s: s.upper()", right: "Membuat huruf besar" },
              { left: "lambda n: n % 2 == 0", right: "Cek bilangan genap" }
            ],
            explain: "Lambda sering dipakai untuk operasi kecil yang langsung dilempar ke fungsi lain."
          }
        ]
      },
      {
        id: "u12l2",
        title: "List comprehension",
        icon: "📝",
        questions: [
          {
            type: "choice",
            prompt: "Apa hasil dari [x * 2 for x in range(3)]?",
            options: ["[0, 2, 4]", "[2, 4, 6]", "[0, 1, 2]", "[1, 2, 3]"],
            answer: 0,
            explain: "range(3) memberi 0, 1, 2; masing-masing dikali 2 menjadi 0, 2, 4."
          },
          {
            type: "choice",
            prompt: "Apa hasil dari [x for x in range(10) if x % 2 == 0]?",
            options: ["[0, 2, 4, 6, 8]", "[1, 3, 5, 7, 9]", "[0, 1, 2]", "[10]"],
            answer: 0,
            explain: "Filter if hanya meloloskan bilangan genap dari 0 sampai 9."
          },
          {
            type: "input",
            prompt: "Lengkapi comprehension kuadrat: [x * x ... x in range(4)]",
            placeholder: "kata kunci",
            answers: ["for"],
            explain: "Pola: [ekspresi for variabel in iterable]."
          },
          {
            type: "order",
            prompt: "Susun comprehension yang mengubah kata jadi huruf besar",
            tokens: ["kata = ['a', 'b']", "hasil = [k.upper() for k in kata]", "print(hasil)"],
            answer: ["kata = ['a', 'b']", "hasil = [k.upper() for k in kata]", "print(hasil)"],
            explain: "Comprehension mengembalikan list baru tanpa loop manual dan append."
          },
          {
            type: "truefalse",
            prompt: "List comprehension selalu lebih lambat daripada loop biasa.",
            answer: false,
            explain: "Salah. Comprehension biasanya lebih cepat dan lebih ringkas."
          },
          {
            type: "match",
            prompt: "Jodohkan comprehension dengan hasilnya",
            pairs: [
              { left: "[x for x in range(2)]", right: "[0, 1]" },
              { left: "[x + 1 for x in range(2)]", right: "[1, 2]" },
              { left: "[x for x in range(4) if x > 2]", right: "[3]" }
            ],
            explain: "Ekspresi di depan, filter if di belakang."
          }
        ]
      },
      {
        id: "u12l3",
        title: "Comprehension dict, set, dan generator",
        icon: "🔁",
        questions: [
          {
            type: "choice",
            prompt: "Apa hasil dari {x: x * x for x in range(3)}?",
            options: ["{0: 0, 1: 1, 2: 4}", "[0, 1, 4]", "{0, 1, 4}", "Error"],
            answer: 0,
            explain: "Comprehension dict memakai format kunci: nilai."
          },
          {
            type: "choice",
            prompt: "Apa hasil dari {x for x in [1, 1, 2]}?",
            options: ["{1, 2}", "{1, 1, 2}", "[1, 2]", "Error"],
            answer: 0,
            explain: "Set otomatis membuang duplikat."
          },
          {
            type: "input",
            prompt: "Ekspresi (x * x for x in range(3)) menghasilkan jenis objek apa?",
            placeholder: "satu kata",
            answers: ["generator", "generator expression", "generator object"],
            explain: "Tanda kurung biasa menghasilkan generator yang dihitung malas (lazy)."
          },
          {
            type: "order",
            prompt: "Susun dict comprehension nama ke panjang nama",
            tokens: ["nama = ['ani', 'budi']", "hasil = {n: len(n) for n in nama}", "print(hasil)"],
            answer: ["nama = ['ani', 'budi']", "hasil = {n: len(n) for n in nama}", "print(hasil)"],
            explain: "Hasilnya {'ani': 3, 'budi': 4}."
          },
          {
            type: "truefalse",
            prompt: "Generator menampung seluruh data di memori sejak awal dibuat.",
            answer: false,
            explain: "Salah. Generator menghasilkan nilai satu per satu saat diminta, hemat memori."
          },
          {
            type: "match",
            prompt: "Jodohkan tanda dengan jenis comprehension",
            pairs: [
              { left: "[... for ...]", right: "List" },
              { left: "{k: v for ...}", right: "Dict" },
              { left: "(... for ...)", right: "Generator" }
            ],
            explain: "Tanda kurung siku, kurawal dengan titik dua, dan kurung biasa menentukan hasilnya."
          }
        ]
      },
      {
        id: "u12l4",
        title: "Unpacking, zip, dan f-string lanjutan",
        icon: "🎁",
        questions: [
          {
            type: "choice",
            prompt: "Apa hasil dari a, b = 1, 2 lalu print(a, b)?",
            options: ["1 2", "2 1", "Error", "(1, 2)"],
            answer: 0,
            explain: "Unpacking memasangkan nilai sesuai posisi: a=1, b=2."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'nama = "Sari"\numur = 20\nprint(f"{nama} berumur {umur}")',
            options: ["Sari berumur 20", "{nama} berumur {umur}", "Error", "Sari 20"],
            answer: 0,
            explain: "f-string mengganti isi kurawal dengan nilai variabelnya."
          },
          {
            type: "input",
            prompt: "Fungsi untuk menggabungkan dua list berdampingan menjadi pasangan adalah...",
            placeholder: "nama fungsi",
            answers: ["zip", "zip()"],
            explain: "zip() memasangkan elemen pada posisi yang sama dari dua iterable."
          },
          {
            type: "order",
            prompt: "Susun f-string dengan format dua desimal",
            tokens: ["nilai = 3.14159", "print(f'{nilai:.2f}')"],
            answer: ["nilai = 3.14159", "print(f'{nilai:.2f}')"],
            explain: ":.2f membulatkan tampilan sampai dua angka di belakang koma: 3.14."
          },
          {
            type: "truefalse",
            prompt: "Simbol * pada print(*data) membongkar isi list menjadi argumen terpisah.",
            answer: true,
            explain: "Benar. Operator * melakukan unpacking saat memanggil fungsi."
          },
          {
            type: "match",
            prompt: "Jodohkan ekspresi f-string dengan hasilnya (nilai = 7)",
            pairs: [
              { left: "f'{nilai}'", right: "7" },
              { left: "f'{nilai:03d}'", right: "007" },
              { left: "f'{nilai * 2}'", right: "14" }
            ],
            explain: "f-string bisa memuat format angka dan ekspresi apa pun."
          }
        ]
      }
    ]
  },
  {
    id: "unit13",
    icon: "🧰",
    title: "Standard Library",
    subtitle: "math, random, datetime, os, json, dan csv siap pakai",
    color: "#14b8a6",
    dark: "#0d9488",
    soft: "#ccfbf1",
    lessons: [
      {
        id: "u13l1",
        title: "math dan random",
        icon: "🎲",
        questions: [
          {
            type: "choice",
            prompt: "Fungsi untuk akar kuadrat dari modul math adalah...",
            options: ["math.sqrt", "math.root", "math.pow", "math.abs"],
            answer: 0,
            explain: "math.sqrt(9) menghasilkan 3.0."
          },
          {
            type: "choice",
            prompt: "Apa hasil dari random.randint(1, 3)?",
            options: [
              "Bilangan bulat acak 1, 2, atau 3",
              "Selalu 2",
              "Bilangan desimal acak",
              "Error"
            ],
            answer: 0,
            explain: "randint menyertakan kedua batas, jadi bisa 1, 2, atau 3."
          },
          {
            type: "input",
            prompt: "Fungsi math untuk membulatkan ke bawah adalah math....",
            placeholder: "nama fungsi",
            answers: ["floor", "floor()"],
            explain: "math.floor(3.9) menghasilkan 3; math.ceil menghasilkan 4."
          },
          {
            type: "order",
            prompt: "Susun kode memilih satu nama secara acak",
            tokens: ["import random", "nama = ['Ani', 'Budi', 'Cici']", "print(random.choice(nama))"],
            answer: ["import random", "nama = ['Ani', 'Budi', 'Cici']", "print(random.choice(nama))"],
            explain: "random.choice mengambil satu elemen acak dari list."
          },
          {
            type: "truefalse",
            prompt: "random.randint(1, 5) bisa menghasilkan 5.",
            answer: true,
            explain: "Benar. randint menyertakan batas atas."
          },
          {
            type: "match",
            prompt: "Jodohkan fungsi dengan hasilnya",
            pairs: [
              { left: "math.sqrt(25)", right: "5.0" },
              { left: "math.floor(2.9)", right: "2" },
              { left: "round(2.6)", right: "3" }
            ],
            explain: "sqrt akar, floor membulatkan ke bawah, round ke terdekat."
          }
        ]
      },
      {
        id: "u13l2",
        title: "datetime",
        icon: "📅",
        questions: [
          {
            type: "choice",
            prompt: "Cara mengambil tanggal hari ini adalah...",
            options: ["datetime.date.today()", "datetime.now.today()", "date.today()", "today.date()"],
            answer: 0,
            explain: "Setelah from datetime import date, cukup date.today()."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "from datetime import date\n\nd = date(2024, 1, 5)\nprint(d.year)",
            options: ["2024", "1", "5", "Error"],
            answer: 0,
            explain: "Atribut year mengembalikan tahun dari objek date."
          },
          {
            type: "input",
            prompt: "Method untuk memformat tanggal menjadi teks sesuai pola adalah strftime / strptime? Tulis nama method-nya.",
            placeholder: "nama method",
            answers: ["strftime", "strftime()"],
            explain: "strftime mengubah tanggal menjadi string; strptime sebaliknya."
          },
          {
            type: "order",
            prompt: "Susun kode menampilkan tanggal dengan format hari-bulan-tahun",
            tokens: ["from datetime import date", "hari_ini = date.today()", "print(hari_ini.strftime('%d-%m-%Y'))"],
            answer: ["from datetime import date", "hari_ini = date.today()", "print(hari_ini.strftime('%d-%m-%Y'))"],
            explain: "%d hari, %m bulan, %Y tahun empat digit."
          },
          {
            type: "truefalse",
            prompt: "Objek date bisa dikurangi objek date lain untuk mendapat selisih hari.",
            answer: true,
            explain: "Benar. Hasilnya objek timedelta yang punya atribut days."
          },
          {
            type: "match",
            prompt: "Jodohkan kode format dengan hasilnya",
            pairs: [
              { left: "%Y", right: "2024" },
              { left: "%m", right: "01" },
              { left: "%d", right: "05" }
            ],
            explain: "Kode format menentukan bagian tanggal yang ditampilkan."
          }
        ]
      },
      {
        id: "u13l3",
        title: "os dan pathlib",
        icon: "🗂️",
        questions: [
          {
            type: "choice",
            prompt: "Perintah untuk melihat daftar file di folder saat ini adalah...",
            options: ["os.listdir('.')", "os.files('.')", "os.scan('.')", "os.open('.')"],
            answer: 0,
            explain: "os.listdir mengembalikan list nama file dan subfolder."
          },
          {
            type: "choice",
            prompt: "Apa keunggulan pathlib dibanding os.path?",
            options: [
              "Path diperlakukan sebagai objek dengan method praktis",
              "Lebih cepat 100 kali",
              "Hanya jalan di Linux",
              "Tidak bisa membuat folder"
            ],
            answer: 0,
            explain: "Path('folder') / 'file.txt' memudahkan penggabungan path lintas sistem operasi."
          },
          {
            type: "input",
            prompt: "Method Path untuk memeriksa apakah file ada adalah .exists() / .found()? Tulis nama method.",
            placeholder: "nama method",
            answers: ["exists", "exists()"],
            explain: "Path('a.txt').exists() mengembalikan True bila file ada."
          },
          {
            type: "order",
            prompt: "Susun kode membuat folder lalu membuat file di dalamnya",
            tokens: ["from pathlib import Path", "folder = Path('data')", "folder.mkdir(exist_ok=True)", "(folder / 'catatan.txt').write_text('hai')"],
            answer: ["from pathlib import Path", "folder = Path('data')", "folder.mkdir(exist_ok=True)", "(folder / 'catatan.txt').write_text('hai')"],
            explain: "exist_ok=True mencegah error bila folder sudah ada."
          },
          {
            type: "truefalse",
            prompt: "os.getcwd() mengembalikan folder kerja program saat ini.",
            answer: true,
            explain: "Benar. getcwd = get current working directory."
          },
          {
            type: "match",
            prompt: "Jodohkan perintah dengan fungsinya",
            pairs: [
              { left: "os.listdir()", right: "Daftar isi folder" },
              { left: "os.makedirs()", right: "Membuat folder bertingkat" },
              { left: "Path.exists()", right: "Cek keberadaan path" }
            ],
            explain: "Keduanya mengelola path, pathlib lebih modern dan mudah dibaca."
          }
        ]
      },
      {
        id: "u13l4",
        title: "json dan csv",
        icon: "🔄",
        questions: [
          {
            type: "choice",
            prompt: "Fungsi untuk mengubah dict menjadi teks JSON adalah...",
            options: ["json.dumps", "json.loads", "json.write", "json.parse"],
            answer: 0,
            explain: "dumps = dump string (objek ke teks); loads = load string (teks ke objek)."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'import json\n\ndata = json.loads(\'{"nama": "Ani"}\')\nprint(data["nama"])',
            options: ["Ani", "{'nama': 'Ani'}", "nama", "Error"],
            answer: 0,
            explain: "loads mengubah teks JSON menjadi dict, lalu nilainya diambil lewat kunci."
          },
          {
            type: "input",
            prompt: "Modul untuk membaca dan menulis file CSV adalah...",
            placeholder: "nama modul",
            answers: ["csv"],
            explain: "import csv lalu gunakan csv.reader atau csv.DictReader."
          },
          {
            type: "order",
            prompt: "Susun kode menyimpan dict ke file JSON",
            tokens: ["import json", "data = {'nilai': 90}", "with open('d.json', 'w') as f:", "    json.dump(data, f)"],
            answer: ["import json", "data = {'nilai': 90}", "with open('d.json', 'w') as f:", "    json.dump(data, f)"],
            explain: "json.dump menulis objek langsung ke file; json.dumps ke string."
          },
          {
            type: "truefalse",
            prompt: "JSON hanya mendukung kunci berupa string.",
            answer: true,
            explain: "Benar. Dalam JSON, kunci objek selalu string berkutip dua."
          },
          {
            type: "match",
            prompt: "Jodohkan fungsi dengan tugasnya",
            pairs: [
              { left: "json.dump", right: "Objek ke file" },
              { left: "json.dumps", right: "Objek ke string" },
              { left: "json.load", right: "File ke objek" }
            ],
            explain: "Huruf s di akhir berarti string; tanpa s berarti file."
          }
        ]
      }
    ]
  },
  {
    id: "unit14",
    icon: "🚀",
    title: "Mini Project",
    subtitle: "Menggabungkan semua yang sudah dipelajari menjadi program nyata",
    color: "#ef4444",
    dark: "#dc2626",
    soft: "#fee2e2",
    lessons: [
      {
        id: "u14l1",
        title: "Kalkulator sederhana",
        icon: "🧮",
        questions: [
          {
            type: "choice",
            prompt: "Bagian program yang memilih operasi berdasarkan input pengguna sebaiknya memakai...",
            options: ["if/elif/else", "for", "class", "import"],
            answer: 0,
            explain: "Percabangan memilih operasi yang sesuai dari pilihan pengguna."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def hitung(a, b, op):\n    if op == "+":\n        return a + b\n    return a - b\n\nprint(hitung(7, 3, "+"))',
            options: ["10", "4", "7", "Error"],
            answer: 0,
            explain: "op bernilai + sehingga cabang penjumlahan dijalankan: 10."
          },
          {
            type: "input",
            prompt: "Supaya pembagian tidak error saat pembagi 0, gunakan blok...",
            placeholder: "satu kata",
            answers: ["try", "try/except", "tryexcept"],
            explain: "try/except menangkap ZeroDivisionError dan menampilkan pesan yang ramah."
          },
          {
            type: "order",
            prompt: "Susun fungsi kalkulator dengan validasi operasi",
            tokens: ["def hitung(a, b, op):", "    if op not in '+-*/':", "        raise ValueError('operasi salah')", "    return eval(f'{a}{op}{b}')"],
            answer: ["def hitung(a, b, op):", "    if op not in '+-*/':", "        raise ValueError('operasi salah')", "    return eval(f'{a}{op}{b}')"],
            explain: "Validasi dulu, baru hitung. eval di sini aman karena op sudah dibatasi."
          },
          {
            type: "truefalse",
            prompt: "input() mengembalikan angka sehingga bisa langsung dijumlahkan.",
            answer: false,
            explain: "Salah. input() mengembalikan teks; harus diubah dengan int() atau float() dulu."
          },
          {
            type: "match",
            prompt: "Jodohkan fungsi kecil dengan tugasnya",
            pairs: [
              { left: "ambil_angka()", right: "Membaca input pengguna" },
              { left: "hitung()", right: "Melakukan operasi" },
              { left: "tampil()", right: "Menampilkan hasil" }
            ],
            explain: "Memecah program jadi fungsi kecil membuatnya mudah diuji dan diubah."
          }
        ]
      },
      {
        id: "u14l2",
        title: "Daftar tugas (to-do) dengan file",
        icon: "✅",
        questions: [
          {
            type: "choice",
            prompt: "Struktur data paling tepat untuk menyimpan banyak tugas adalah...",
            options: ["list", "int", "bool", "float"],
            answer: 0,
            explain: "List bisa menampung banyak item dan mudah ditambah/dihapus."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'tugas = []\ntugas.append("belajar")\ntugas.append("olahraga")\nprint(len(tugas))',
            options: ["2", "1", "0", "Error"],
            answer: 0,
            explain: "Dua kali append membuat panjang list menjadi 2."
          },
          {
            type: "input",
            prompt: "Method list untuk menghapus item berdasarkan nilai adalah...",
            placeholder: "nama method",
            answers: ["remove", "remove()"],
            explain: "tugas.remove('belajar') menghapus item tersebut; pop menghapus berdasarkan indeks."
          },
          {
            type: "order",
            prompt: "Susun kode menyimpan daftar tugas ke file",
            tokens: ["tugas = ['belajar', 'olahraga']", "with open('tugas.txt', 'w') as f:", "    for t in tugas:", "        f.write(t + '\\n')"],
            answer: ["tugas = ['belajar', 'olahraga']", "with open('tugas.txt', 'w') as f:", "    for t in tugas:", "        f.write(t + '\\n')"],
            explain: "Loop menulis tiap tugas di barisnya sendiri agar mudah dibaca ulang."
          },
          {
            type: "truefalse",
            prompt: "Menyimpan data ke file membuat data tetap ada walau program ditutup.",
            answer: true,
            explain: "Benar. File adalah penyimpanan permanen, berbeda dengan variabel yang hilang saat program berhenti."
          },
          {
            type: "match",
            prompt: "Jodohkan operasi dengan method list",
            pairs: [
              { left: "Menambah di akhir", right: "append()" },
              { left: "Menghapus berdasarkan nilai", right: "remove()" },
              { left: "Mengurutkan", right: "sort()" }
            ],
            explain: "Tiga method list yang paling sering dipakai di proyek kecil."
          }
        ]
      },
      {
        id: "u14l3",
        title: "Analisis teks",
        icon: "📊",
        questions: [
          {
            type: "choice",
            prompt: "Apa hasil dari len('halo dunia'.split())?",
            options: ["2", "10", "11", "Error"],
            answer: 0,
            explain: "split() menghasilkan ['halo', 'dunia'] yang panjangnya 2."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'teks = "a b a"\nprint(teks.count("a"))',
            options: ["2", "3", "1", "Error"],
            answer: 0,
            explain: "count menghitung kemunculan huruf a: ada dua."
          },
          {
            type: "input",
            prompt: "Method untuk mengubah seluruh teks menjadi huruf kecil adalah...",
            placeholder: "nama method",
            answers: ["lower", "lower()"],
            explain: "lower() menyamakan kapitalisasi agar pencocokan kata lebih mudah."
          },
          {
            type: "order",
            prompt: "Susun kode menghitung frekuensi kata",
            tokens: ["teks = 'saya suka python python'", "kata = teks.split()", "frekuensi = {}", "for k in kata:", "    frekuensi[k] = frekuensi.get(k, 0) + 1"],
            answer: ["teks = 'saya suka python python'", "kata = teks.split()", "frekuensi = {}", "for k in kata:", "    frekuensi[k] = frekuensi.get(k, 0) + 1"],
            explain: "get(k, 0) memberi nilai awal 0 untuk kata yang belum pernah muncul."
          },
          {
            type: "truefalse",
            prompt: "Dict.get(kunci, 0) aman dipakai untuk menghitung frekuensi tanpa KeyError.",
            answer: true,
            explain: "Benar. get mengembalikan default 0 bila kunci belum ada."
          },
          {
            type: "match",
            prompt: "Jodohkan method string dengan fungsinya",
            pairs: [
              { left: "split()", right: "Memecah jadi list kata" },
              { left: "count()", right: "Menghitung kemunculan" },
              { left: "replace()", right: "Mengganti potongan teks" }
            ],
            explain: "Ketiganya inti dari analisis teks sederhana."
          }
        ]
      },
      {
        id: "u14l4",
        title: "Merapikan program: struktur & pengujian",
        icon: "🧪",
        questions: [
          {
            type: "choice",
            prompt: "Pola if __name__ == '__main__' berguna agar...",
            options: [
              "Kode uji hanya jalan saat file dijalankan langsung",
              "Program berjalan dua kali",
              "File otomatis terhapus",
              "Menghindari import"
            ],
            answer: 0,
            explain: "Saat modul diimpor, blok ini dilewati sehingga tidak mengganggu pemakai modul."
          },
          {
            type: "choice",
            prompt: "Fungsi assert dalam pengujian berfungsi untuk...",
            options: [
              "Memastikan kondisi benar, jika salah melempar AssertionError",
              "Mencetak hasil",
              "Menghentikan program tanpa sebab",
              "Menghapus variabel"
            ],
            answer: 0,
            explain: "assert adalah alat uji sederhana: gagal cepat terlihat saat logika salah."
          },
          {
            type: "input",
            prompt: "Modul bawaan Python untuk pengujian unit adalah...",
            placeholder: "nama modul",
            answers: ["unittest"],
            explain: "unittest menyediakan TestCase, assertEqual, dan alat uji lain."
          },
          {
            type: "order",
            prompt: "Susun struktur program yang rapi",
            tokens: ["def tambah(a, b):", "    return a + b", "def main():", "    print(tambah(2, 3))", "if __name__ == '__main__':", "    main()"],
            answer: ["def tambah(a, b):", "    return a + b", "def main():", "    print(tambah(2, 3))", "if __name__ == '__main__':", "    main()"],
            explain: "Pisahkan logika ke fungsi, buat fungsi main, dan panggil lewat blok penjaga."
          },
          {
            type: "truefalse",
            prompt: "Nama variabel yang jelas dan fungsi pendek membuat program lebih mudah diuji.",
            answer: true,
            explain: "Benar. Kode yang rapi lebih mudah dibaca, diuji, dan diperbaiki."
          },
          {
            type: "match",
            prompt: "Jodohkan bagian program dengan perannya",
            pairs: [
              { left: "def tambah(...)", right: "Logika yang bisa diuji" },
              { left: "def main()", right: "Alur utama program" },
              { left: "assert", right: "Pemeriksaan hasil uji" }
            ],
            explain: "Pemisahan logika dan alur utama memudahkan pengujian otomatis."
          }
        ]
      }
    ]
  },
  {
    id: "unit15",
    icon: "🐼",
    title: "NumPy & Pandas",
    subtitle: "Array dan tabel untuk mengolah data",
    color: "#4f46e5",
    dark: "#4338ca",
    soft: "#e0e7ff",
    lessons: [
      {
        id: "u15l1",
        title: "Array NumPy",
        icon: "🔢",
        questions: [
          {
            type: "choice",
            prompt: "Library Python untuk komputasi array dan angka adalah...",
            options: ["NumPy", "Pandas", "Matplotlib", "Requests"],
            answer: 0,
            explain: "NumPy menyediakan array cepat dan fungsi matematika."
          },
          {
            type: "choice",
            prompt: "Cara umum mengimpor NumPy adalah...",
            options: ["import numpy as np", "import np", "from numpy import numpy", "include numpy"],
            answer: 0,
            explain: "np adalah alias umum agar penulisan singkat."
          },
          {
            type: "input",
            prompt: "Fungsi untuk membuat array dari list: np.____([1, 2, 3])",
            placeholder: "nama fungsi",
            answers: ["array", "array()"],
            explain: "np.array mengubah list menjadi array NumPy."
          },
          {
            type: "truefalse",
            prompt: "Pada array NumPy, a * 2 mengalikan setiap elemen.",
            answer: true,
            explain: "Operasi berlaku ke semua elemen sekaligus."
          },
          {
            type: "choice",
            prompt: "Hasil np.array([1, 2, 3]) + np.array([10, 10, 10]) adalah...",
            options: ["[11, 12, 13]", "[10, 20, 30]", "[1, 2, 3, 10, 10, 10]", "Error"],
            answer: 0,
            explain: "Penjumlahan array bekerja per elemen."
          },
          {
            type: "input",
            prompt: "Atribut untuk melihat ukuran (baris, kolom) array adalah...",
            placeholder: "nama atribut",
            answers: ["shape"],
            explain: "a.shape mengembalikan tuple dimensi."
          },
          {
            type: "match",
            prompt: "Jodohkan fungsi dengan hasilnya",
            pairs: [
              { left: "np.array", right: "Membuat array" },
              { left: "np.zeros", right: "Array berisi nol" },
              { left: "np.arange", right: "Deret angka" },
              { left: "a.shape", right: "Dimensi array" }
            ],
            explain: "Tiap fungsi punya peran berbeda dalam membentuk array."
          }
        ]
      },
      {
        id: "u15l2",
        title: "Indexing & agregasi",
        icon: "🎯",
        questions: [
          {
            type: "choice",
            prompt: "a = np.array([5, 6, 7]). Nilai a[0] adalah...",
            options: ["5", "6", "1", "[5]"],
            answer: 0,
            explain: "Indeks 0 menunjuk elemen pertama."
          },
          {
            type: "input",
            prompt: "Untuk mengambil elemen terakhir array a, tulis a[____]",
            placeholder: "angka",
            answers: ["-1"],
            explain: "Indeks -1 berarti elemen terakhir."
          },
          {
            type: "truefalse",
            prompt: "a[1:3] mengambil dua elemen, yaitu indeks 1 dan 2.",
            answer: true,
            explain: "Batas akhir tidak ikut diambil."
          },
          {
            type: "choice",
            prompt: "a = np.array([1, 2, 3, 4]). Hasil a[a > 2] adalah...",
            options: ["[3, 4]", "[1, 2]", "[2, 3, 4]", "True"],
            answer: 0,
            explain: "Perbandingan menghasilkan mask yang menyaring elemen."
          },
          {
            type: "input",
            prompt: "Fungsi rata-rata array a adalah np.____(a)",
            placeholder: "nama fungsi",
            answers: ["mean", "mean()"],
            explain: "np.mean menjumlahkan lalu membagi jumlah elemen."
          },
          {
            type: "choice",
            prompt: "Pada array 2 dimensi, sum dengan axis=0 menjumlahkan...",
            options: ["tiap kolom", "tiap baris", "semua elemen", "elemen pertama"],
            answer: 0,
            explain: "axis=0 bergerak ke bawah, jadi hasilnya per kolom."
          },
          {
            type: "match",
            prompt: "Jodohkan fungsi dengan hasilnya",
            pairs: [
              { left: "np.sum", right: "Total nilai" },
              { left: "np.mean", right: "Rata-rata" },
              { left: "np.max", right: "Nilai terbesar" },
              { left: "a[1:4]", right: "Potongan elemen" }
            ],
            explain: "Agregasi merangkum banyak nilai menjadi satu angka."
          }
        ]
      },
      {
        id: "u15l3",
        title: "DataFrame dasar",
        icon: "📊",
        questions: [
          {
            type: "choice",
            prompt: "Library Python untuk data tabel adalah...",
            options: ["Pandas", "NumPy", "json", "csv"],
            answer: 0,
            explain: "Pandas menyediakan Series dan DataFrame."
          },
          {
            type: "choice",
            prompt: "Alias umum untuk Pandas adalah...",
            options: ["import pandas as pd", "import pandas as p", "import pd", "from pandas import pandas"],
            answer: 0,
            explain: "pd adalah alias umum di banyak contoh kode."
          },
          {
            type: "input",
            prompt: 'Fungsi membaca file CSV: pd.____("data.csv")',
            placeholder: "nama fungsi",
            answers: ["read_csv", "read_csv()"],
            explain: "read_csv membaca tabel dari file CSV."
          },
          {
            type: "truefalse",
            prompt: 'df["nama"] mengambil satu kolom dari DataFrame.',
            answer: true,
            explain: "Kolom diakses seperti kunci dict."
          },
          {
            type: "choice",
            prompt: "df.head() menampilkan...",
            options: ["5 baris pertama", "5 baris terakhir", "nama kolom", "ukuran tabel"],
            answer: 0,
            explain: "head() untuk mengintip awal data."
          },
          {
            type: "input",
            prompt: "Atribut jumlah baris dan kolom DataFrame adalah df.____",
            placeholder: "nama atribut",
            answers: ["shape"],
            explain: "df.shape memberi tuple (baris, kolom)."
          },
          {
            type: "match",
            prompt: "Jodohkan istilah dengan artinya",
            pairs: [
              { left: "DataFrame", right: "Tabel 2 dimensi" },
              { left: "Series", right: "Satu kolom data" },
              { left: "read_csv", right: "Membaca file CSV" },
              { left: "head()", right: "Melihat awal data" }
            ],
            explain: "Struktur dan fungsi inti Pandas saling melengkapi."
          }
        ]
      },
      {
        id: "u15l4",
        title: "Analisis data",
        icon: "📈",
        questions: [
          {
            type: "choice",
            prompt: 'df[df["nilai"] > 80] menghasilkan...',
            options: ["baris dengan nilai di atas 80", "kolom nilai saja", "rata-rata nilai", "semua baris"],
            answer: 0,
            explain: "Kondisi di dalam kurung menyaring baris."
          },
          {
            type: "input",
            prompt: 'Method rata-rata kolom nilai: df["nilai"].____()',
            placeholder: "nama method",
            answers: ["mean", "mean()"],
            explain: "mean menghitung rata-rata kolom."
          },
          {
            type: "truefalse",
            prompt: 'df.groupby("kelas")["nilai"].mean() menghitung rata-rata per kelas.',
            answer: true,
            explain: "groupby memecah data per kelompok sebelum dihitung."
          },
          {
            type: "choice",
            prompt: "Mengurutkan data dari nilai terbesar memakai...",
            options: ['df.sort_values("nilai", ascending=False)', 'df.sort("nilai")', 'df.order("nilai")', 'df.max("nilai")'],
            answer: 0,
            explain: "ascending=False membalik urutan menjadi menurun."
          },
          {
            type: "match",
            prompt: "Jodohkan method dengan fungsinya",
            pairs: [
              { left: "groupby", right: "Mengelompokkan data" },
              { left: "mean", right: "Rata-rata" },
              { left: "sort_values", right: "Mengurutkan baris" },
              { left: "to_csv", right: "Menyimpan ke CSV" }
            ],
            explain: "Method ini adalah alat harian analisis data."
          },
          {
            type: "order",
            prompt: "Susun alur analisis data",
            tokens: ['import pandas as pd', 'df = pd.read_csv("nilai.csv")', 'lulus = df[df["nilai"] >= 75]', "print(lulus)"],
            answer: ['import pandas as pd', 'df = pd.read_csv("nilai.csv")', 'lulus = df[df["nilai"] >= 75]', "print(lulus)"],
            explain: "Baca data, saring, lalu tampilkan."
          },
          {
            type: "choice",
            prompt: "df.describe() menampilkan...",
            options: ["ringkasan statistik", "nama file", "kode program", "grafik"],
            answer: 0,
            explain: "describe memberi hitungan seperti rata-rata dan kuartil."
          }
        ]
      }
    ]
  }
];

UNITS.push.apply(UNITS, UNITS_EXT);

/* ============================================================
   GUIDES_EXT — materi pengantar untuk 28 pelajaran lanjutan
   (4 kartu per pelajaran, sesuai pola EXTRA_GUIDES)
   ============================================================ */

const GUIDES_EXT = {
  u9l1: [
    { title: "File adalah data yang bertahan", text: "Variabel hilang saat program ditutup. File tetap ada. Karena itu konfigurasi, log, dan data pengguna disimpan di file." },
    { title: "Membuka file dengan open()", text: "open(nama_file, mode) membuka file. Mode r untuk membaca, w untuk menulis (menimpa), a untuk menambah. Setelah selesai, file harus ditutup.", code: 'f = open("data.txt", "r")\nisi = f.read()\nf.close()' },
    { title: "Membaca isi file", text: "read() mengambil seluruh isi, readline() satu baris, readlines() semua baris sebagai list. Pilih sesuai kebutuhan." },
    { title: "Menulis ke file", text: "Mode w menghapus isi lama sebelum menulis. Gunakan write() untuk teks dan tambahkan \\n sendiri bila ingin baris baru." }
  ],
  u9l2: [
    { title: "Masalah membuka manual", text: "Bila error terjadi sebelum close(), file tetap terbuka dan bisa merusak data. Ini alasan with lebih aman." },
    { title: "with menutup otomatis", text: "Blok with menjamin file ditutup, termasuk ketika exception terjadi di dalamnya.", code: 'with open("data.txt", "w") as f:\n    f.write("halo")' },
    { title: "Mode a untuk menambah", text: "Mode a menambahkan data di akhir file tanpa menghapus isi lama. Cocok untuk log harian." },
    { title: "Membaca baris per baris", text: "File bisa diulang dengan for: setiap putaran memberi satu baris. Cara ini hemat memori untuk file besar.", code: 'with open("log.txt") as f:\n    for baris in f:\n        print(baris.strip())' }
  ],
  u9l3: [
    { title: "Error bukan akhir dunia", text: "Python menghentikan program saat exception tidak ditangani. try/except membuat program bisa pulih dan melanjutkan." },
    { title: "Empat blok", text: "try berisi kode berisiko, except menangani error, else jalan bila tidak ada error, finally selalu jalan." },
    { title: "Tangkap error spesifik", text: "Sebaiknya sebut jenis errornya, misalnya except ValueError. Menangkap semua error menyembunyikan bug.", code: 'try:\n    angka = int("abc")\nexcept ValueError:\n    print("bukan angka")' },
    { title: "Satu try, banyak except", text: "Beberapa except berurutan memungkinkan penanganan berbeda untuk tiap jenis error." }
  ],
  u9l4: [
    { title: "raise melempar error sendiri", text: "Bila input tidak valid, kamu bisa menghentikan alur dengan raise. Ini membuat kesalahan terlihat jelas, bukan tersembunyi." },
    { title: "Pilih jenis yang tepat", text: "ValueError untuk nilai salah, TypeError untuk tipe salah, KeyError untuk kunci dict tidak ada." },
    { title: "Validasi di awal", text: "Periksa input di awal fungsi lalu raise bila tidak valid. Ini mencegah error membingungkan di tengah perhitungan.", code: 'def bagi(a, b):\n    if b == 0:\n        raise ValueError("b tidak boleh 0")\n    return a / b' },
    { title: "Pesan error yang membantu", text: "Tulis pesan yang menjelaskan apa yang salah dan cara memperbaikinya. Pesan jelas menghemat waktu debugging." }
  ],
  u10l1: [
    { title: "Class = cetakan", text: "Class mendefinisikan bentuk data dan perilaku. Objek adalah wujud nyata yang dibuat dari cetakan itu." },
    { title: "Membuat class", text: "Tulis class Nama:, lalu isi dengan atribut dan method yang menjorok.", code: 'class Kucing:\n    suara = "meong"' },
    { title: "Membuat objek", text: "Panggil nama class seperti fungsi: k = Kucing(). Setiap objek punya data sendiri." },
    { title: "Atribut vs method", text: "Atribut adalah data (warna, nama), method adalah aksi (berlari, bersuara). Keduanya milik objek." }
  ],
  u10l2: [
    { title: "__init__ dijalankan otomatis", text: "Saat objek dibuat, __init__ dipanggil dan biasanya mengisi atribut awal." },
    { title: "self adalah objeknya", text: "self merujuk pada objek yang sedang dipakai. Tanpa self, method tidak tahu data milik siapa.", code: 'class Siswa:\n    def __init__(self, nama):\n        self.nama = nama' },
    { title: "Method memakai self", text: "Di dalam method, akses atribut lewat self.nama. Ini membuat tiap objek menyimpan datanya sendiri." },
    { title: "Satu class, banyak objek", text: "Setiap objek hasil class punya atribut terpisah, walau dibuat dari class yang sama." }
  ],
  u10l3: [
    { title: "Pewarisan mengurangi duplikasi", text: "Class anak mewarisi semua method dan atribut class induk, lalu bisa menambah atau mengubah perilaku." },
    { title: "Cara mewarisi", text: "Tulis nama induk di dalam kurung: class Kucing(Hewan):", code: 'class Kucing(Hewan):\n    pass' },
    { title: "super() untuk memanggil induk", text: "super().__init__() menjalankan inisialisasi milik induk sebelum menambah data anak." },
    { title: "Kapan memakai pewarisan", text: "Gunakan saat hubungan benar-benar 'adalah jenis'. Kucing adalah hewan. Bila hanya berbagi fungsi, komposisi lebih tepat." }
  ],
  u10l4: [
    { title: "Method dunder", text: "Nama berawalan dan berakhiran dua garis bawah dipanggil otomatis oleh operasi Python tertentu." },
    { title: "__str__ untuk print", text: "Definisikan __str__ agar print(objek) menampilkan teks yang bermakna, bukan alamat memori.", code: 'def __str__(self):\n    return "Buku: " + self.judul' },
    { title: "@property", text: "Property membuat method bisa dibaca seperti atribut, berguna untuk nilai yang dihitung." },
    { title: "Jangan berlebihan", text: "Pakai dunder hanya saat perlu. Terlalu banyak method khusus membuat class sulit dipahami." }
  ],
  u11l1: [
    { title: "Modul = file kode siap pakai", text: "Python punya banyak modul bawaan. Daripada menulis ulang, impor dan pakai." },
    { title: "import nama_modul", text: "Setelah import math, akses isinya lewat math.nama. Ini mencegah benturan nama." },
    { title: "Modul bawaan populer", text: "math untuk hitungan, random untuk acak, datetime untuk waktu, os dan json untuk file dan data." },
    { title: "Import di bagian atas", text: "Kebiasaan baik: letakkan semua import di awal file agar mudah dilihat." }
  ],
  u11l2: [
    { title: "from ... import ...", text: "Mengambil nama tertentu langsung, sehingga bisa dipanggil tanpa awalan modul.", code: 'from math import sqrt\nprint(sqrt(9))' },
    { title: "Alias dengan as", text: "import numpy as np membuat nama lebih pendek dan sudah jadi kebiasaan umum." },
    { title: "Hindari import bintang", text: "from modul import * mencampur banyak nama dan bisa menimpa nama yang sudah ada. Sebutkan yang dipakai saja." },
    { title: "Nama modul = nama file", text: "File alat.py diimpor sebagai import alat. Huruf besar kecil nama harus sama." }
  ],
  u11l3: [
    { title: "Modul sendiri = file .py", text: "Setiap file Python bisa diimpor sebagai modul selama berada di folder yang bisa dijangkau." },
    { title: "Paket = folder modul", text: "Folder berisi beberapa modul disebut paket. Tambahkan __init__.py sebagai penanda." },
    { title: "Penjaga __main__", text: "Kode uji di dalam if __name__ == '__main__' hanya berjalan saat file dieksekusi langsung, tidak saat diimpor.", code: 'if __name__ == "__main__":\n    main()' },
    { title: "Struktur proyek rapi", text: "Pisahkan logika, data, dan tampilan ke file berbeda. Proyek kecil pun lebih mudah dirawat." }
  ],
  u11l4: [
    { title: "pip mengelola paket", text: "pip install memasang library dari PyPI. Ini cara memakai ribuan library siap pakai." },
    { title: "requirements.txt", text: "Catat semua paket proyek di file ini. Orang lain cukup menjalankan pip install -r requirements.txt." },
    { title: "Virtual environment", text: "venv membuat lingkungan terpisah per proyek, sehingga versi library tidak saling bentrok." },
    { title: "Periksa sebelum pasang", text: "Pasang hanya library yang benar-benar dipakai. Semakin sedikit dependensi, semakin mudah proyek dirawat." }
  ],
  u12l1: [
    { title: "Lambda = fungsi satu baris", text: "Dipakai untuk operasi kecil yang tidak perlu nama. Sintaksnya lambda parameter: ekspresi." },
    { title: "Tanpa return", text: "Lambda mengembalikan hasil ekspresinya otomatis. Tidak ada blok dan tidak ada return." },
    { title: "Sering dipakai bersama fungsi lain", text: "sort(key=lambda x: x[1]) mengurutkan berdasarkan elemen kedua.", code: 'data = [("a", 3), ("b", 1)]\ndata.sort(key=lambda x: x[1])' },
    { title: "Bukan pengganti def", text: "Untuk logika lebih dari satu baris, tetap gunakan def. Kode jelas lebih penting daripada kode pendek." }
  ],
  u12l2: [
    { title: "Comprehension mempersingkat loop", text: "[ekspresi for item in iterable] menghasilkan list baru dalam satu baris." },
    { title: "Menambah filter", text: "Tambahkan if di belakang untuk menyaring item.", code: 'genap = [x for x in range(10) if x % 2 == 0]' },
    { title: "Lebih ringkas, tetap terbaca", text: "Comprehension menggantikan pola list kosong + loop + append menjadi satu ekspresi." },
    { title: "Jangan terlalu rumit", text: "Bila comprehension sudah bercabang banyak, pecah kembali menjadi loop biasa agar mudah dibaca." }
  ],
  u12l3: [
    { title: "Comprehension dict", text: "Format {kunci: nilai for item in iterable} membangun dictionary langsung." },
    { title: "Comprehension set", text: "{x for x in data} membuat set, otomatis membuang duplikat." },
    { title: "Generator expression", text: "Kurung biasa (... for ...) menghasilkan generator yang dihitung saat dibutuhkan, hemat memori." },
    { title: "Kapan pakai apa", text: "List bila hasil disimpan, set bila butuh unik, generator bila data besar dan hanya dipakai sekali." }
  ],
  u12l4: [
    { title: "Unpacking", text: "a, b = 1, 2 memecah nilai sesuai posisi. Berguna untuk menukar nilai: a, b = b, a." },
    { title: "zip menggabungkan", text: "zip(a, b) memasangkan elemen dari dua iterable pada posisi yang sama.", code: 'for nama, nilai in zip(nama, nilai):\n    print(nama, nilai)' },
    { title: "f-string berformat", text: "f'{nilai:.2f}' menampilkan dua desimal, f'{nilai:03d}' menambah nol di depan." },
    { title: "Bintang (*)", text: "print(*data) membongkar list menjadi argumen terpisah, dan def f(*args) menampung banyak argumen." }
  ],
  u13l1: [
    { title: "math untuk hitungan pasti", text: "math.sqrt akar, math.floor bulat ke bawah, math.ceil ke atas, math.pi konstanta pi." },
    { title: "random untuk variasi", text: "random.randint(a, b) angka bulat acak termasuk batas, random.choice(list) memilih satu item." },
    { title: "Acak yang bisa diulang", text: "random.seed(42) membuat hasil acak selalu sama, berguna untuk pengujian." },
    { title: "Hasil sqrt berupa float", text: "math.sqrt(16) menghasilkan 4.0, bukan 4. Bila perlu bulat, bungkus dengan int()." }
  ],
  u13l2: [
    { title: "date dan datetime", text: "date untuk tanggal, datetime untuk tanggal plus jam. Import dari modul datetime." },
    { title: "Ambil hari ini", text: "date.today() memberi tanggal sekarang, datetime.now() memberi tanggal dan jam." },
    { title: "Format dengan strftime", text: "%d hari, %m bulan, %Y tahun, %H jam, %M menit, %S detik.", code: 'print(now.strftime("%d-%m-%Y %H:%M"))' },
    { title: "Selisih waktu", text: "Mengurangi dua datetime menghasilkan timedelta yang punya atribut days dan seconds." }
  ],
  u13l3: [
    { title: "os untuk sistem operasi", text: "os.listdir melihat isi folder, os.makedirs membuat folder bertingkat, os.path.join menyusun path." },
    { title: "pathlib lebih modern", text: "Path('folder') / 'file.txt' menyusun path dengan operator garis miring yang rapi di semua OS." },
    { title: "Cek dan buat", text: "Path(...).exists() memeriksa, .mkdir(exist_ok=True) membuat folder tanpa error bila sudah ada.", code: "folder = Path('data')\nfolder.mkdir(exist_ok=True)" },
    { title: "Baca tulis praktis", text: "read_text() dan write_text() membaca/menulis file teks tanpa blok open manual." }
  ],
  u13l4: [
    { title: "json untuk data terstruktur", text: "JSON adalah format teks untuk pertukaran data. Dict dan list mudah diubah ke JSON dan sebaliknya." },
    { title: "dumps vs dump", text: "dumps menghasilkan string, dump menulis ke file. loads dan load adalah kebalikannya." },
    { title: "csv untuk tabel", text: "Modul csv membaca dan menulis data berbentuk baris-kolom. csv.DictReader memberi nama kolom.", code: 'import csv\nwith open("data.csv") as f:\n    for baris in csv.DictReader(f):\n        print(baris)' },
    { title: "Pilih format yang tepat", text: "JSON untuk data bersarang, CSV untuk tabel sederhana. Keduanya mudah dibaca manusia." }
  ],
  u14l1: [
    { title: "Pecah jadi fungsi kecil", text: "Kalkulator punya tiga tugas: membaca input, menghitung, menampilkan. Pisahkan agar mudah diuji." },
    { title: "Validasi operasi", text: "Periksa apakah operator termasuk +-*/ sebelum menghitung. Ini mencegah hasil aneh." },
    { title: "Tangani pembagian nol", text: "Bungkus pembagian dengan try/except ZeroDivisionError agar program tidak berhenti.", code: 'try:\n    print(a / b)\nexcept ZeroDivisionError:\n    print("tidak bisa bagi 0")' },
    { title: "input selalu teks", text: "Ubah input menjadi angka dengan int() atau float() sebelum dihitung." }
  ],
  u14l2: [
    { title: "List untuk kumpulan tugas", text: "List menyimpan banyak item berurutan. Tambah dengan append, hapus dengan remove." },
    { title: "Simpan ke file", text: "Tulis tiap tugas di baris tersendiri. Saat program dibuka lagi, baca file dan isi ulang list." },
    { title: "Baca ulang dengan strip", text: "strip() menghapus \\n di akhir baris agar data bersih.", code: 'with open("tugas.txt") as f:\n    tugas = [b.strip() for b in f]' },
    { title: "Menu sederhana", text: "Gunakan while dan if/elif untuk menu tambah, lihat, hapus, dan keluar." }
  ],
  u14l3: [
    { title: "split memecah kata", text: "teks.split() memecah berdasarkan spasi menjadi list kata." },
    { title: "Hitung frekuensi", text: "Gunakan dict dan dict.get(k, 0) + 1 untuk menghitung berapa kali tiap kata muncul." },
    { title: "Rapikan teks dulu", text: "lower() dan strip() menyamakan bentuk kata agar hitungan akurat.", code: 'kata = teks.lower().split()' },
    { title: "Urutkan hasil", text: "sorted(frekuensi.items(), key=lambda x: x[1], reverse=True) menampilkan kata tersering lebih dulu." }
  ],
  u14l4: [
    { title: "Struktur yang rapi", text: "Kumpulkan logika di fungsi, sediakan main(), dan panggil lewat blok __main__." },
    { title: "assert untuk uji cepat", text: "assert tambah(2, 3) == 5 akan error bila hasil salah, sehingga bug cepat terlihat." },
    { title: "unittest untuk uji formal", text: "Modul unittest menyediakan kelas TestCase dan berbagai method assert untuk pengujian terstruktur." },
    { title: "Selangkah lebih jauh", text: "Setelah dasar dikuasai, lanjutkan ke materi menengah: type hint, decorator, generator, async, dan testing lebih serius." }
  ],
  u15l1: [
    { title: "Kenapa NumPy", text: "List biasa lambat untuk hitungan besar. NumPy menyimpan angka rapat dan cepat." },
    { title: "Membuat array", text: "np.array mengubah list menjadi array.", code: 'import numpy as np\na = np.array([1, 2, 3])' },
    { title: "Operasi per elemen", text: "Aritmatika berlaku ke semua elemen tanpa loop manual." },
    { title: "Atribut penting", text: "shape ukuran, dtype tipe data, ndim jumlah dimensi." }
  ],
  u15l2: [
    { title: "Indeks seperti list", text: "Mulai dari 0; indeks -1 untuk elemen terakhir." },
    { title: "Slicing", text: "a[1:4] mengambil indeks 1 sampai sebelum 4.", code: "print(a[1:4])" },
    { title: "Mask boolean", text: "a[a > 2] menyaring elemen yang memenuhi syarat.", code: "a = np.array([1, 2, 3, 4])\nprint(a[a > 2])" },
    { title: "Agregasi", text: "sum, mean, max, min merangkum data; axis memilih arah." }
  ],
  u15l3: [
    { title: "Pandas = tabel pintar", text: "DataFrame seperti spreadsheet di dalam Python." },
    { title: "Membuat DataFrame", text: "Dict kolom menjadi tabel.", code: 'import pandas as pd\ndf = pd.DataFrame({"nama": ["A", "B"], "nilai": [80, 90]})' },
    { title: "Ambil kolom", text: 'df["nama"] memberi Series; df[["nama", "nilai"]] beberapa kolom.' },
    { title: "Baca file", text: "pd.read_csv membaca CSV; df.head() melihat awal data." }
  ],
  u15l4: [
    { title: "Saring baris", text: 'df[df["nilai"] > 80] menyaring baris sesuai kondisi.', code: 'lulus = df[df["nilai"] >= 75]' },
    { title: "Kelompokkan", text: "groupby mengelompokkan, lalu agregasi seperti mean menghitung per kelompok.", code: 'df.groupby("kelas")["nilai"].mean()' },
    { title: "Urutkan & simpan", text: "sort_values mengurutkan; to_csv menyimpan hasil ke file." },
    { title: "Ringkas data", text: "describe memberi statistik cepat, head melihat awal tabel." }
  ]
};

Object.keys(GUIDES_EXT).forEach(function (id) {
  GUIDES[id] = (GUIDES[id] || []).concat(GUIDES_EXT[id]);
});
