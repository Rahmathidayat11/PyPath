/* ============================================================
   Data kurikulum PyPath — modul 01-dasar
   Setiap pelajaran berisi 5 soal: pilihan ganda, isian, susun kode.
   ============================================================ */

const UNITS = [
  {
    id: "unit1",
    icon: "🐍",
    title: "Kenalan dengan Python",
    subtitle: "print, komentar, dan cara menampilkan output",
    color: "#58cc02",
    dark: "#46a302",
    soft: "#e9ffd9",
    lessons: [
      {
        id: "u1l1",
        title: "Halo, Python!",
        icon: "👋",
        questions: [
          {
            type: "choice",
            prompt: "Perintah mana yang mencetak teks Halo ke layar?",
            options: ['print("Halo")', 'echo("Halo")', 'console.log("Halo")', 'printf("Halo")'],
            answer: 0,
            explain: "print() adalah fungsi bawaan Python untuk menampilkan teks ke layar."
          },
          {
            type: "input",
            prompt: "Tulis satu perintah untuk mencetak angka 7.",
            placeholder: "print(...)",
            answers: ["print(7)"],
            explain: "Angka tidak perlu tanda kutip. Cukup tulis print(7)."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Python")',
            options: ["Python", '"Python"', "print", "Tidak ada output"],
            answer: 0,
            explain: "Tanda kutip hanya penanda teks di dalam kode, tidak ikut dicetak."
          },
          {
            type: "input",
            prompt: "Lengkapi perintah agar mencetak: Halo, Dunia",
            placeholder: 'print("...")',
            answers: ['print("Halo, Dunia")'],
            explain: "Teks yang mengandung spasi dan koma tetap ditulis di dalam tanda kutip."
          },
          {
            type: "order",
            prompt: "Susun perintah untuk mencetak Selamat belajar",
            tokens: ["print", "(", '"Selamat belajar"', ")"],
            answer: ["print", "(", '"Selamat belajar"', ")"],
            explain: "Urutan wajib: nama fungsi, buka kurung, teks, lalu tutup kurung."
          }
        ]
      },
      {
        id: "u1l2",
        title: "Print lebih pintar",
        icon: "🖨️",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Umur:", 17)',
            options: ["Umur: 17", "Umur:17", '("Umur:", 17)', "Error"],
            answer: 0,
            explain: "print() otomatis menambahkan satu spasi di antara argumen."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("a", "b", sep="-")',
            options: ["a-b", "a b", "a, b", "a\nb"],
            answer: 0,
            explain: "Parameter sep menentukan pemisah antar argumen. Di sini dipakai tanda minus."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'print(1, 2, 3, sep=", ")',
            placeholder: "tulis outputnya",
            answers: ["1, 2, 3"],
            explain: "sep=', ' membuat nilai dipisahkan koma dan spasi: 1, 2, 3."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Halo", end=" ")\nprint("Dunia")',
            options: ["Halo Dunia", "Halo\nDunia", "HaloDunia", "Error"],
            answer: 0,
            explain: 'end=" " mengganti penutup baris menjadi spasi, sehingga print kedua menyambung di baris yang sama.'
          },
          {
            type: "choice",
            prompt: "Simbol untuk menulis komentar satu baris di Python adalah...",
            options: ["#", "//", "--", "/* */"],
            answer: 0,
            explain: "Semua teks setelah # di baris yang sama diabaikan oleh Python."
          }
        ]
      },
      {
        id: "u1l3",
        title: "Membaca pesan error",
        icon: "💬",
        questions: [
          {
            type: "choice",
            prompt: "Error apa yang muncul bila menulis print(\"Halo\" tanpa tanda tutup kurung?",
            options: ["SyntaxError", "NameError", "TypeError", "ValueError"],
            answer: 0,
            explain: "Kesalahan penulisan struktur kode seperti kurung tidak ditutup disebut SyntaxError."
          },
          {
            type: "choice",
            prompt: "Kode print(halo) tanpa tanda kutip menghasilkan error...",
            options: ["NameError", "SyntaxError", "IndexError", "ZeroDivisionError"],
            answer: 0,
            explain: "Karena halo tidak dibungkus kutip, Python menganggapnya nama variabel yang belum pernah dibuat."
          },
          {
            type: "choice",
            prompt: "Bagian terakhir pesan error Python biasanya berisi...",
            options: ["penjelasan singkat jenis kesalahannya", "hasil program", "nama pembuat Python", "isi variabel"],
            answer: 0,
            explain: "Baris terakhir traceback memberi tahu jenis error dan penjelasannya, misalnya 'SyntaxError: ...'."
          },
          {
            type: "input",
            prompt: "Tulis perintah yang benar untuk mencetak teks Belajar.",
            placeholder: 'print("...")',
            answers: ['print("Belajar")', "print('Belajar')"],
            explain: "Tanda kutip wajib ada agar Python tahu itu teks, bukan nama variabel."
          },
          {
            type: "choice",
            prompt: "Error bukan tanda kamu gagal. Sikap yang benar saat melihat error adalah...",
            options: ["membaca pesannya untuk tahu baris dan penyebabnya", "menutup program dan menyerah", "menghapus semua kode", "mengabaikan dan lanjut"],
            answer: 0,
            explain: "Pesan error menunjukkan baris yang bermasalah. Membacanya adalah cara tercepat memperbaiki kode."
          }
        ]
      },
      {
        id: "u1l4",
        title: "Program pertamamu",
        icon: "🚀",
        questions: [
          {
            type: "choice",
            prompt: "Fungsi untuk meminta pengguna mengetik sesuatu adalah...",
            options: ["input()", "print()", "read()", "scan()"],
            answer: 0,
            explain: "input() menampilkan pertanyaan lalu menunggu pengguna mengetik jawaban."
          },
          {
            type: "choice",
            prompt: "Hasil dari input() selalu bertipe...",
            options: ["str (teks)", "int (angka)", "float (desimal)", "bool"],
            answer: 0,
            explain: "Walaupun pengguna mengetik angka, input() mengembalikannya sebagai teks. Perlu int() bila ingin dihitung."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut bila pengguna mengetik Rina?",
            code: 'nama = input("Nama: ")\nprint("Halo,", nama)',
            options: ["Halo, Rina", "Halo, nama", "Nama: Rina", "Error"],
            answer: 0,
            explain: "Isi variabel nama diganti dengan teks yang diketik pengguna, lalu dicetak."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut bila pengguna mengetik 5?",
            code: 'x = int(input())\nprint(x + 1)',
            placeholder: "tulis outputnya",
            answers: ["6"],
            explain: "input() menghasilkan teks '5', lalu int() mengubahnya jadi angka 5. Ditambah 1 menjadi 6."
          },
          {
            type: "order",
            prompt: "Susun program: minta nama lalu sapa pengguna",
            tokens: ['nama = input("Nama: ")', 'print("Halo,", nama)'],
            answer: ['nama = input("Nama: ")', 'print("Halo,", nama)'],
            explain: "Minta input dulu, simpan ke variabel, baru cetak. Urutan baris sangat menentukan."
          }
        ]
      }
    ]
  },
  {
    id: "unit2",
    icon: "📦",
    title: "Variabel & Tipe Data",
    subtitle: "Menyimpan nilai dan mengenali tipenya",
    color: "#1cb0f6",
    dark: "#1899d6",
    soft: "#ddf4ff",
    lessons: [
      {
        id: "u2l1",
        title: "Kotak penyimpan nilai",
        icon: "🗃️",
        questions: [
          {
            type: "choice",
            prompt: "Nama variabel mana yang valid di Python?",
            options: ["umur_saya", "2nama", "nama saya", "class"],
            answer: 0,
            explain: "Nama variabel tidak boleh diawali angka, tidak boleh berisi spasi, dan tidak boleh memakai kata kunci seperti class."
          },
          {
            type: "input",
            prompt: "Buat variabel x yang berisi angka 10.",
            placeholder: "x = ...",
            answers: ["x = 10"],
            explain: "Tanda = dipakai untuk mengisi nilai ke variabel, bukan untuk membandingkan."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "nilai = 3.14\nprint(type(nilai))",
            options: ["<class 'float'>", "<class 'int'>", "<class 'str'>", "<class 'bool'>"],
            answer: 0,
            explain: "Bilangan dengan titik desimal bertipe float."
          },
          {
            type: "choice",
            prompt: "Nilai True dan False bertipe data...",
            options: ["bool", "int", "str", "float"],
            answer: 0,
            explain: "bool hanya punya dua nilai: True dan False."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(type("Halo"))',
            options: ["<class 'str'>", "<class 'int'>", "<class 'float'>", "<class 'bool'>"],
            answer: 0,
            explain: "Teks di dalam tanda kutip bertipe str (string)."
          }
        ]
      },
      {
        id: "u2l2",
        title: "Mengubah tipe (casting)",
        icon: "🔄",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(int("42") + 1)',
            options: ["43", "421", "42 + 1", "Error"],
            answer: 0,
            explain: 'int("42") mengubah teks menjadi angka 42, lalu ditambah 1 menjadi 43.'
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(str(7) + "up")',
            options: ["7up", "14", "7 up", "Error"],
            answer: 0,
            explain: "str(7) mengubah angka menjadi teks, lalu digabung dengan teks lain."
          },
          {
            type: "input",
            prompt: 'Tulis kode untuk mengubah teks "3.5" menjadi float.',
            placeholder: 'float("...")',
            answers: ['float("3.5")'],
            explain: "float() mengubah teks angka desimal menjadi tipe float."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(int(3.9))",
            options: ["3", "4", "3.9", "Error"],
            answer: 0,
            explain: "int() memotong bagian desimal, bukan membulatkan."
          },
          {
            type: "choice",
            prompt: "Nilai None di Python bertipe...",
            options: ["NoneType", "null", "bool", "str"],
            answer: 0,
            explain: "None adalah satu-satunya nilai bertipe NoneType, artinya belum ada nilai."
          }
        ]
      },
      {
        id: "u2l3",
        title: "Menggabung teks & angka",
        icon: "🔗",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("5" + "5")',
            options: ["55", "10", "5 5", "Error"],
            answer: 0,
            explain: 'Karena keduanya teks (ada kutip), tanda + berarti menyambung teks: "5" + "5" = "55".'
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(5 + 5)',
            options: ["10", "55", "5 5", "Error"],
            answer: 0,
            explain: "Tanpa kutip, 5 adalah angka, jadi + menghitung penjumlahan: 10."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Umur: " + 17)',
            options: ["Error", "Umur: 17", "Umur:17", "17"],
            answer: 0,
            explain: "Teks tidak bisa langsung digabung angka. Harus dikonversi dulu: str(17)."
          },
          {
            type: "input",
            prompt: "Perbaiki kode agar tidak error dan mencetak: Umur: 17",
            code: 'print("Umur: " + 17)',
            placeholder: 'print("Umur: " + ...)',
            answers: ['print("Umur: " + str(17))'],
            explain: "str() mengubah angka menjadi teks sehingga bisa disambung dengan tanda +."
          },
          {
            type: "choice",
            prompt: "Cara paling rapi untuk menggabungkan teks dan variabel adalah...",
            options: ["f-string: f\"Halo {nama}\"", 'konkatenasi: "Halo " + nama', "print dengan koma", "semua sama saja"],
            answer: 0,
            explain: "f-string paling mudah dibaca dan tidak perlu konversi manual ke teks."
          }
        ]
      },
      {
        id: "u2l4",
        title: "Latihan variabel gabungan",
        icon: "🏋️",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'a = 3\nb = a * 2\na = 10\nprint(b)',
            options: ["6", "20", "3", "10"],
            answer: 0,
            explain: "b diisi dengan hasil a * 2 saat itu (3 * 2 = 6). Mengubah a setelahnya tidak mengubah b."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'x = 5\nx = x + 2\nprint(x)',
            options: ["7", "5", "2", "52"],
            answer: 0,
            explain: "x = x + 2 membaca nilai lama (5), menambah 2, lalu menyimpan kembali: 7."
          },
          {
            type: "choice",
            prompt: "Versi singkat dari x = x + 2 adalah...",
            options: ["x += 2", "x ++", "x + 2", "2 += x"],
            answer: 0,
            explain: "Operator += menambah lalu menyimpan ulang. Ada juga -=, *=, dan /=."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'panjang = 8\nlebar = 3\nprint("Luas:", panjang * lebar)',
            placeholder: "tulis outputnya",
            answers: ["Luas: 24"],
            explain: "8 * 3 = 24. print dengan koma otomatis menambah spasi di antara argumen."
          },
          {
            type: "order",
            prompt: "Susun program menukar isi dua variabel",
            tokens: ["a = 1", "b = 2", "a, b = b, a", "print(a, b)"],
            answer: ["a = 1", "b = 2", "a, b = b, a", "print(a, b)"],
            explain: "Python bisa menukar dua nilai sekaligus dengan a, b = b, a tanpa variabel bantu."
          }
        ]
      }
    ]
  },
  {
    id: "unit3",
    icon: "🧮",
    title: "Operator",
    subtitle: "Berhitung, membandingkan, dan logika",
    color: "#ce82ff",
    dark: "#a568cc",
    soft: "#f5e6ff",
    lessons: [
      {
        id: "u3l1",
        title: "Aritmatika",
        icon: "➗",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(17 // 5)",
            options: ["3", "3.4", "2", "4"],
            answer: 0,
            explain: "// adalah pembagian bulat (floor division): 17 / 5 = 3.4 lalu dipotong ke bawah menjadi 3."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(17 % 5)",
            options: ["2", "3", "3.4", "0"],
            answer: 0,
            explain: "% adalah sisa bagi. 17 = 5 x 3 + 2, jadi sisanya 2."
          },
          {
            type: "input",
            prompt: "Berapa hasil dari 2 ** 3?",
            placeholder: "angka",
            answers: ["8"],
            explain: "** adalah pangkat. 2 pangkat 3 = 2 x 2 x 2 = 8."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(7 / 2)",
            options: ["3.5", "3", "4", "1"],
            answer: 0,
            explain: "Operator / selalu menghasilkan float, walaupun hasilnya bulat."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(2 + 3 * 4)",
            options: ["14", "20", "24", "11"],
            answer: 0,
            explain: "Perkalian dihitung lebih dulu: 3 * 4 = 12, lalu 2 + 12 = 14."
          }
        ]
      },
      {
        id: "u3l2",
        title: "Perbandingan & logika",
        icon: "⚖️",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(10 > 5 and 3 > 7)",
            options: ["False", "True", "10", "Error"],
            answer: 0,
            explain: "and hanya bernilai True jika kedua kondisi benar. 3 > 7 salah, jadi hasilnya False."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(not (4 == 4))",
            options: ["False", "True", "4", "Error"],
            answer: 0,
            explain: "4 == 4 bernilai True, lalu not membaliknya menjadi False."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(80 <= 85 <= 90)",
            options: ["True", "False", "85", "Error"],
            answer: 0,
            explain: "Perbandingan berantai dicek keduanya: 80 <= 85 benar dan 85 <= 90 benar."
          },
          {
            type: "input",
            prompt: "Apa hasil dari 10 != 10?",
            placeholder: "True / False",
            answers: ["False"],
            explain: "!= berarti tidak sama dengan. Karena 10 sama dengan 10, hasilnya False."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(0 or "default")',
            options: ["default", "0", "True", "False"],
            answer: 0,
            explain: "Operator or mengembalikan operand pertama yang dianggap benar. Angka 0 dianggap salah, jadi hasilnya default."
          }
        ]
      },
      {
        id: "u3l3",
        title: "Pembulatan & angka",
        icon: "🔢",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(round(3.7))",
            options: ["4", "3", "3.7", "Error"],
            answer: 0,
            explain: "round() membulatkan ke angka terdekat, berbeda dengan int() yang memotong desimal."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(round(3.14159, 2))",
            options: ["3.14", "3.1", "3", "3.142"],
            answer: 0,
            explain: "Argumen kedua menentukan jumlah angka di belakang koma."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(abs(-7))",
            options: ["7", "-7", "0", "Error"],
            answer: 0,
            explain: "abs() mengembalikan nilai mutlak, selalu positif."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: "print(7 % 3)",
            placeholder: "tulis angkanya",
            answers: ["1"],
            explain: "7 dibagi 3 menyisakan 1. Operator % mengambil sisa bagi."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(2 ** 3 ** 2)",
            options: ["512", "64", "36", "12"],
            answer: 0,
            explain: "Pangkat dihitung dari kanan: 3 ** 2 = 9, lalu 2 ** 9 = 512."
          }
        ]
      },
      {
        id: "u3l4",
        title: "Program hitung sederhana",
        icon: "🧾",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'harga = 2000\njumlah = 4\ntotal = harga * jumlah\nprint(total)',
            options: ["8000", "2000", "4", "6000"],
            answer: 0,
            explain: "2000 dikali 4 menghasilkan 8000."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'harga = 5000\nbayar = 20000\nprint(bayar - harga * 2)',
            placeholder: "tulis angkanya",
            answers: ["10000"],
            explain: "Perkalian didahulukan: 5000 * 2 = 10000, lalu 20000 - 10000 = 10000."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(10 / 3)',
            options: ["3.3333333333333335", "3", "3.3", "1"],
            answer: 0,
            explain: "Operator / selalu menghasilkan float, walaupun hasilnya tidak bulat."
          },
          {
            type: "choice",
            prompt: "Untuk membagi rata 10 apel ke 3 orang dan tahu sisa apel, kamu memakai...",
            options: ["10 // 3 untuk jumlah dan 10 % 3 untuk sisa", "10 / 3 saja", "10 ** 3", "round(10 / 3)"],
            answer: 0,
            explain: "// memberi hasil bagi bulat (3), % memberi sisa (1). Keduanya sering dipakai bersama."
          },
          {
            type: "order",
            prompt: "Susun program menghitung total belanja",
            tokens: ["harga = 5000", "jumlah = 3", "total = harga * jumlah", "print(total)"],
            answer: ["harga = 5000", "jumlah = 3", "total = harga * jumlah", "print(total)"],
            explain: "Siapkan harga, siapkan jumlah, hitung, lalu cetak. Urutan ini harus tepat."
          }
        ]
      }
    ]
  },
  {
    id: "unit4",
    icon: "🔀",
    title: "Percabangan",
    subtitle: "Mengambil keputusan dengan if, elif, else",
    color: "#ff9600",
    dark: "#e08300",
    soft: "#fff0d6",
    lessons: [
      {
        id: "u4l1",
        title: "If dan else",
        icon: "🚦",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'nilai = 85\nif nilai >= 80:\n    print("Lulus")\nelse:\n    print("Belum lulus")',
            options: ["Lulus", "Belum lulus", "85", "Error"],
            answer: 0,
            explain: "85 >= 80 bernilai True, jadi blok if yang dijalankan."
          },
          {
            type: "input",
            prompt: "Kata kunci untuk kondisi alternatif setelah if adalah...",
            placeholder: "kata kunci",
            answers: ["elif"],
            explain: "elif dipakai jika ada lebih dari dua kemungkinan dan dicek berurutan."
          },
          {
            type: "choice",
            prompt: "Blok kode di dalam if ditandai dengan...",
            options: ["indentasi (spasi di awal baris)", "titik koma", "kurung kurawal {}", "garis bawah"],
            answer: 0,
            explain: "Python memakai indentasi, biasanya 4 spasi, untuk menandai blok kode."
          },
          {
            type: "order",
            prompt: "Susun baris kondisi berikut.",
            tokens: ["if", "nilai", ">=", "80", ":"],
            answer: ["if", "nilai", ">=", "80", ":"],
            explain: "Baris if selalu diakhiri tanda titik dua."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'if 0:\n    print("Jalan")\nelse:\n    print("Tidak jalan")',
            options: ["Tidak jalan", "Jalan", "0", "Error"],
            answer: 0,
            explain: "Angka 0 dianggap False, jadi blok else yang dijalankan."
          }
        ]
      },
      {
        id: "u4l2",
        title: "Kondisi yang lebih pintar",
        icon: "🧠",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'nama = ""\nif nama:\n    print("Ada isi")\nelse:\n    print("Kosong")',
            options: ["Kosong", "Ada isi", '""', "Error"],
            answer: 0,
            explain: "String kosong dianggap False, jadi blok else dijalankan."
          },
          {
            type: "choice",
            prompt: "Jika n bernilai 7, apa hasil ekspresi berikut?",
            code: '"genap" if n % 2 == 0 else "ganjil"',
            options: ["ganjil", "genap", "7", "True"],
            answer: 0,
            explain: "7 % 2 = 1, kondisi salah, jadi hasilnya bagian else: ganjil."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "x = 15\nprint(x > 0 and x < 10)",
            options: ["False", "True", "15", "Error"],
            answer: 0,
            explain: "x > 0 benar, tetapi x < 10 salah. Karena memakai and, hasilnya False."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'if 3 > 2:\n    print("Ya")',
            placeholder: "tulis outputnya",
            answers: ["Ya"],
            explain: "3 > 2 benar, jadi isi blok if dicetak."
          },
          {
            type: "choice",
            prompt: "Bolehkah else berdiri sendiri tanpa if sebelumnya?",
            options: ["Tidak, akan SyntaxError", "Boleh saja", "Boleh, dianggap if True", "Boleh jika memakai titik dua"],
            answer: 0,
            explain: "else selalu harus berpasangan dengan if atau elif."
          }
        ]
      },
      {
        id: "u4l3",
        title: "Elif berantai",
        icon: "🪜",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'nilai = 75\nif nilai >= 90:\n    print("A")\nelif nilai >= 70:\n    print("B")\nelif nilai >= 50:\n    print("C")',
            options: ["B", "A", "C", "B dan C"],
            answer: 0,
            explain: "Python berhenti di kondisi pertama yang benar. 75 >= 70 terpenuhi, jadi hanya B yang dicetak."
          },
          {
            type: "choice",
            prompt: "Bila kondisi if terpenuhi, apakah elif setelahnya masih diperiksa?",
            options: ["Tidak, langsung dilewati", "Ya, tetap diperiksa", "Ya, dan juga dijalankan", "Tergantung indentasi"],
            answer: 0,
            explain: "Hanya satu blok dari if/elif/else yang dijalankan. Sisanya dilewati begitu ada yang cocok."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'x = 15\nif x > 100:\n    print("besar")\nelif x > 10:\n    print("sedang")\nelse:\n    print("kecil")',
            options: ["sedang", "besar", "kecil", "besar dan sedang"],
            answer: 0,
            explain: "15 > 100 salah, tapi 15 > 10 benar, sehingga blok elif yang jalan."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'umur = 8\nif umur < 5:\n    print("balita")\nelif umur < 13:\n    print("anak-anak")\nelse:\n    print("remaja")',
            placeholder: "tulis outputnya",
            answers: ["anak-anak"],
            explain: "8 < 5 salah, tapi 8 < 13 benar, jadi hasilnya anak-anak."
          },
          {
            type: "order",
            prompt: "Susun kode klasifikasi angka",
            tokens: ["n = 0", "if n > 0:", '    print("positif")', "elif n < 0:", '    print("negatif")', 'else:', '    print("nol")'],
            answer: ["n = 0", "if n > 0:", '    print("positif")', "elif n < 0:", '    print("negatif")', "else:", '    print("nol")'],
            explain: "Urutan wajib: if dulu, lalu elif, dan else paling akhir tanpa kondisi."
          }
        ]
      },
      {
        id: "u4l4",
        title: "Latihan percabangan",
        icon: "🧩",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'suhu = 30\nif suhu > 35:\n    print("panas sekali")\nprint("selesai")',
            options: ["selesai", "panas sekali", "panas sekali lalu selesai", "tidak ada output"],
            answer: 0,
            explain: 'Kondisi 30 > 35 salah, jadi baris menjoroknya dilewati. Baris "selesai" tidak menjorok, jadi selalu dicetak.'
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'kata = "halo"\nif "a" in kata:\n    print("ada huruf a")\nelse:\n    print("tidak ada")',
            options: ["ada huruf a", "tidak ada", "Error", "tidak ada output"],
            answer: 0,
            explain: "Operator in memeriksa apakah suatu karakter ada di dalam teks."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'nilai = 65\nif nilai >= 75:\n    print("lulus")\nelse:\n    print("remedial")',
            placeholder: "tulis outputnya",
            answers: ["remedial"],
            explain: "65 < 75, kondisi salah, sehingga blok else yang dijalankan."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'password = "abc123"\nif password == "abc123" and len(password) >= 6:\n    print("berhasil")\nelse:\n    print("gagal")',
            options: ["berhasil", "gagal", "Error", "abc123"],
            answer: 0,
            explain: 'Kedua syarat benar: password cocok dan panjangnya 6 >= 6. and mengharuskan keduanya benar.'
          },
          {
            type: "order",
            prompt: "Susun kode cek bilangan genap atau ganjil",
            tokens: ["n = 4", "if n % 2 == 0:", '    print("genap")', 'else:', '    print("ganjil")'],
            answer: ["n = 4", "if n % 2 == 0:", '    print("genap")', "else:", '    print("ganjil")'],
            explain: "n % 2 == 0 artinya habis dibagi dua, tanda bilangan genap."
          }
        ]
      }
    ]
  },
  {
    id: "unit5",
    icon: "🔁",
    title: "Perulangan",
    subtitle: "Mengulang pekerjaan dengan for dan while",
    color: "#f25c8a",
    dark: "#cf416d",
    soft: "#ffe4ed",
    lessons: [
      {
        id: "u5l1",
        title: "For dan range",
        icon: "🔂",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "for i in range(3):\n    print(i)",
            options: ["0 1 2", "1 2 3", "0 1 2 3", "3"],
            answer: 0,
            explain: "range(3) menghasilkan 0, 1, 2. Angka akhir tidak termasuk."
          },
          {
            type: "input",
            prompt: "Berapa kali loop berjalan pada kode berikut?",
            code: "for i in range(1, 5):\n    print(i)",
            placeholder: "jumlah",
            answers: ["4"],
            explain: "Nilai yang dihasilkan 1, 2, 3, 4 sehingga loop berjalan 4 kali."
          },
          {
            type: "choice",
            prompt: "Apa isi list(range(2, 10, 3))?",
            options: ["[2, 5, 8]", "[2, 4, 6, 8]", "[2, 3, 4, 5]", "[3, 6, 9]"],
            answer: 0,
            explain: "range(nilai_awal, batas, langkah): mulai 2, tambah 3 terus, berhenti sebelum 10."
          },
          {
            type: "order",
            prompt: "Susun header loop agar berjalan 5 kali.",
            tokens: ["for", "i", "in", "range(5):"],
            answer: ["for", "i", "in", "range(5):"],
            explain: "Pola header for: for variabel in iterable:"
          },
          {
            type: "choice",
            prompt: "range(5) dimulai dari angka...",
            options: ["0", "1", "5", "-1"],
            answer: 0,
            explain: "Tanpa nilai awal, range dimulai dari 0."
          }
        ]
      },
      {
        id: "u5l2",
        title: "While, break, continue",
        icon: "⏳",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "n = 3\nwhile n > 0:\n    print(n)\n    n -= 1",
            options: ["3 2 1", "3 2 1 0", "1 2 3", "3 3 3"],
            answer: 0,
            explain: "Loop berhenti saat n menjadi 0 karena kondisi n > 0 sudah salah."
          },
          {
            type: "choice",
            prompt: "Kata kunci break berfungsi untuk...",
            options: ["menghentikan loop", "melewati satu iterasi", "mengulang loop", "menambah counter"],
            answer: 0,
            explain: "break langsung keluar dari loop, tidak melanjutkan sisa iterasi."
          },
          {
            type: "choice",
            prompt: "Kata kunci continue berfungsi untuk...",
            options: ["melewati iterasi saat ini", "menghentikan loop", "mengulang dari awal", "menutup program"],
            answer: 0,
            explain: "continue melompat ke iterasi berikutnya tanpa menjalankan sisa kode di bawahnya."
          },
          {
            type: "input",
            prompt: "Kata kunci untuk keluar dari loop lebih awal adalah...",
            placeholder: "kata kunci",
            answers: ["break"],
            explain: "break berguna ketika kondisi berhenti baru diketahui di tengah loop."
          },
          {
            type: "choice",
            prompt: "Apa akibat dari while True tanpa break?",
            options: ["Loop berjalan tanpa henti", "Loop berjalan sekali", "Program error", "Loop dilewati"],
            answer: 0,
            explain: "Kondisi selalu True sehingga perlu break atau cara lain untuk berhenti."
          }
        ]
      },
      {
        id: "u5l3",
        title: "For ke list & teks",
        icon: "🎯",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'for buah in ["apel", "jeruk"]:\n    print(buah)',
            options: ["apel lalu jeruk di baris terpisah", "apel jeruk satu baris", '["apel", "jeruk"]', "Error"],
            answer: 0,
            explain: "for mengambil setiap item list satu per satu. Setiap print menulis di baris baru."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'total = 0\nfor n in [1, 2, 3]:\n    total += n\nprint(total)',
            options: ["6", "123", "3", "0"],
            answer: 0,
            explain: "Variabel total menampung hasil penjumlahan berjalan: 0+1+2+3 = 6."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'for huruf in "abc":\n    print(huruf.upper())',
            options: ["A lalu B lalu C", "abc", "ABC satu baris", "Error"],
            answer: 0,
            explain: "for atas teks mengambil tiap karakter, lalu upper() menjadikannya huruf besar."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'for i in range(3):\n    print(i * 2)',
            placeholder: "tulis tiap baris dipisah koma",
            answers: ["0, 2, 4"],
            explain: "i bernilai 0, 1, 2; dikali 2 menjadi 0, 2, 4."
          },
          {
            type: "order",
            prompt: "Susun program menjumlahkan isi list",
            tokens: ["total = 0", "for n in [4, 5, 6]:", "    total += n", "print(total)"],
            answer: ["total = 0", "for n in [4, 5, 6]:", "    total += n", "print(total)"],
            explain: "Pola akumulasi: siapkan wadah bernilai 0, tambahkan di dalam loop, cetak setelah loop."
          }
        ]
      },
      {
        id: "u5l4",
        title: "Loop bersarang & akumulasi",
        icon: "🪆",
        questions: [
          {
            type: "choice",
            prompt: "Berapa kali print dijalankan pada kode berikut?",
            code: 'for i in range(2):\n    for j in range(3):\n        print(i, j)',
            options: ["6 kali", "5 kali", "2 kali", "3 kali"],
            answer: 0,
            explain: "Loop luar 2 putaran, loop dalam 3 putaran, sehingga 2 x 3 = 6 kali."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'kata = "halo"\nbesar = ""\nfor h in kata:\n    besar += h.upper()\nprint(besar)',
            options: ["HALO", "halo", "H dan H...", "Error"],
            answer: 0,
            explain: "Setiap huruf diubah ke besar lalu disambung ke variabel besar."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'hitung = 0\nfor n in [2, 4, 6]:\n    if n > 3:\n        hitung += 1\nprint(hitung)',
            placeholder: "tulis angkanya",
            answers: ["2"],
            explain: "Nilai yang lebih besar dari 3 adalah 4 dan 6, jadi hitungannya 2."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'for i in range(1, 4):\n    print("*" * i)',
            options: ["* lalu ** lalu ***", "*** tiga kali", "1 2 3", "Error"],
            answer: 0,
            explain: "Perkalian teks mengulang karakter: i=1 jadi *, i=2 jadi **, i=3 jadi ***."
          },
          {
            type: "choice",
            prompt: "Apa kegunaan utama variabel penampung (akumulator) di dalam loop?",
            options: ["mengumpulkan hasil tiap putaran", "mempercepat program", "menghentikan loop", "mengubah tipe data"],
            answer: 0,
            explain: "Akumulator menyimpan hasil berjalan, misalnya total penjumlahan atau teks gabungan."
          }
        ]
      }
    ]
  },
  {
    id: "unit6",
    icon: "🗂️",
    title: "Struktur Data",
    subtitle: "List, tuple, set, dan dict",
    color: "#10b981",
    dark: "#0b8f65",
    soft: "#d9f7ee",
    lessons: [
      {
        id: "u6l1",
        title: "List dan indexing",
        icon: "📋",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'buah = ["apel", "jeruk", "mangga"]\nprint(buah[1])',
            options: ["jeruk", "apel", "mangga", "1"],
            answer: 0,
            explain: "Indeks dimulai dari 0, jadi indeks 1 adalah elemen kedua: jeruk."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'buah = ["apel", "jeruk", "mangga"]\nprint(buah[-1])',
            options: ["mangga", "apel", "jeruk", "Error"],
            answer: 0,
            explain: "Indeks negatif dihitung dari belakang. -1 berarti elemen terakhir."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print([1, 2, 3, 4, 5][1:3])",
            options: ["[2, 3]", "[1, 2]", "[2, 3, 4]", "[3, 4]"],
            answer: 0,
            explain: "Slicing [1:3] mengambil indeks 1 dan 2, batas akhir 3 tidak ikut."
          },
          {
            type: "input",
            prompt: 'Tulis perintah untuk menambahkan "durian" ke akhir list buah.',
            placeholder: "buah....",
            answers: ['buah.append("durian")'],
            explain: "append() menambahkan satu elemen baru di akhir list."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(len([1, 2, 3]))",
            options: ["3", "2", "6", "1"],
            answer: 0,
            explain: "len() menghitung jumlah elemen di dalam list."
          }
        ]
      },
      {
        id: "u6l2",
        title: "Dict, set, tuple",
        icon: "🔑",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'siswa = {"nama": "Ani", "umur": 17}\nprint(siswa["nama"])',
            options: ["Ani", "nama", "17", "Error"],
            answer: 0,
            explain: "Dict menyimpan pasangan kunci-nilai. Kunci nama berisi Ani."
          },
          {
            type: "input",
            prompt: 'Tulis kode untuk mengambil nilai umur dari dict siswa.',
            placeholder: "siswa[...]",
            answers: ['siswa["umur"]'],
            explain: "Nilai diambil dengan menulis nama variabel lalu kunci di dalam kurung siku."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "print(len(set([1, 1, 2, 3, 3])))",
            options: ["3", "5", "2", "4"],
            answer: 0,
            explain: "set membuang duplikat, sehingga tersisa 1, 2, 3."
          },
          {
            type: "choice",
            prompt: "Struktur data yang isinya tidak bisa diubah setelah dibuat adalah...",
            options: ["tuple", "list", "dict", "set"],
            answer: 0,
            explain: "Tuple bersifat immutable; list, dict, dan set bisa diubah."
          },
          {
            type: "choice",
            prompt: "Metode dict untuk mengambil nilai dengan nilai cadangan adalah...",
            options: ["get()", "take()", "find()", "read()"],
            answer: 0,
            explain: 'siswa.get("alamat", "-") mengembalikan "-" jika kunci tidak ada, tanpa error.'
          }
        ]
      },
      {
        id: "u6l3",
        title: "Method list yang sering dipakai",
        icon: "🧰",
        questions: [
          {
            type: "choice",
            prompt: "Apa isi list setelah kode berikut?",
            code: 'a = [1, 2, 3]\na.append(4)\nprint(a)',
            options: ["[1, 2, 3, 4]", "[4, 1, 2, 3]", "[1, 2, 3]", "Error"],
            answer: 0,
            explain: "append() menambahkan item di akhir list."
          },
          {
            type: "choice",
            prompt: "Apa isi list setelah kode berikut?",
            code: 'a = [1, 2, 3]\na.remove(2)\nprint(a)',
            options: ["[1, 3]", "[2]", "[1, 2]", "Error"],
            answer: 0,
            explain: "remove(2) mencari dan membuang nilai 2 dari list."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'a = [3, 1, 2]\na.sort()\nprint(a)',
            options: ["[1, 2, 3]", "[3, 2, 1]", "[3, 1, 2]", "Error"],
            answer: 0,
            explain: "sort() mengurutkan isi list dari kecil ke besar secara langsung."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'a = [10, 20, 30]\nprint(sum(a))',
            placeholder: "tulis angkanya",
            answers: ["60"],
            explain: "sum() menjumlahkan semua angka di dalam list: 10 + 20 + 30 = 60."
          },
          {
            type: "choice",
            prompt: "Method untuk mengambil lalu membuang item terakhir list adalah...",
            options: ["pop()", "append()", "remove()", "clear()"],
            answer: 0,
            explain: "pop() mengembalikan item terakhir sekaligus menghapusnya dari list."
          }
        ]
      },
      {
        id: "u6l4",
        title: "Latihan struktur data",
        icon: "🗂️",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'siswa = {"nama": "Rina", "umur": 17}\nfor kunci in siswa:\n    print(kunci)',
            options: ["nama lalu umur", "Rina lalu 17", "nama: Rina", "Error"],
            answer: 0,
            explain: "Loop atas dict secara bawaan mengambil kuncinya saja."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'siswa = {"nama": "Rina"}\nprint(siswa.get("umur", "?"))',
            options: ["?", "None", "Error", "umur"],
            answer: 0,
            explain: "Kunci umur tidak ada, jadi get() mengembalikan nilai cadangan ?."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'buah = ["apel", "jeruk", "mangga"]\nprint(buah[1])',
            placeholder: "tulis jawabannya",
            answers: ["jeruk"],
            explain: "Indeks dimulai dari 0, jadi buah[1] adalah item kedua: jeruk."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'a = [1, 2]\nb = [3, 4]\nprint(a + b)',
            options: ["[1, 2, 3, 4]", "[4, 6]", "[[1, 2], [3, 4]]", "Error"],
            answer: 0,
            explain: "Tanda + pada list menggabungkan kedua list menjadi satu."
          },
          {
            type: "order",
            prompt: "Susun kode menyimpan data siswa di dict",
            tokens: ['siswa = {}', 'siswa["nama"] = "Rina"', 'siswa["umur"] = 17', 'print(siswa)'],
            answer: ['siswa = {}', 'siswa["nama"] = "Rina"', 'siswa["umur"] = 17', "print(siswa)"],
            explain: "Buat dict kosong, isi kunci satu per satu, lalu cetak."
          }
        ]
      }
    ]
  },
  {
    id: "unit7",
    icon: "🔤",
    title: "String",
    subtitle: "Mengolah teks huruf demi huruf",
    color: "#6c7cff",
    dark: "#4f5edb",
    soft: "#e6e9ff",
    lessons: [
      {
        id: "u7l1",
        title: "Indeks dan slicing",
        icon: "✂️",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Python"[0])',
            options: ["P", "y", "n", "Python"],
            answer: 0,
            explain: "Indeks 0 adalah karakter pertama dari string."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Python"[-1])',
            options: ["n", "P", "o", "Error"],
            answer: 0,
            explain: "Indeks -1 mengambil karakter terakhir: n."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Python"[0:3])',
            options: ["Pyt", "Pyth", "yth", "Python"],
            answer: 0,
            explain: "Slicing 0:3 mengambil karakter indeks 0, 1, dan 2."
          },
          {
            type: "input",
            prompt: 'Tulis kode untuk mengubah "python" menjadi huruf besar semua.',
            placeholder: '"python"....',
            answers: ['"python".upper()'],
            explain: "upper() mengembalikan salinan string dengan semua huruf besar."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(len("Python"))',
            options: ["6", "5", "7", "0"],
            answer: 0,
            explain: "len() menghitung jumlah karakter. P-y-t-h-o-n ada 6."
          }
        ]
      },
      {
        id: "u7l2",
        title: "f-string dan method",
        icon: "🧵",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'nama = "Budi"\nprint(f"Halo {nama}")',
            options: ["Halo Budi", "Halo {nama}", 'Halo "Budi"', "Error"],
            answer: 0,
            explain: "f-string mengganti isi kurung kurawal dengan nilai variabel."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'print("Py" + "thon")',
            placeholder: "tulis outputnya",
            answers: ["Python"],
            explain: "Tanda + pada string menggabungkan kedua teks."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("a,b,c".split(","))',
            options: ["['a', 'b', 'c']", "['a,b,c']", "a b c", "['abc']"],
            answer: 0,
            explain: "split(',') memecah string menjadi list berdasarkan pemisah koma."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("  halo  ".strip())',
            options: ["halo", "  halo  ", "halo  ", "  halo"],
            answer: 0,
            explain: "strip() menghapus spasi kosong di awal dan akhir teks."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'print("ha" * 3)',
            placeholder: "tulis outputnya",
            answers: ["hahaha"],
            explain: "Perkalian string mengulang teks sebanyak angka pengalinya."
          }
        ]
      },
      {
        id: "u7l3",
        title: "Memeriksa isi teks",
        icon: "🔍",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("123".isdigit())',
            options: ["True", "False", "123", "Error"],
            answer: 0,
            explain: "isdigit() bernilai True bila semua karakter adalah angka."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("abc".isalpha())',
            options: ["True", "False", "abc", "Error"],
            answer: 0,
            explain: "isalpha() bernilai True bila semua karakter adalah huruf."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("halo".startswith("ha"))',
            options: ["True", "False", "halo", "Error"],
            answer: 0,
            explain: "startswith() memeriksa apakah teks diawali potongan tertentu."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'print("banana".count("a"))',
            placeholder: "tulis angkanya",
            answers: ["3"],
            explain: "count() menghitung berapa kali sebuah karakter muncul: ba-na-na memiliki 3 huruf a."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print("halo dunia".find("dunia"))',
            options: ["5", "4", "-1", "True"],
            answer: 0,
            explain: "find() memberi posisi awal potongan teks. Indeks dimulai dari 0, jadi d berada di posisi 5."
          }
        ]
      },
      {
        id: "u7l4",
        title: "Studi kasus teks",
        icon: "📄",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'nama = "  rina  "\nprint(nama.strip().title())',
            options: ["Rina", "rina", "  Rina  ", "RINA"],
            answer: 0,
            explain: "strip() membuang spasi tepi, title() menjadikan huruf awal tiap kata besar."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 's = "a,b,c"\nprint(s.split(","))',
            options: ["['a', 'b', 'c']", "abc", "a b c", "Error"],
            answer: 0,
            explain: "split(',') memecah teks menjadi list dengan pemisah koma."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'kata = "katak"\nprint(kata == kata[::-1])',
            placeholder: "True / False",
            answers: ["True"],
            explain: "kata[::-1] membalik teks menjadi katak juga, jadi keduanya sama: palindrom."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'print(" ".join(["saya", "belajar", "python"]))',
            options: ["saya belajar python", "saya,belajar,python", "['saya', 'belajar']", "Error"],
            answer: 0,
            explain: "join() menyambung item list dengan pemisah berupa spasi."
          },
          {
            type: "order",
            prompt: "Susun kode menampilkan inisial nama",
            tokens: ['nama = "rina putri"', "bagian = nama.split()", 'print(bagian[0][0].upper() + bagian[1][0].upper())'],
            answer: ['nama = "rina putri"', "bagian = nama.split()", 'print(bagian[0][0].upper() + bagian[1][0].upper())'],
            explain: "split() memecah nama, lalu [0][0] mengambil huruf pertama dari tiap kata."
          }
        ]
      }
    ]
  },
  {
    id: "unit8",
    icon: "🧩",
    title: "Fungsi",
    subtitle: "Membungkus kode agar bisa dipakai ulang",
    color: "#ff7a45",
    dark: "#e06435",
    soft: "#ffe8de",
    lessons: [
      {
        id: "u8l1",
        title: "Membuat fungsi",
        icon: "🛠️",
        questions: [
          {
            type: "input",
            prompt: "Kata kunci untuk mendefinisikan fungsi di Python adalah...",
            placeholder: "kata kunci",
            answers: ["def"],
            explain: "def diikuti nama fungsi, kurung parameter, lalu titik dua."
          },
          {
            type: "order",
            prompt: "Susun header fungsi sapa dengan parameter nama.",
            tokens: ["def", "sapa", "(", "nama", ")", ":"],
            answer: ["def", "sapa", "(", "nama", ")", ":"],
            explain: "Pola header: def nama_fungsi(parameter):"
          },
          {
            type: "choice",
            prompt: "Kata kunci return berfungsi untuk...",
            options: ["mengembalikan nilai dari fungsi", "menampilkan nilai ke layar", "menghentikan program", "membuat variabel global"],
            answer: 0,
            explain: "Nilai hasil fungsi bisa disimpan atau diolah lagi oleh pemanggilnya."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def sapa(nama):\n    print("Halo", nama)\n\nsapa("Ani")',
            options: ["Halo Ani", "Halo nama", "Ani", "Error"],
            answer: 0,
            explain: "Saat dipanggil, parameter nama diisi nilai Ani."
          },
          {
            type: "choice",
            prompt: "Memanggil fungsi dengan argumen lebih sedikit dari parameter akan...",
            options: ["menghasilkan TypeError", "mengisi otomatis dengan None", "tetap berjalan", "menghasilkan 0"],
            answer: 0,
            explain: "Semua parameter wajib diisi kecuali punya nilai default."
          }
        ]
      },
      {
        id: "u8l2",
        title: "Nilai default dan return",
        icon: "📤",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def sapa(nama="Teman"):\n    print("Halo", nama)\n\nsapa()',
            options: ["Halo Teman", "Halo nama", "Halo", "Error"],
            answer: 0,
            explain: "Karena argumen tidak diberikan, parameter memakai nilai default Teman."
          },
          {
            type: "input",
            prompt: "Kata kunci untuk mengirim nilai keluar dari fungsi adalah...",
            placeholder: "kata kunci",
            answers: ["return"],
            explain: "return mengakhiri fungsi sekaligus mengirim nilai hasilnya."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: "def luas():\n    return 4 * 5\n\nprint(luas())",
            options: ["20", "None", "4 * 5", "Error"],
            answer: 0,
            explain: "Fungsi mengembalikan 20, lalu print mencetaknya."
          },
          {
            type: "choice",
            prompt: "Variabel yang dibuat di dalam fungsi...",
            options: ["hanya bisa dipakai di dalam fungsi itu", "bisa diakses di mana saja", "otomatis menjadi global", "menyebabkan error"],
            answer: 0,
            explain: "Variabel lokal hanya hidup selama fungsi berjalan."
          },
          {
            type: "choice",
            prompt: "Fungsi yang tidak memakai return menghasilkan nilai...",
            options: ["None", "0", "False", "Error"],
            answer: 0,
            explain: "Tanpa return, Python mengembalikan None secara otomatis."
          }
        ]
      },
      {
        id: "u8l3",
        title: "Parameter & argumen lanjutan",
        icon: "🎛️",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def salam(nama, sapaan="Halo"):\n    print(sapaan + ", " + nama)\n\nsalam("Rina")\nsalam("Budi", "Selamat pagi")',
            options: ["Halo, Rina lalu Selamat pagi, Budi", "Error", "Halo, Rina dua kali", "Selamat pagi, Budi dua kali"],
            answer: 0,
            explain: "Panggilan pertama memakai nilai default Halo, panggilan kedua menggantinya."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def luas(p, l):\n    return p * l\n\nprint(luas(l=3, p=5))',
            options: ["15", "Error", "53", "8"],
            answer: 0,
            explain: "Argumen kata kunci (l=3, p=5) boleh ditulis tidak berurutan karena namanya disebut."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def f(x):\n    x = x * 2\n    print(x)\n\nx = 5\nf(x)\nprint(x)',
            options: ["10 lalu 5", "10 lalu 10", "5 lalu 10", "5 lalu 5"],
            answer: 0,
            explain: "x di dalam fungsi adalah salinan lokal. Mengubahnya tidak memengaruhi x di luar."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'def ganda(n):\n    return n * 2\n\na = ganda(3)\nb = ganda(a)\nprint(b)',
            placeholder: "tulis angkanya",
            answers: ["12"],
            explain: "ganda(3) menghasilkan 6, lalu ganda(6) menghasilkan 12."
          },
          {
            type: "choice",
            prompt: "Kapan sebaiknya memakai argumen kata kunci seperti luas(p=5, l=3)?",
            options: ["agar jelas dan tidak tertukar urutannya", "agar program lebih cepat", "bila tidak ada parameter", "tidak pernah boleh"],
            answer: 0,
            explain: "Argumen kata kunci membuat pemanggilan lebih mudah dibaca dan bebas dari salah urutan."
          }
        ]
      },
      {
        id: "u8l4",
        title: "Studi kasus fungsi",
        icon: "🏆",
        questions: [
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def cek_genap(n):\n    return n % 2 == 0\n\nprint(cek_genap(10))',
            options: ["True", "False", "10", "Error"],
            answer: 0,
            explain: "10 % 2 == 0 bernilai True, dan hasil perbandingan itulah yang dikembalikan."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def sapa(nama="teman", tanda="!"):\n    print("Hai " + nama + tanda)\n\nsapa(tanda="??")',
            options: ["Hai teman??", "Hai !", "Hai ??", "Error"],
            answer: 0,
            explain: "nama tidak diisi sehingga memakai default teman, sementara tanda diganti ??."
          },
          {
            type: "input",
            prompt: "Apa output dari kode berikut?",
            code: 'def total(harga, diskon=0):\n    return harga - harga * diskon\n\nprint(total(100, 1))',
            placeholder: "tulis angkanya",
            answers: ["0"],
            explain: "diskon 1 berarti 100 persen: 100 - 100 = 0."
          },
          {
            type: "choice",
            prompt: "Apa output dari kode berikut?",
            code: 'def deret(n):\n    hasil = []\n    for i in range(1, n + 1):\n        hasil.append(i)\n    return hasil\n\nprint(deret(3))',
            options: ["[1, 2, 3]", "[0, 1, 2]", "3", "Error"],
            answer: 0,
            explain: "Fungsi mengumpulkan angka 1 sampai n ke dalam list lalu mengembalikannya."
          },
          {
            type: "order",
            prompt: "Susun fungsi menghitung luas lingkaran",
            tokens: ["def luas_lingkaran(r):", "    pi = 3.14", "    return pi * r * r", "print(luas_lingkaran(7))"],
            answer: ["def luas_lingkaran(r):", "    pi = 3.14", "    return pi * r * r", "print(luas_lingkaran(7))"],
            explain: "Definisikan fungsi beserta isinya, panggil di luar. Baris di dalam fungsi harus menjorok."
          }
        ]
      }
    ]
  }
];

/* ============================================================
   Materi pengantar — ditampilkan SEBELUM soal pada tiap pelajaran.
   Setiap langkah: { title, text, code? }
   ============================================================ */

const GUIDES = {
  u1l1: [
    {
      title: "Python bekerja seperti resep masakan",
      text: "Program adalah daftar perintah yang dibaca Python dari atas ke bawah, satu per satu. Kalau tidak ada perintah, tidak terjadi apa-apa. Jadi tugas pertamamu: memberi perintah."
    },
    {
      title: "print() = perintah menampilkan",
      text: "print adalah fungsi bawaan Python untuk menampilkan sesuatu ke layar. Cara memakainya: tulis print, buka kurung, isi yang mau ditampilkan, lalu tutup kurung.",
      code: 'print("Halo")'
    },
    {
      title: "Teks harus pakai tanda kutip",
      text: "Teks (disebut string) selalu dibungkus tanda kutip, boleh kutip dua atau kutip satu. Angka tidak perlu kutip. Perhatikan: yang tercetak hanya isinya, tanda kutipnya tidak ikut tampil.",
      code: 'print("Halo, Dunia")\nprint(7)'
    },
    {
      title: "Satu baris, satu perintah",
      text: "Setiap perintah ditulis di barisnya sendiri. Python tidak butuh titik koma seperti bahasa lain. Cukup tekan Enter untuk pindah perintah."
    }
  ],
  u1l2: [
    {
      title: "Satu print, banyak isi",
      text: "Kamu bisa memasukkan beberapa nilai sekaligus ke dalam print, dipisahkan tanda koma. Python otomatis memberi satu spasi di antaranya.",
      code: 'print("Umur:", 17)'
    },
    {
      title: "Mengatur pemisah dengan sep",
      text: "Kalau tidak suka spasi bawaan, gunakan sep untuk menentukan pemisahnya sendiri. Pemisah ditulis sebagai teks di dalam kutip.",
      code: 'print("a", "b", sep="-")'
    },
    {
      title: "Mengatur akhir baris dengan end",
      text: "Secara bawaan print mengakhiri baris (pindah ke baris baru). end bisa menggantinya, misalnya dengan spasi, sehingga print berikutnya menyambung di baris yang sama.",
      code: 'print("Halo", end=" ")\nprint("Dunia")'
    },
    {
      title: "Komentar: catatan untuk manusia",
      text: "Teks setelah tanda # diabaikan Python. Gunanya untuk menulis catatan agar kode mudah dipahami. Ini tidak akan muncul saat program dijalankan.",
      code: '# ini catatan, tidak dijalankan\nprint("Halo")  # komentar di akhir baris'
    }
  ],
  u2l1: [
    {
      title: "Variabel = kotak berlabel",
      text: "Variabel adalah tempat menyimpan nilai supaya bisa dipakai lagi nanti. Kamu memberi nama pada kotak itu, lalu mengisi nilainya dengan tanda sama dengan (=).",
      code: 'nama = "Rina"\nprint(nama)'
    },
    {
      title: "Tanda = berarti 'isi dengan'",
      text: "Dalam Python, = bukan 'sama dengan' seperti di matematika, melainkan perintah mengisi. Nilai di kanan disimpan ke nama di kiri.",
      code: 'umur = 17\numur = 18   # isi lama diganti'
    },
    {
      title: "Tipe data yang paling sering dipakai",
      text: "Teks (string) memakai kutip, bilangan bulat (int) tanpa kutip, bilangan desimal (float) memakai titik, dan True/False (bool) untuk nilai benar/salah.",
      code: 'nama = "Rina"      # str\numur = 17          # int\ntinggi = 158.5      # float\nlulus = True        # bool'
    },
    {
      title: "Aturan penamaan",
      text: "Nama variabel tidak boleh diawali angka dan tidak boleh memakai spasi. Gunakan garis bawah sebagai pengganti spasi, misalnya nilai_akhir."
    }
  ],
  u2l2: [
    {
      title: "Tipe bisa berubah",
      text: "Nilai dari input pengguna selalu berupa teks, padahal kadang kita butuh angka. Karena itu Python menyediakan fungsi untuk mengubah tipe (casting).",
      code: 'umur = "17"\nprint(umur + 1)   # error: teks + angka'
    },
    {
      title: "int() mengubah ke bilangan bulat",
      text: "int() membaca teks angka lalu menjadikannya bilangan bulat, sehingga bisa dihitung.",
      code: 'umur = int("17")\nprint(umur + 1)   # 18'
    },
    {
      title: "str() dan float()",
      text: "str() mengubah apa pun menjadi teks, float() mengubah menjadi bilangan desimal. Ini penting saat menggabungkan angka dengan teks.",
      code: 'print("Umur: " + str(17))\nprint(float("2.5") + 1)'
    },
    {
      title: "Cek tipe dengan type()",
      text: "Kalau penasaran sebuah nilai bertipe apa, panggil type(). Ini membantu saat hasil program tidak seperti yang kamu harapkan.",
      code: 'print(type(17))\nprint(type("17"))'
    }
  ],
  u3l1: [
    {
      title: "Python adalah kalkulator",
      text: "Python bisa menghitung langsung. Operator dasar: + tambah, - kurang, * kali, / bagi.",
      code: 'print(2 + 3)    # 5\nprint(10 / 4)   # 2.5'
    },
    {
      title: "Bagi bulat, sisa bagi, dan pangkat",
      text: "// membagi lalu membuang desimalnya, % mengambil sisa bagi, dan ** memangkatkan.",
      code: 'print(10 // 4)  # 2\nprint(10 % 4)   # 2\nprint(2 ** 3)   # 8'
    },
    {
      title: "Urutan pengerjaan",
      text: "Perkalian dan pembagian dikerjakan lebih dulu daripada penjumlahan dan pengurangan. Gunakan tanda kurung kalau ingin mengubah urutannya.",
      code: 'print(2 + 3 * 4)    # 14\nprint((2 + 3) * 4)  # 20'
    },
    {
      title: "Bisa dipakai di variabel",
      text: "Hasil hitungan bisa disimpan ke variabel, lalu dipakai lagi di hitungan berikutnya.",
      code: 'harga = 5000\njumlah = 3\ntotal = harga * jumlah\nprint(total)'
    }
  ],
  u3l2: [
    {
      title: "Membandingkan dua nilai",
      text: "Perbandingan menghasilkan True atau False. Operatornya: == sama dengan, != tidak sama, > lebih besar, < lebih kecil, >= dan <=.",
      code: 'print(5 == 5)   # True\nprint(5 != 5)   # False\nprint(7 > 10)   # False'
    },
    {
      title: "Hati-hati: = dan ==",
      text: "Satu tanda = untuk mengisi nilai ke variabel. Dua tanda == untuk menanyakan 'apakah sama?'. Ini kesalahan pemula yang paling sering terjadi.",
      code: 'x = 5        # mengisi\nprint(x == 5)  # menanyakan'
    },
    {
      title: "Menggabung kondisi: and, or, not",
      text: "and benar bila keduanya benar, or benar bila salah satu benar, not membalik nilai.",
      code: 'umur = 17\nprint(umur > 10 and umur < 20)  # True\nprint(not True)                  # False'
    },
    {
      title: "Membandingkan teks juga bisa",
      text: "Dua teks bisa dibandingkan dengan ==. Hasilnya True bila isinya persis sama.",
      code: 'print("apel" == "apel")  # True'
    }
  ],
  u4l1: [
    {
      title: "Mengambil keputusan dengan if",
      text: "if menjalankan blok kode hanya bila kondisinya benar. Tulis if, kondisinya, lalu tanda titik dua (:).",
      code: 'umur = 20\nif umur >= 18:\n    print("Dewasa")'
    },
    {
      title: "Indentasi bukan hiasan",
      text: "Baris di dalam if harus menjorok ke dalam (biasanya 4 spasi). Indentasi inilah yang menandai bagian mana yang ikut perintah if. Tanpa indentasi, Python error.",
      code: 'if True:\n    print("masuk if")   # menjorok\nprint("selalu jalan")   # di luar if'
    },
    {
      title: "Menambahkan else",
      text: "else dijalankan bila kondisi if tidak terpenuhi. Jadi hanya satu dari dua blok yang berjalan.",
      code: 'nilai = 60\nif nilai >= 70:\n    print("Lulus")\nelse:\n    print("Belum lulus")'
    },
    {
      title: "Beberapa pilihan dengan elif",
      text: "elif berarti 'kalau tidak, tapi jika...'. Kamu bisa memakai beberapa elif berurutan. Python memeriksa dari atas dan berhenti di kondisi pertama yang benar.",
      code: 'nilai = 85\nif nilai >= 90:\n    print("A")\nelif nilai >= 80:\n    print("B")\nelse:\n    print("C")'
    }
  ],
  u4l2: [
    {
      title: "if bisa berisi lebih dari satu syarat",
      text: "Gabungkan kondisi dengan and/or langsung di dalam if, sehingga tidak perlu if bersarang.",
      code: 'umur = 25\ntiket = True\nif umur >= 18 and tiket:\n    print("Boleh masuk")'
    },
    {
      title: "if di dalam if (bersarang)",
      text: "Kadang lebih jelas bila if diletakkan di dalam if. Ingat: setiap tingkat menambah satu indentasi.",
      code: 'if umur >= 18:\n    if tiket:\n        print("Boleh masuk")'
    },
    {
      title: "Nilai dianggap benar atau salah",
      text: "Angka 0, teks kosong, dan None dianggap False. Angka selain 0 dan teks berisi dianggap True. Jadi if nama: sudah cukup, tidak perlu if nama != ''.",
      code: 'nama = ""\nif nama:\n    print("ada nama")\nelse:\n    print("nama kosong")'
    },
    {
      title: "Bentuk singkat satu baris",
      text: "Untuk keputusan sederhana, if dan else bisa ditulis dalam satu baris. Hasilnya sama, hanya lebih ringkas.",
      code: 'umur = 20\nstatus = "Dewasa" if umur >= 18 else "Anak"\nprint(status)'
    }
  ],
  u5l1: [
    {
      title: "Mengulang dengan for",
      text: "for menjalankan blok kode berkali-kali. Tulis for, nama variabel penampung, kata in, lalu kumpulan nilainya.",
      code: 'for huruf in "abc":\n    print(huruf)'
    },
    {
      title: "range() membuat deret angka",
      text: "range(5) menghasilkan 0,1,2,3,4 — dimulai dari 0 dan berhenti sebelum 5. range(1, 4) menghasilkan 1,2,3.",
      code: 'for i in range(3):\n    print(i)\n\nfor i in range(1, 4):\n    print(i)'
    },
    {
      title: "Melangkah dengan range(start, stop, step)",
      text: "Argumen ketiga menentukan loncatan. range(0, 10, 2) menghasilkan 0,2,4,6,8.",
      code: 'for i in range(0, 10, 2):\n    print(i)'
    },
    {
      title: "Indentasi tetap wajib",
      text: "Sama seperti if, isi perulangan harus menjorok. Kode yang tidak menjorok dianggap di luar perulangan dan hanya dijalankan sekali.",
      code: 'for i in range(3):\n    print("di dalam")   # 3 kali\nprint("selesai")       # 1 kali'
    }
  ],
  u5l2: [
    {
      title: "Mengulang selama kondisi benar",
      text: "while terus mengulang selama kondisinya True. Pastikan ada sesuatu yang mengubah kondisi, kalau tidak perulangan tidak berhenti.",
      code: 'hitung = 1\nwhile hitung <= 3:\n    print(hitung)\n    hitung += 1'
    },
    {
      title: "Berhenti lebih awal dengan break",
      text: "break langsung keluar dari perulangan, walaupun kondisinya masih benar.",
      code: 'for i in range(10):\n    if i == 3:\n        break\n    print(i)'
    },
    {
      title: "Melewati satu putaran dengan continue",
      text: "continue melompati sisa kode di putaran itu dan langsung lanjut ke putaran berikutnya.",
      code: 'for i in range(5):\n    if i == 2:\n        continue\n    print(i)'
    },
    {
      title: "Kapan pakai for, kapan while",
      text: "Pakai for bila jumlah pengulangan sudah diketahui. Pakai while bila pengulangan bergantung pada kondisi yang berubah selama program berjalan."
    }
  ],
  u6l1: [
    {
      title: "List = deretan nilai",
      text: "List menyimpan banyak nilai dalam satu variabel, ditulis dengan tanda kurung siku dan dipisahkan koma.",
      code: 'buah = ["apel", "jeruk", "mangga"]\nprint(buah)'
    },
    {
      title: "Ambil satu item dengan indeks",
      text: "Indeks dimulai dari 0. Jadi buah[0] adalah apel. Indeks negatif menghitung dari belakang: buah[-1] adalah item terakhir.",
      code: 'print(buah[0])   # apel\nprint(buah[-1])  # mangga'
    },
    {
      title: "Menambah dan mengubah isi",
      text: "append() menambah di akhir, sedangkan tugas ke indeks tertentu mengganti isinya.",
      code: 'buah.append("pisang")\nbuah[1] = "anggur"\nprint(buah)'
    },
    {
      title: "Menghitung isi dengan len()",
      text: "len() memberi jumlah item. Ingat: jumlah item berbeda dengan indeks terakhir (selalu kurang satu).",
      code: 'print(len(buah))          # 4\nprint(buah[len(buah) - 1]) # item terakhir'
    }
  ],
  u6l2: [
    {
      title: "Dictionary: pasangan kunci dan nilai",
      text: "Dict menyimpan data berpasangan. Kunci dipakai untuk mengambil nilainya, ditulis dengan kurung kurawal.",
      code: 'siswa = {"nama": "Rina", "umur": 17}\nprint(siswa["nama"])'
    },
    {
      title: "Menambah dan mengubah dict",
      text: "Tulis kunci baru dengan nilai, atau timpa kunci yang sudah ada. get() lebih aman karena tidak error saat kunci tidak ditemukan.",
      code: 'siswa["kelas"] = "XI"\nprint(siswa.get("alamat", "tidak ada"))'
    },
    {
      title: "Tuple: list yang tidak bisa diubah",
      text: "Tuple mirip list tetapi memakai tanda kurung biasa dan isinya tetap. Cocok untuk data yang seharusnya tidak berubah.",
      code: 'titik = (3, 5)\nprint(titik[0])'
    },
    {
      title: "Set: kumpulan tanpa duplikat",
      text: "Set menyimpan nilai unik. Kalau ada nilai kembar, hanya satu yang disimpan. Urutannya tidak dijamin.",
      code: 'angka = {1, 2, 2, 3}\nprint(angka)   # {1, 2, 3}'
    }
  ],
  u7l1: [
    {
      title: "String adalah deretan karakter",
      text: "Teks di Python tersusun dari karakter yang bisa diambil satu per satu memakai indeks, sama seperti list.",
      code: 'kata = "Python"\nprint(kata[0])   # P\nprint(kata[-1])  # n'
    },
    {
      title: "Slicing: mengambil potongan",
      text: "Tulis kata[mulai:selesai]. Karakter di posisi 'selesai' tidak ikut. Kalau salah satu dikosongkan, artinya dari awal atau sampai akhir.",
      code: 'print(kata[0:3])  # Pyt\nprint(kata[:2])   # Py\nprint(kata[3:])   # hon'
    },
    {
      title: "Langkah pada slicing",
      text: "Argumen ketiga adalah langkah. kata[::2] mengambil setiap karakter kedua. Langkah -1 membalik teks.",
      code: 'print(kata[::2])   # Pto\nprint(kata[::-1])  # nohtyP'
    },
    {
      title: "Panjang teks dengan len()",
      text: "len() menghitung jumlah karakter, termasuk spasi. Indeks terakhir selalu len() - 1.",
      code: 'print(len(kata))   # 6'
    }
  ],
  u7l2: [
    {
      title: "Menyisipkan nilai dengan f-string",
      text: "Tambahkan huruf f di depan teks, lalu tulis variabel di dalam kurung kurawal. Cara ini paling mudah dibaca.",
      code: 'nama = "Rina"\numur = 17\nprint(f"Nama {nama}, umur {umur}")'
    },
    {
      title: "Bisa berisi hitungan",
      text: "Di dalam kurung kurawal f-string kamu boleh menulis ekspresi, bukan hanya nama variabel.",
      code: 'harga = 5000\nprint(f"Total: {harga * 3}")'
    },
    {
      title: "Method teks yang sering dipakai",
      text: "upper() membuat huruf besar, lower() huruf kecil, strip() membuang spasi di tepi, replace() mengganti bagian teks.",
      code: 'kata = "  Halo  "\nprint(kata.strip().upper())      # HALO\nprint("apel".replace("a", "o"))  # opel'
    },
    {
      title: "Memecah dan menggabung teks",
      text: "split() memecah teks menjadi list, join() menggabung list menjadi teks.",
      code: 'print("a,b,c".split(","))\nprint("-".join(["a", "b"]))'
    }
  ],
  u8l1: [
    {
      title: "Fungsi = kode yang bisa dipakai ulang",
      text: "Kalau ada langkah yang sering diulang, bungkus dalam fungsi. Tulis def, nama fungsi, tanda kurung, lalu titik dua.",
      code: 'def sapa():\n    print("Halo!")\n\nsapa()\nsapa()'
    },
    {
      title: "Fungsi bisa menerima masukan",
      text: "Nilai di dalam tanda kurung disebut parameter. Saat memanggil fungsi, isi parameter dengan argumen.",
      code: 'def sapa(nama):\n    print("Halo, " + nama)\n\nsapa("Rina")'
    },
    {
      title: "Parameter lebih dari satu",
      text: "Pisahkan parameter dengan koma. Urutan argumen saat memanggil harus sesuai urutan parameternya.",
      code: 'def perkenalan(nama, umur):\n    print(f"{nama} berumur {umur}")\n\nperkenalan("Rina", 17)'
    },
    {
      title: "Definisi dulu, panggil kemudian",
      text: "Fungsi baru bisa dipakai setelah baris def-nya dijalankan. Karena itu def biasanya ditulis di atas sebelum pemanggilan."
    }
  ],
  u8l2: [
    {
      title: "Mengembalikan nilai dengan return",
      text: "return mengirim hasil keluar dari fungsi, sehingga hasilnya bisa disimpan atau dihitung lagi. Tanpa return, hasilnya None.",
      code: 'def tambah(a, b):\n    return a + b\n\nhasil = tambah(2, 3)\nprint(hasil)   # 5'
    },
    {
      title: "Nilai default parameter",
      text: "Parameter boleh punya nilai bawaan. Nilai itu dipakai bila saat memanggil kamu tidak mengisinya.",
      code: 'def sapa(nama="teman"):\n    print("Halo, " + nama)\n\nsapa()\nsapa("Rina")'
    },
    {
      title: "return langsung menghentikan fungsi",
      text: "Begitu return dijalankan, sisa kode di dalam fungsi tidak dieksekusi. Ini sering dipakai untuk keluar lebih awal.",
      code: 'def cek(nilai):\n    if nilai < 0:\n        return "negatif"\n    return "positif"'
    },
    {
      title: "Variabel di dalam fungsi bersifat lokal",
      text: "Variabel yang dibuat di dalam fungsi hanya hidup di sana dan tidak bisa dipakai di luar. Ini menjaga fungsi tetap mandiri."
    }
  ],
  u1l3: [
    {
      title: "Error bukan tanda gagal",
      text: "Setiap programmer melihat error setiap hari. Error sebenarnya adalah petunjuk yang menunjukkan bagian mana yang bermasalah, lengkap dengan nama barisnya."
    },
    {
      title: "SyntaxError: aturan penulisan dilanggar",
      text: "Error ini muncul saat kode tidak ditulis sesuai aturan Python, misalnya kurung atau tanda kutip tidak ditutup.",
      code: 'print("Halo"    # lupa tutup kurung → SyntaxError'
    },
    {
      title: "NameError: nama belum dikenal",
      text: "Muncul saat kamu memakai nama yang belum pernah dibuat. Sering terjadi karena lupa memberi tanda kutip pada teks.",
      code: 'print(halo)     # NameError: halo dianggap variabel\nprint("halo")   # benar, ini teks'
    },
    {
      title: "Cara membaca pesan error",
      text: "Baca dari baris paling bawah: di situ tertulis jenis error dan penjelasannya. Lalu lihat nomor baris yang ditunjuk, biasanya masalahnya ada di sana."
    }
  ],
  u1l4: [
    {
      title: "Program yang bisa bertanya",
      text: "Supaya program tidak selalu sama, ia bisa meminta masukan dari pengguna memakai input(). Tulis pertanyaannya di dalam tanda kutip.",
      code: 'nama = input("Nama kamu: ")\nprint("Halo,", nama)'
    },
    {
      title: "input() selalu menghasilkan teks",
      text: "Walaupun pengguna mengetik angka, hasil input() tetap berupa teks. Jadi tulisan 5 dan angka 5 berbeda bagi Python.",
      code: 'x = input()      # pengguna ketik 5\nprint(x + "!")   # "5!" bukan 6'
    },
    {
      title: "Mengubah masukan menjadi angka",
      text: "Kalau masukan itu angka dan ingin dihitung, bungkus dengan int() untuk bilangan bulat atau float() untuk desimal.",
      code: 'umur = int(input("Umur: "))\nprint(umur + 1)'
    },
    {
      title: "Alur kerja sebuah program",
      text: "Pola paling umum: minta masukan, olah di dalam variabel, lalu tampilkan hasilnya. Itu sudah cukup untuk membuat program berguna."
    }
  ],
  u2l3: [
    {
      title: "Tanda + punya dua arti",
      text: "Kalau kedua sisinya angka, + berarti menjumlah. Kalau kedua sisinya teks, + berarti menyambung. Hasilnya bisa sangat berbeda.",
      code: 'print(5 + 5)        # 10\nprint("5" + "5")    # 55'
    },
    {
      title: "Kenapa teks + angka error",
      text: "Python tidak mau menebak maksudmu. Menyambung teks dengan angka langsung akan menyebabkan error.",
      code: 'print("Umur: " + 17)   # TypeError'
    },
    {
      title: "Perbaikan dengan str()",
      text: "Ubah dulu angkanya menjadi teks memakai str(), baru sambung. Cara ini bekerja, tetapi tulisannya agak panjang.",
      code: 'print("Umur: " + str(17))'
    },
    {
      title: "Cara paling rapi: f-string",
      text: "Tulis huruf f di depan teks, lalu letakkan variabel di dalam kurung kurawal. Python akan mengisinya otomatis tanpa perlu str().",
      code: 'umur = 17\nprint(f"Umur: {umur}")'
    }
  ],
  u2l4: [
    {
      title: "Nilai disalin saat ditugaskan",
      text: "Ketika kamu menulis b = a, Python menyalin nilai a saat itu juga. Mengubah a kemudian tidak mengubah b.",
      code: 'a = 3\nb = a\na = 10\nprint(b)   # 3, bukan 10'
    },
    {
      title: "Menambah isi variabel lama",
      text: "Pola x = x + 2 artinya: ambil nilai lama, tambahkan, simpan kembali ke nama yang sama.",
      code: 'x = 5\nx = x + 2\nprint(x)   # 7'
    },
    {
      title: "Bentuk singkat dengan +=",
      text: "Python menyediakan tulisan singkat: += untuk menambah, -= untuk mengurangi, *= untuk mengali, /= untuk membagi.",
      code: 'x = 5\nx += 2     # sama dengan x = x + 2\nprint(x)   # 7'
    },
    {
      title: "Menukar dua nilai sekaligus",
      text: "Python lebih ringkas daripada banyak bahasa lain: cukup tulis a, b = b, a untuk menukar isi kedua variabel.",
      code: 'a = 1\nb = 2\na, b = b, a\nprint(a, b)   # 2 1'
    }
  ],
  u3l3: [
    {
      title: "Membulatkan dengan round()",
      text: "round() membulatkan ke bilangan terdekat. Berbeda dengan int() yang hanya memotong bagian desimal.",
      code: 'print(round(3.7))   # 4\nprint(int(3.7))     # 3'
    },
    {
      title: "Menentukan jumlah desimal",
      text: "Isi argumen kedua untuk menentukan berapa angka di belakang koma yang diinginkan.",
      code: 'print(round(3.14159, 2))   # 3.14'
    },
    {
      title: "Nilai mutlak dengan abs()",
      text: "abs() mengubah angka negatif menjadi positif, berguna saat kamu hanya peduli besar selisihnya.",
      code: 'print(abs(-7))   # 7\nprint(abs(3 - 10))   # 7'
    },
    {
      title: "Pangkat dihitung dari kanan",
      text: "Operator ** dihitung dari paling kanan dulu. Jadi 2 ** 3 ** 2 berarti 2 pangkat (3 pangkat 2), bukan (2 pangkat 3) pangkat 2.",
      code: 'print(2 ** 3 ** 2)   # 2 ** 9 = 512'
    }
  ],
  u3l4: [
    {
      title: "Menghitung total belanja",
      text: "Kombinasi variabel dan operator sudah cukup untuk membuat kalkulator sederhana: simpan harga dan jumlah, lalu kalikan.",
      code: 'harga = 5000\njumlah = 3\ntotal = harga * jumlah\nprint(total)'
    },
    {
      title: "Perkalian jalan lebih dulu",
      text: "Ingat urutan operasi. Bila ingin penjumlahan didahulukan, bungkus dengan tanda kurung.",
      code: 'print(2 + 3 * 4)     # 14\nprint((2 + 3) * 4)   # 20'
    },
    {
      title: "Pembagian selalu menghasilkan desimal",
      text: "Operator / selalu memberi hasil bertipe float, walaupun angkanya habis dibagi. Itu sebabnya 10 / 2 menghasilkan 5.0.",
      code: 'print(10 / 2)    # 5.0\nprint(10 // 3)   # 3'
    },
    {
      title: "Jumlah bagi dan sisa",
      text: "Pakai // untuk jumlah yang bisa dibagi rata, dan % untuk sisanya. Keduanya sering dipakai bersama.",
      code: 'print(10 // 3)   # 3\nprint(10 % 3)    # 1'
    }
  ],
  u4l3: [
    {
      title: "Lebih dari dua pilihan",
      text: "Bila kemungkinannya banyak, gunakan elif setelah if. Setiap elif memeriksa satu kemungkinan tambahan.",
      code: 'nilai = 75\nif nilai >= 90:\n    print("A")\nelif nilai >= 70:\n    print("B")\nelse:\n    print("C")'
    },
    {
      title: "Hanya satu blok yang dijalankan",
      text: "Python memeriksa dari atas. Begitu menemukan kondisi yang benar, ia menjalankan blok itu dan mengabaikan sisanya."
    },
    {
      title: "Urutan kondisi itu penting",
      text: "Letakkan kondisi yang paling khusus di atas. Kalau tidak, kondisi yang lebih umum bisa menutupinya.",
      code: '# salah urutan: nilai 95 tetap masuk C\nif nilai >= 50:\n    print("C")\nelif nilai >= 90:\n    print("A")'
    },
    {
      title: "Selalu ada else di akhir",
      text: "else tidak punya kondisi dan dijalankan bila semua kondisi di atasnya salah. Ini menjadi penanganan terakhir."
    }
  ],
  u4l4: [
    {
      title: "Kode di luar if tetap berjalan",
      text: "Hanya baris yang menjorok masuk ke dalam if. Baris tanpa indentasi di bawahnya selalu dijalankan.",
      code: 'if False:\n    print("tidak jalan")\nprint("selalu jalan")'
    },
    {
      title: "Memeriksa isi teks dengan in",
      text: "Operator in memeriksa apakah sebuah karakter atau potongan ada di dalam teks, hasilnya True atau False.",
      code: 'print("a" in "halo")   # True'
    },
    {
      title: "Menggabung beberapa syarat",
      text: "and mengharuskan keduanya benar, or cukup salah satu. Cocok untuk memeriksa syarat bertingkat seperti login.",
      code: 'if user == "admin" and len(pin) == 4:\n    print("masuk")'
    },
    {
      title: "Pola genap dan ganjil",
      text: "Sisa bagi dengan 2 adalah cara klasik memeriksa bilangan genap. Kalau sisanya 0 berarti genap.",
      code: 'if n % 2 == 0:\n    print("genap")\nelse:\n    print("ganjil")'
    }
  ],
  u5l3: [
    {
      title: "for bekerja pada list",
      text: "Kamu bisa mengulang langsung atas isi list. Setiap putaran, variabel penampung berisi satu item berikutnya.",
      code: 'for buah in ["apel", "jeruk"]:\n    print(buah)'
    },
    {
      title: "Pola akumulasi",
      text: "Untuk menjumlahkan atau mengumpulkan data, siapkan wadah sebelum loop, isi di dalam loop, lalu gunakan setelah loop.",
      code: 'total = 0\nfor n in [1, 2, 3]:\n    total += n\nprint(total)   # 6'
    },
    {
      title: "for juga bekerja pada teks",
      text: "Teks tersusun dari karakter, sehingga for bisa mengambil hurufnya satu per satu.",
      code: 'for huruf in "abc":\n    print(huruf.upper())'
    },
    {
      title: "Kapan pakai list, kapan pakai range",
      text: "Pakai list bila sudah punya datanya. Pakai range() bila hanya butuh mengulang sebanyak N kali atau butuh deret angka."
    }
  ],
  u5l4: [
    {
      title: "Loop di dalam loop",
      text: "Loop boleh diletakkan di dalam loop. Setiap putaran loop luar, loop dalam berjalan penuh dari awal.",
      code: 'for i in range(2):\n    for j in range(3):\n        print(i, j)'
    },
    {
      title: "Menghitung jumlah putaran",
      text: "Untuk loop bersarang, jumlah putaran adalah hasil kali jumlah putaran masing-masing. Ini penting agar program tidak terlalu berat.",
      code: '# 2 x 3 = 6 kali print dijalankan'
    },
    {
      title: "Membangun teks di dalam loop",
      text: "Akumulasi tidak hanya angka, teks juga bisa. Sering dipakai untuk menyusun kalimat dari potongan-potongan.",
      code: 'hasil = ""\nfor h in "halo":\n    hasil += h.upper()\nprint(hasil)   # HALO'
    },
    {
      title: "Menyaring dengan if di dalam loop",
      text: "Kamu bisa menambahkan if di dalam loop untuk hanya memproses item tertentu, misalnya menghitung nilai di atas batas.",
      code: 'hitung = 0\nfor n in [2, 4, 6]:\n    if n > 3:\n        hitung += 1'
    }
  ],
  u6l3: [
    {
      title: "Menambah isi list",
      text: "append() menambahkan satu item di akhir list. Ini metode list yang paling sering dipakai.",
      code: 'a = [1, 2, 3]\na.append(4)\nprint(a)   # [1, 2, 3, 4]'
    },
    {
      title: "Membuang isi list",
      text: "remove() membuang item berdasarkan nilainya, sedangkan pop() membuang item terakhir sekaligus mengembalikannya.",
      code: 'a = [1, 2, 3]\na.remove(2)\nprint(a)   # [1, 3]'
    },
    {
      title: "Mengurutkan list",
      text: "sort() mengurutkan isi list secara langsung dari kecil ke besar. Untuk urutan besar ke kecil pakai sort(reverse=True).",
      code: 'a = [3, 1, 2]\na.sort()\nprint(a)   # [1, 2, 3]'
    },
    {
      title: "Bantuan cepat: sum() dan len()",
      text: "sum() menjumlahkan seluruh angka, len() menghitung jumlah item. Keduanya menghemat penulisan loop.",
      code: 'a = [10, 20, 30]\nprint(sum(a))   # 60\nprint(len(a))   # 3'
    }
  ],
  u6l4: [
    {
      title: "Menelusuri dict",
      text: "Kalau dict di-loop, yang keluar adalah kuncinya. Untuk mengambil kunci dan nilai sekaligus, gunakan items().",
      code: 'siswa = {"nama": "Rina", "umur": 17}\nfor k, v in siswa.items():\n    print(k, v)'
    },
    {
      title: "Mengambil nilai dengan aman",
      text: "get() mengembalikan nilai cadangan bila kunci tidak ditemukan, sehingga program tidak berhenti karena error.",
      code: 'print(siswa.get("alamat", "belum diisi"))'
    },
    {
      title: "Menggabung list",
      text: "Tanda + pada list menggabungkan dua list menjadi satu list baru, bukan menjumlahkan angkanya.",
      code: 'print([1, 2] + [3, 4])   # [1, 2, 3, 4]'
    },
    {
      title: "Menyimpan data bertingkat",
      text: "List dan dict sering dikombinasikan: list berisi banyak dict, sehingga bisa menampung banyak data siswa.",
      code: 'kelas = [{"nama": "Rina"}, {"nama": "Budi"}]'
    }
  ],
  u7l3: [
    {
      title: "Memeriksa jenis karakter",
      text: "isdigit() bernilai True bila semua karakter angka, isalpha() bila semuanya huruf. Berguna untuk memvalidasi masukan.",
      code: 'print("123".isdigit())   # True\nprint("12a".isdigit())   # False'
    },
    {
      title: "Memeriksa awalan atau akhiran",
      text: "startswith() dan endswith() memeriksa potongan di awal atau akhir teks, sering dipakai untuk mengecek jenis file.",
      code: 'print("foto.png".endswith(".png"))   # True'
    },
    {
      title: "Menghitung kemunculan",
      text: "count() menghitung berapa kali sebuah karakter atau potongan teks muncul.",
      code: 'print("banana".count("a"))   # 3'
    },
    {
      title: "Mencari posisi teks",
      text: "find() memberi posisi (indeks) awal potongan teks. Bila tidak ditemukan, hasilnya -1.",
      code: 'print("halo dunia".find("dunia"))   # 5\nprint("halo".find("x"))            # -1'
    }
  ],
  u7l4: [
    {
      title: "Membersihkan masukan pengguna",
      text: "Pengguna sering mengetik spasi berlebih atau huruf besar-kecil sembarangan. Rangkaikan strip(), lower(), dan title() untuk merapikannya.",
      code: 'nama = "  rina  "\nprint(nama.strip().title())   # Rina'
    },
    {
      title: "Memecah teks dengan split()",
      text: "split() memecah satu teks menjadi list berdasarkan pemisah. Tanpa argumen, ia memecah pada spasi.",
      code: 'print("a,b,c".split(","))   # [\'a\', \'b\', \'c\']'
    },
    {
      title: "Menggabung dengan join()",
      text: "join() adalah kebalikan split(): ia menyambung item list menjadi satu teks dengan pemisah tertentu.",
      code: 'print(" ".join(["saya", "belajar"]))   # saya belajar'
    },
    {
      title: "Contoh nyata: memeriksa palindrom",
      text: "Kata palindrom dibaca sama dari depan dan belakang. Dengan slicing mundur [::-1], pemeriksaannya jadi singkat.",
      code: 'kata = "katak"\nprint(kata == kata[::-1])   # True'
    }
  ],
  u8l3: [
    {
      title: "Parameter dengan nilai bawaan",
      text: "Parameter boleh punya nilai default. Bila saat memanggil kamu tidak mengisinya, nilai bawaan yang dipakai.",
      code: 'def salam(nama, sapaan="Halo"):\n    print(sapaan + ", " + nama)'
    },
    {
      title: "Argumen kata kunci",
      text: "Kamu bisa menyebut nama parameternya saat memanggil fungsi. Urutannya jadi bebas dan pemanggilan lebih jelas dibaca.",
      code: 'def luas(p, l):\n    return p * l\n\nprint(luas(l=3, p=5))   # 15'
    },
    {
      title: "Perubahan di dalam fungsi bersifat lokal",
      text: "Mengubah parameter di dalam fungsi tidak mengubah variabel aslinya di luar. Ini membuat fungsi aman dipakai berulang.",
      code: 'def f(x):\n    x = x * 2\n    print(x)\n\nx = 5\nf(x)        # 10\nprint(x)    # tetap 5'
    },
    {
      title: "Hasil fungsi bisa dipakai lagi",
      text: "Nilai hasil fungsi bisa langsung disimpan ke variabel atau dijadikan masukan fungsi lain.",
      code: 'a = ganda(3)   # 6\nb = ganda(a)   # 12'
    }
  ],
  u8l4: [
    {
      title: "Fungsi yang menjawab pertanyaan",
      text: "Fungsi bisa mengembalikan True atau False, sehingga hasilnya bisa langsung dipakai di dalam if.",
      code: 'def cek_genap(n):\n    return n % 2 == 0\n\nif cek_genap(10):\n    print("genap")'
    },
    {
      title: "Menggabungkan default dan kata kunci",
      text: "Nilai default dan argumen kata kunci bisa dipakai bersama, memberi keleluasaan mana yang ingin diubah saat memanggil.",
      code: 'def sapa(nama="teman", tanda="!"):\n    print("Hai " + nama + tanda)\n\nsapa(tanda="??")   # Hai teman??'
    },
    {
      title: "Mengumpulkan hasil di dalam list",
      text: "Fungsi bisa membangun list di dalam dirinya lalu mengembalikannya, pola yang sangat sering dipakai.",
      code: 'def deret(n):\n    hasil = []\n    for i in range(1, n + 1):\n        hasil.append(i)\n    return hasil'
    },
    {
      title: "Menyusun program dari fungsi kecil",
      text: "Program besar lebih mudah dirawat bila dipecah menjadi fungsi-fungsi kecil yang masing-masing mengerjakan satu tugas jelas."
    }
  ]
};

/* ============================================================
   Materi tambahan — digabung ke GUIDES di bawah.
   Tujuannya mengulang konsep dengan sudut pandang berbeda
   supaya benar-benar paham sebelum masuk soal.
   ============================================================ */

const EXTRA_GUIDES = {
  u1l1: [
    {
      title: "Kenapa namanya Python?",
      text: "Nama Python tidak diambil dari ular, melainkan dari grup komedi Monty Python yang disukai pembuatnya. Tidak penting untuk belajar, tapi menarik untuk diketahui."
    },
    {
      title: "Coba ubah sendiri",
      text: "Cara tercepat memahami print adalah mengubah isinya. Ganti teks di dalam kutip, jalankan lagi, lalu perhatikan hasilnya.",
      code: 'print("Saya sedang belajar Python")'
    },
    {
      title: "Kesalahan pertama yang paling umum",
      text: "Lupa menutup tanda kutip atau kurung. Python akan langsung menolak dan menampilkan pesan error, bukan hasil.",
      code: 'print("Halo)    # salah, kutip tidak ditutup'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Satu perintah per baris, print() untuk menampilkan, teks selalu pakai kutip, dan angka ditulis tanpa kutip."
    }
  ],
  u1l2: [
    {
      title: "print() kosong membuat baris baru",
      text: "Kalau dipanggil tanpa isi, print hanya menghasilkan satu baris kosong. Berguna untuk memberi jarak pada keluaran.",
      code: 'print("atas")\nprint()\nprint("bawah")'
    },
    {
      title: "sep dan end bisa digabung",
      text: "Keduanya hanya pengaturan tambahan, jadi boleh dipakai bersamaan dalam satu print.",
      code: 'print("a", "b", sep="/", end=".")\nprint("selesai")'
    },
    {
      title: "Cara membaca nama argumen",
      text: "sep dan end ditulis sebagai nama=isi setelah nilai yang mau dicetak. Selain sep dan end, Python punya pengaturan lain yang akan kamu temui nanti."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Koma memisahkan nilai, sep mengatur pemisah, end mengatur akhir baris, dan tanda # membuat catatan yang tidak dijalankan."
    }
  ],
  u1l3: [
    {
      title: "IndentationError: indentasi tidak rata",
      text: "Python sangat ketat soal menjorok. Baris di dalam blok harus menjorok konsisten. Kalau tidak, muncul error jenis ini.",
      code: 'if True:\n  print("a")\n   print("b")   # IndentationError'
    },
    {
      title: "TypeError: tipe tidak cocok",
      text: "Muncul saat kamu memakai nilai dengan cara yang tidak sesuai tipenya, misalnya menambah teks dengan angka.",
      code: 'print("umur: " + 17)   # TypeError'
    },
    {
      title: "Jangan panik melihat bahasa Inggris",
      text: "Kamu tidak perlu paham seluruh kalimatnya. Cukup cari dua hal: jenis error di baris paling bawah, dan nomor baris yang ditunjuk."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Error adalah petunjuk, bukan hukuman. Baca dari bawah, temukan jenisnya, lalu periksa baris yang ditunjuk."
    }
  ],
  u1l4: [
    {
      title: "Menyusun langkah program",
      text: "Sebelum menulis kode, ucapkan dulu langkahnya: minta nama, minta umur, ubah umur jadi angka, lalu tampilkan sapaan."
    },
    {
      title: "Contoh lengkap",
      text: "Perhatikan bahwa hasil input() perlu diubah dengan int() sebelum dipakai berhitung.",
      code: 'nama = input("Nama: ")\numur = int(input("Umur: "))\nprint(f"Halo {nama}, tahun depan {umur + 1}")'
    },
    {
      title: "Uji dengan data berbeda",
      text: "Program yang baik diuji beberapa kali dengan isian berbeda. Kalau hasilnya aneh, biasanya masalahnya di tipe data."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Pola input, olah, output sudah cukup untuk program berguna. Inilah kerangka yang akan kamu pakai di semua pelajaran berikutnya."
    }
  ],
  u2l1: [
    {
      title: "Menggabungkan dua variabel",
      text: "Variabel bisa dipakai di baris mana pun setelah dibuat, termasuk untuk menghitung variabel lain.",
      code: 'harga = 5000\njumlah = 3\ntotal = harga * jumlah\nprint(total)'
    },
    {
      title: "Isi variabel boleh diganti",
      text: "Nama variabel hanya satu, tetapi isinya bisa berganti berkali-kali selama program berjalan.",
      code: 'skor = 0\nskor = 10\nskor = 25\nprint(skor)   # 25'
    },
    {
      title: "Kesalahan: dipakai sebelum dibuat",
      text: "Python membaca dari atas ke bawah. Memakai nama sebelum baris pembuatannya akan menghasilkan NameError.",
      code: 'print(nama)   # NameError\nnama = "Rina"'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Variabel adalah kotak berlabel, tanda = berarti mengisi, dan nama variabel tidak boleh berawalan angka atau mengandung spasi."
    }
  ],
  u2l2: [
    {
      title: "Casting bisa gagal",
      text: "int() hanya berhasil bila isinya benar-benar angka. Teks seperti halo akan memunculkan ValueError.",
      code: 'int("halo")   # ValueError'
    },
    {
      title: "Nilai yang dianggap benar atau salah",
      text: "bool() mengubah nilai lain menjadi True atau False. Angka 0 dan teks kosong menjadi False, selain itu True.",
      code: 'print(bool(0))      # False\nprint(bool(""))     # False\nprint(bool(7))      # True'
    },
    {
      title: "Hasil hitungan juga bisa diubah",
      text: "Casting bukan hanya untuk teks. Hasil pembagian yang berupa desimal bisa dibulatkan dengan int().",
      code: 'print(int(10 / 3))   # 3'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "int(), float(), dan str() memindahkan nilai antar tipe. Gunakan int() setelah input() bila masukan akan dihitung."
    }
  ],
  u2l3: [
    {
      title: "Menyambung banyak teks",
      text: "Tanda + bisa dirangkai beberapa kali untuk menyambung lebih dari dua teks sekaligus.",
      code: 'print("Halo, " + "nama " + "saya Rina")'
    },
    {
      title: "Teks bisa dikalikan",
      text: "Operator * pada teks mengulang isinya sebanyak angka yang diberikan. Ini sering dipakai untuk membuat garis pemisah.",
      code: 'print("-" * 20)\nprint("ha" * 3)   # hahahaha'
    },
    {
      title: "Memilih cara yang tepat",
      text: "Untuk dua teks sederhana pakai +. Kalau ada angka di dalamnya, f-string hampir selalu paling mudah dibaca."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Teks + teks berarti menyambung, angka + angka berarti menjumlah, dan mencampur keduanya butuh str() atau f-string."
    }
  ],
  u2l4: [
    {
      title: "Urutan baris menentukan hasil",
      text: "Nilai disalin saat baris dijalankan. Karena itu menukar dua variabel butuh trik khusus atau penulisan a, b = b, a.",
      code: 'a = 1\nb = 2\na = b\nb = a\nprint(a, b)   # 2 2, bukan 2 1'
    },
    {
      title: "Nama variabel yang jelas",
      text: "Gunakan nama yang menjelaskan isinya: total_harga lebih mudah dipahami daripada t. Kode dibaca jauh lebih sering daripada ditulis."
    },
    {
      title: "Latihan akumulasi",
      text: "Pola menambah ke nilai lama sangat sering dipakai, misalnya menghitung total belanja bertahap.",
      code: 'total = 0\ntotal += 5000\ntotal += 3000\nprint(total)   # 8000'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "= menyalin nilai, += memperbarui nilai lama, dan penukaran isi variabel bisa dilakukan dalam satu baris."
    }
  ],
  u3l1: [
    {
      title: "Berhitung dengan variabel",
      text: "Semua operator bekerja sama baiknya dengan variabel. Inilah dasar kalkulator yang akan kamu tulis.",
      code: 'a = 12\nb = 4\nprint(a + b, a - b, a * b, a / b)'
    },
    {
      title: "Pembagian selalu desimal",
      text: "Operator / selalu memberi hasil float, misalnya 8 / 2 menghasilkan 4.0. Gunakan // bila ingin bilangan bulat."
    },
    {
      title: "Tidak boleh membagi nol",
      text: "Pembagian dengan nol menghentikan program dengan ZeroDivisionError. Periksa dulu pembaginya bila berasal dari masukan pengguna.",
      code: 'print(10 / 0)   # ZeroDivisionError'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "+ - * / untuk hitungan dasar, // untuk bagi bulat, % untuk sisa, ** untuk pangkat, dan kurung mengubah urutan."
    }
  ],
  u3l2: [
    {
      title: "Hasil perbandingan bisa disimpan",
      text: "Karena hasilnya True atau False, perbandingan bisa dimasukkan ke variabel dan dipakai nanti.",
      code: 'dewasa = 20 >= 18\nprint(dewasa)   # True'
    },
    {
      title: "not membalik kebenaran",
      text: "not True menjadi False, not False menjadi True. Berguna untuk menulis kondisi kebalikan dengan lebih jelas.",
      code: 'print(not (5 > 3))   # False'
    },
    {
      title: "Kurung memperjelas logika",
      text: "Kalau kondisi bercampur and dan or, bungkus bagian yang harus dinilai lebih dulu agar maksudnya jelas.",
      code: 'print((1 > 2 or 3 > 2) and 4 > 3)   # True'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Perbandingan menghasilkan bool, = mengisi sedangkan == membandingkan, dan and/or/not menggabungkan beberapa kondisi."
    }
  ],
  u3l3: [
    {
      title: "Membulatkan setengah bisa mengejutkan",
      text: "Python membulatkan angka tepat di tengah ke bilangan genap terdekat, jadi round(2.5) menghasilkan 2, bukan 3. Ini disengaja agar adil secara statistik."
    },
    {
      title: "Mencari nilai terkecil dan terbesar",
      text: "min() dan max() menerima beberapa nilai sekaligus dan mengembalikan yang paling kecil atau paling besar.",
      code: 'print(min(4, 9, 2))   # 2\nprint(max(4, 9, 2))   # 9'
    },
    {
      title: "Garis bawah pada angka panjang",
      text: "Python mengizinkan garis bawah sebagai pemisah ribuan agar angka mudah dibaca. Nilainya tetap sama.",
      code: 'print(1_000_000)   # 1000000'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "round() membulatkan, int() memotong desimal, abs() membuat positif, dan min()/max() memilih nilai ekstrem."
    }
  ],
  u3l4: [
    {
      title: "Menghitung diskon",
      text: "Persen dihitung dengan membagi seratus, lalu dikalikan harga. Simpan hasilnya di variabel agar bisa ditampilkan berkali-kali.",
      code: 'harga = 20000\ndiskon = harga * 10 / 100\nprint(harga - diskon)   # 18000.0'
    },
    {
      title: "Merapikan tampilan angka",
      text: "Hasil pembagian sering berupa desimal panjang. Gunakan round() saat menampilkan agar enak dibaca.",
      code: 'total = 20000 * 0.9\nprint(round(total))   # 18000'
    },
    {
      title: "Hitung total lebih dari satu barang",
      text: "Jumlahkan beberapa hasil kali dalam satu ekspresi. Kurung membantu memastikan urutan hitungannya.",
      code: 'total = (5000 * 2) + (3000 * 3)\nprint(total)   # 19000'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Program hitung sederhana = simpan nilai, lakukan operasi, tampilkan hasil. Perhatikan tipe hasilnya, bulat atau desimal."
    }
  ],
  u4l1: [
    {
      title: "Kondisi boleh berupa apa saja",
      text: "if tidak hanya menerima perbandingan. Variabel teks, angka, atau hasil fungsi yang bernilai True/False juga bisa dipakai."
    },
    {
      title: "else bersifat opsional",
      text: "Kalau tidak ada yang perlu dilakukan saat kondisi salah, else boleh dihilangkan sama sekali.",
      code: 'if skor > 100:\n    print("hebat")'
    },
    {
      title: "Kesalahan: lupa titik dua",
      text: "Setiap baris if, elif, else, for, dan def harus diakhiri titik dua. Tanpa itu muncul SyntaxError.",
      code: 'if True\n    print("halo")   # SyntaxError'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "if menjalankan blok bila benar, else menangani sisanya, dan indentasi menentukan baris mana yang termasuk di dalam blok."
    }
  ],
  u4l2: [
    {
      title: "if dengan teks",
      text: "Kondisi bisa membandingkan teks, misalnya memeriksa jawaban pengguna. Ingat bahwa huruf besar dan kecil dianggap berbeda.",
      code: 'jawab = "ya"\nif jawab == "ya":\n    print("lanjut")'
    },
    {
      title: "if bersarang yang lebih rapi",
      text: "Bila syarat kedua hanya masuk akal saat syarat pertama benar, if bersarang lebih jelas daripada menggabung semuanya dengan and."
    },
    {
      title: "Nilai kosong dianggap salah",
      text: "Ini membuat penulisan pemeriksaan jadi ringkas: if daftar: sudah berarti selama daftar tidak kosong.",
      code: 'daftar = []\nif not daftar:\n    print("kosong")'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Gabungkan syarat dengan and/or, gunakan if bersarang bila perlu bertingkat, dan manfaatkan nilai truthy agar kode ringkas."
    }
  ],
  u4l3: [
    {
      title: "elif berbeda dengan if terpisah",
      text: "Rangkaian if-elif memilih satu blok saja. Beberapa if terpisah akan diperiksa semuanya, sehingga bisa menjalankan lebih dari satu blok.",
      code: 'x = 5\nif x > 1:\n    print("A")\nif x > 2:\n    print("B")   # kedua blok jalan'
    },
    {
      title: "Rentang nilai dengan and",
      text: "Untuk rentang, gabungkan dua perbandingan. Cara ini lebih jelas daripada menulis kondisi bertumpuk.",
      code: 'nilai = 85\nif 80 <= nilai < 90:\n    print("B")'
    },
    {
      title: "Urutan dari yang paling sempit",
      text: "Periksa kondisi paling khusus lebih dulu. Kalau tidak, kondisi lebar seperti nilai >= 50 akan menelan semua nilai di bawahnya."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "elif memeriksa kemungkinan tambahan, hanya satu blok yang jalan, dan urutan kondisi sangat memengaruhi hasil."
    }
  ],
  u4l4: [
    {
      title: "Memeriksa masukan pengguna",
      text: "Karena input selalu berupa teks, periksa dulu isinya sebelum diubah menjadi angka agar program tidak berhenti karena ValueError.",
      code: 'teks = input("Angka: ")\nif teks.isdigit():\n    print(int(teks) * 2)\nelse:\n    print("bukan angka")'
    },
    {
      title: "Membuat kategori umur",
      text: "Contoh klasik percabangan berantai: anak, remaja, dewasa. Setiap kategori punya batas yang tidak boleh tumpang tindih."
    },
    {
      title: "Hindari kondisi dobel",
      text: "Kalau kondisi pertama gagal, Python otomatis tahu kondisi itu salah. Jadi tidak perlu menulis ulang kebalikannya di elif."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Percabangan dipakai untuk memvalidasi masukan dan memilih jalur program. Susun kondisi dari yang paling khusus ke paling umum."
    }
  ],
  u5l1: [
    {
      title: "Nama variabel loop bebas",
      text: "i, n, atau huruf apa pun boleh dipakai. Pilih nama yang menjelaskan isinya, misalnya buah bila isinya nama buah."
    },
    {
      title: "Jumlah putaran dari masukan",
      text: "range() menerima angka dari variabel. Jadi jumlah pengulangan bisa ditentukan pengguna saat program berjalan.",
      code: 'n = int(input("Berapa kali? "))\nfor i in range(n):\n    print("Halo")'
    },
    {
      title: "Menjumlah deret angka",
      text: "Pola siapkan wadah, tambahkan di dalam loop, tampilkan setelah loop adalah dasar banyak perhitungan.",
      code: 'total = 0\nfor i in range(1, 6):\n    total += i\nprint(total)   # 15'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "for mengulang sejumlah tertentu, range() membuat deret, dan blok loop ditandai dengan indentasi."
    }
  ],
  u5l2: [
    {
      title: "while True dengan break",
      text: "Pola umum untuk menu: ulangi terus, lalu keluar dengan break ketika pengguna memilih keluar.",
      code: 'while True:\n    jawab = input("Lagi? (y/t) ")\n    if jawab == "t":\n        break'
    },
    {
      title: "Jangan lupa mengubah kondisi",
      text: "Kalau kondisi while tidak pernah berubah menjadi False dan tidak ada break, program berjalan selamanya. Ini disebut infinite loop."
    },
    {
      title: "while untuk menghitung mundur",
      text: "while juga cocok untuk hitungan mundur, karena arah perubahannya menurun.",
      code: 'n = 3\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("mulai!")'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "while bergantung pada kondisi, break keluar total, continue melewati satu putaran, dan always pastikan kondisi bisa berhenti."
    }
  ],
  u5l3: [
    {
      title: "Indeks dengan enumerate()",
      text: "Bila butuh nomor urut sekaligus isinya, enumerate() memberi keduanya dalam satu loop.",
      code: 'for i, buah in enumerate(["apel", "jeruk"]):\n    print(i, buah)'
    },
    {
      title: "Mencari nilai terbesar secara manual",
      text: "Ini latihan logika yang bagus: simpan nilai pertama sebagai juara, lalu ganti setiap kali menemukan yang lebih besar.",
      code: 'juara = 0\nfor n in [4, 9, 2]:\n    if n > juara:\n        juara = n\nprint(juara)   # 9'
    },
    {
      title: "Menyaring sambil menghitung",
      text: "Kombinasi loop dan if sangat sering dipakai untuk menghitung berapa banyak data yang memenuhi syarat.",
      code: 'lulus = 0\nfor n in [70, 55, 90]:\n    if n >= 70:\n        lulus += 1\nprint(lulus)   # 2'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "for bisa menelusuri list dan teks, akumulasi butuh wadah di luar loop, dan enumerate() memberi indeks otomatis."
    }
  ],
  u5l4: [
    {
      title: "Mencetak pola bintang",
      text: "Loop bersarang adalah cara klasik membuat pola. Loop luar mengatur baris, loop dalam mengatur isi tiap baris.",
      code: 'for i in range(3):\n    print("*" * (i + 1))'
    },
    {
      title: "Membuat tabel perkalian",
      text: "Satu loop untuk baris, satu loop untuk kolom. Hasilnya tabel lengkap dengan sedikit kode.",
      code: 'for i in range(1, 3):\n    for j in range(1, 3):\n        print(i * j, end=" ")\n    print()'
    },
    {
      title: "Menelusuri data bertingkat",
      text: "Data seperti daftar kelas berisi daftar siswa butuh dua loop: satu untuk kelas, satu untuk siswanya."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Loop bersarang mengalikan jumlah putaran. Pastikan loop dalam selesai penuh sebelum loop luar maju."
    }
  ],
  u6l1: [
    {
      title: "Mengambil potongan list",
      text: "Slicing juga berlaku pada list, dengan aturan sama seperti teks: mulai ikut, selesai tidak ikut.",
      code: 'a = [10, 20, 30, 40]\nprint(a[1:3])   # [20, 30]'
    },
    {
      title: "Memeriksa isi list",
      text: "Operator in memberi tahu apakah sebuah nilai ada di dalam list, tanpa perlu mencari manual dengan loop.",
      code: 'print("apel" in ["apel", "jeruk"])   # True'
    },
    {
      title: "List boleh berisi tipe campur",
      text: "Satu list bisa memuat teks, angka, bahkan list lain. Fleksibel, tetapi pastikan kamu tahu isinya saat mengolahnya."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Indeks mulai dari 0, indeks negatif dari belakang, len() menghitung item, dan slicing mengambil potongan."
    }
  ],
  u6l2: [
    {
      title: "Memilih struktur yang tepat",
      text: "List untuk urutan, dict untuk data berlabel, set untuk keunikan, tuple untuk data tetap. Pilih sesuai kebutuhan."
    },
    {
      title: "Dict di dalam dict",
      text: "Nilai di dalam dict boleh berupa dict lain. Ambil dengan dua kunci berturut-turut.",
      code: 'siswa = {"nama": "Rina", "nilai": {"mtk": 90}}\nprint(siswa["nilai"]["mtk"])   # 90'
    },
    {
      title: "Menghapus isi dict",
      text: "pop() membuang kunci sekaligus mengembalikan nilainya. del juga bisa, tetapi tidak mengembalikan apa pun.",
      code: 'siswa.pop("umur")'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Dict memakai kunci, tuple tidak bisa diubah, set membuang duplikat, dan get() mencegah error kunci hilang."
    }
  ],
  u6l3: [
    {
      title: "Menyisipkan di posisi tertentu",
      text: "insert() menaruh item pada indeks yang diminta, sedangkan extend() menambahkan banyak item sekaligus di akhir.",
      code: 'a = [1, 3]\na.insert(1, 2)\nprint(a)   # [1, 2, 3]'
    },
    {
      title: "Mencari posisi dan jumlah",
      text: "index() memberi posisi sebuah nilai, count() menghitung berapa kali nilai itu muncul.",
      code: 'a = [1, 2, 2, 3]\nprint(a.index(2))   # 1\nprint(a.count(2))   # 2'
    },
    {
      title: "Menyalin list dengan aman",
      text: "Menulis b = a hanya menyalin rujukannya, sehingga perubahan pada a ikut terlihat di b. Gunakan a.copy() untuk salinan terpisah.",
      code: 'a = [1, 2]\nb = a.copy()\na.append(3)\nprint(b)   # [1, 2]'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "append menambah, remove/pop membuang, sort mengurutkan, dan sum/len memberi ringkasan cepat."
    }
  ],
  u6l4: [
    {
      title: "Menjumlah nilai dari list dict",
      text: "Pola umum: loop tiap dict, ambil nilainya dengan kunci, tambahkan ke wadah.",
      code: 'data = [{"n": 10}, {"n": 20}]\ntotal = 0\nfor d in data:\n    total += d["n"]\nprint(total)   # 30'
    },
    {
      title: "Mengubah list menjadi set",
      text: "Cara tercepat membuang duplikat adalah membungkus list dengan set(). Kalau butuh list lagi, bungkus dengan list().",
      code: 'print(set([1, 1, 2, 3]))   # {1, 2, 3}'
    },
    {
      title: "Menggabung dua dict",
      text: "Operator | pada dict menggabungkan keduanya. Bila ada kunci sama, nilai dari dict kanan yang dipakai.",
      code: 'a = {"x": 1}\nb = {"y": 2}\nprint(a | b)   # {x: 1, y: 2}'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Struktur data bisa dikombinasi. Pilih yang paling sesuai, dan akses isinya sesuai tipe: indeks untuk list, kunci untuk dict."
    }
  ],
  u7l1: [
    {
      title: "Slicing aman walau melebihi panjang",
      text: "Berbeda dengan indeks biasa, slicing tidak error bila batasnya terlalu besar. Python hanya mengambil sebisanya.",
      code: 'kata = "abc"\nprint(kata[1:99])   # bc'
    },
    {
      title: "Teks tidak bisa diubah langsung",
      text: "Teks bersifat tetap. Untuk mengubah satu huruf, buat teks baru dari potongan-potongannya.",
      code: 'kata = "halo"\nprint("H" + kata[1:])   # Halo'
    },
    {
      title: "Menggabung potongan teks",
      text: "Karena teks tetap, banyak operasi teks sebenarnya membentuk teks baru. Itu tidak masalah, Python menanganinya dengan cepat."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Indeks mengambil satu karakter, slicing mengambil potongan, langkah negatif membalik teks, dan len() memberi panjangnya."
    }
  ],
  u7l2: [
    {
      title: "Mengatur angka di f-string",
      text: "Tambahkan titik dua dan format di dalam kurung kurawal untuk mengatur jumlah desimal.",
      code: 'nilai = 3.14159\nprint(f"{nilai:.2f}")   # 3.14'
    },
    {
      title: "Kutip berbeda di dalam f-string",
      text: "Kalau teks memakai kutip dua, gunakan kutip satu di dalamnya agar tidak bentrok."
    },
    {
      title: "Merapikan huruf",
      text: "title() membuat huruf awal tiap kata besar, capitalize() hanya huruf pertama kalimat.",
      code: 'print("budi santoso".title())   # Budi Santoso'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "f-string paling nyaman untuk menyisipkan nilai, dan method seperti upper, lower, strip, replace, split, join mengolah teks."
    }
  ],
  u7l3: [
    {
      title: "Memeriksa spasi dan huruf-angka",
      text: "isspace() benar bila isinya hanya spasi, isalnum() benar bila hanya huruf dan angka. Semuanya berguna untuk validasi.",
      code: 'print("   ".isspace())   # True'
    },
    {
      title: "Pencarian tidak peka huruf",
      text: "Ubah dulu teks dan kata kuncinya dengan lower() sebelum memakai in atau find(), supaya hasilnya konsisten.",
      code: 'teks = "Halo Dunia"\nprint("dunia" in teks.lower())   # True'
    },
    {
      title: "Validasi sederhana",
      text: "Cek beberapa syarat berturut-turut: tidak kosong, mengandung @, dan berakhiran titik plus huruf. Cukup untuk latihan."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "isdigit, isalpha, isspace, isalnum memeriksa isi; startswith, endswith, count, find mencari pola di dalam teks."
    }
  ],
  u7l4: [
    {
      title: "Menghitung kata",
      text: "Gabungkan split() dan len(): pecah kalimat menjadi daftar kata, lalu hitung panjangnya.",
      code: 'print(len("saya belajar python".split()))   # 3'
    },
    {
      title: "Membalik urutan kata",
      text: "split() dulu, balik daftarnya dengan slicing mundur, lalu gabungkan kembali dengan join().",
      code: 'kata = "saya belajar".split()\nprint(" ".join(kata[::-1]))   # belajar saya'
    },
    {
      title: "Menyamarkan data",
      text: "Untuk menyembunyikan sebagian teks, ambil beberapa karakter awal lalu ganti sisanya dengan bintang.",
      code: 'no = "081234567890"\nprint(no[:4] + "*" * (len(no) - 4))'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Studi kasus teks selalu berpola: bersihkan, pecah atau potong, olah, lalu gabungkan kembali."
    }
  ],
  u8l1: [
    {
      title: "Fungsi tanpa parameter",
      text: "Fungsi boleh tidak menerima masukan sama sekali. Ia hanya mengerjakan tugas tetap setiap kali dipanggil.",
      code: 'def salam():\n    print("Selamat pagi")\n\nsalam()'
    },
    {
      title: "Panggil sebanyak yang dibutuhkan",
      text: "Satu definisi bisa dipanggil berkali-kali. Di sinilah fungsi menghemat penulisan dibanding menyalin kode."
    },
    {
      title: "Kesalahan: lupa tanda kurung",
      text: "Menulis salam tanpa () tidak menjalankan fungsinya, hanya menyebut objeknya. Tambahkan () untuk memanggil.",
      code: 'salam()   # memanggil\nsalam     # tidak melakukan apa-apa'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "def membuat fungsi, nama() memanggilnya, parameter menerima masukan, dan isi fungsi ditandai dengan indentasi."
    }
  ],
  u8l2: [
    {
      title: "Mengembalikan beberapa nilai",
      text: "return bisa mengembalikan lebih dari satu nilai, yang diterima sebagai tuple.",
      code: 'def minmax(a, b):\n    return min(a, b), max(a, b)\n\nkecil, besar = minmax(4, 9)'
    },
    {
      title: "Fungsi memanggil fungsi lain",
      text: "Fungsi boleh memakai hasil fungsi lain. Ini cara menyusun program dari bagian-bagian kecil yang teruji."
    },
    {
      title: "print bukan return",
      text: "print hanya menampilkan. Tanpa return, fungsi menghasilkan None, sehingga hasilnya tidak bisa dihitung lagi.",
      code: 'def f():\n    print(5)\n\nprint(f() + 1)   # error: None + 1'
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "return mengirim hasil keluar fungsi, nilai default mengisi parameter kosong, dan return langsung menghentikan fungsi."
    }
  ],
  u8l3: [
    {
      title: "Posisional atau kata kunci",
      text: "Argumen posisional bergantung pada urutan, argumen kata kunci menyebut namanya. Keduanya bisa dicampur asal posisional ditulis lebih dulu.",
      code: 'def luas(p, l):\n    return p * l\n\nprint(luas(5, 3))\nprint(luas(p=5, l=3))'
    },
    {
      title: "Parameter default harus di belakang",
      text: "Parameter tanpa nilai default tidak boleh diletakkan setelah parameter yang punya default.",
      code: 'def f(a, b=2):   # benar\n    return a + b'
    },
    {
      title: "Menuliscatatan fungsi",
      text: "Baris teks tepat di bawah def disebut docstring. Gunanya menjelaskan tugas fungsi agar mudah diingat nanti."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Default membuat parameter opsional, kata kunci membuat pemanggilan jelas, dan perubahan di dalam fungsi tidak memengaruhi luar."
    }
  ],
  u8l4: [
    {
      title: "Fungsi untuk validasi",
      text: "Bungkus pemeriksaan dalam fungsi yang mengembalikan True/False. Hasilnya bisa dipakai di banyak tempat tanpa menulis ulang.",
      code: 'def valid(nilai):\n    return 0 <= nilai <= 100'
    },
    {
      title: "Fungsi menghitung rata-rata",
      text: "Pola yang sering dipakai: terima list, jumlahkan, bagi dengan panjangnya. Perhatikan kemungkinan list kosong.",
      code: 'def rata(a):\n    return sum(a) / len(a)\n\nprint(rata([70, 80]))   # 75.0'
    },
    {
      title: "Menyusun alur dari fungsi",
      text: "Program akhir biasanya berupa beberapa pemanggilan fungsi berurutan: ambil data, olah, tampilkan."
    },
    {
      title: "Ringkasan pelajaran ini",
      text: "Fungsi kecil yang jelas lebih mudah diuji dan dipakai ulang. Setiap fungsi sebaiknya mengerjakan satu tugas saja."
    }
  ]
};

Object.keys(EXTRA_GUIDES).forEach(function (id) {
  GUIDES[id] = (GUIDES[id] || []).concat(EXTRA_GUIDES[id]);
});

/* ============================================================
   EXTRA_QUESTIONS — 2 soal seru tambahan per pelajaran
   (1 soal benar/salah + 1 soal jodohkan pasangan)
   Digabung otomatis ke questions di UNITS.
   ============================================================ */

const EXTRA_QUESTIONS = {
  u1l1: [
    {
      type: "truefalse",
      prompt: 'Perintah print("Halo") akan menampilkan tulisan Halo ke layar.',
      answer: true,
      explain: "Betul! print() menampilkan isi di dalam tanda kutip, tanpa tanda kutipnya."
    },
    {
      type: "match",
      prompt: "Jodohkan perintah dengan hasilnya",
      pairs: [
        { left: 'print("Hi")', right: "Hi" },
        { left: "print(3)", right: "3" },
        { left: 'print("3")', right: "3 (teks)" }
      ],
      explain: "Angka langsung dicetak apa adanya; teks perlu tanda kutip."
    }
  ],
  u1l2: [
    {
      type: "truefalse",
      prompt: 'Kode print("a", "b") menghasilkan output ab tanpa spasi.',
      answer: false,
      explain: "Salah! print() otomatis menambahkan spasi, hasilnya a b."
    },
    {
      type: "match",
      prompt: "Jodohkan kode dengan outputnya",
      pairs: [
        { left: 'print(1, 2)', right: "1 2" },
        { left: 'print("1", "2", sep="")', right: "12" },
        { left: 'print("x", end="!")', right: "x!" }
      ],
      explain: "sep mengatur pemisah antar nilai, end mengatur akhir cetakan."
    }
  ],
  u1l3: [
    {
      type: "truefalse",
      prompt: 'Kode print("Halo)) akan berhasil dijalankan tanpa error.',
      answer: false,
      explain: "Salah! Kutip tidak ditutup menyebabkan SyntaxError."
    },
    {
      type: "match",
      prompt: "Jodohkan kesalahan dengan nama errornya",
      pairs: [
        { left: "Kurung tidak ditutup", right: "SyntaxError" },
        { left: "Nama variabel tidak dikenal", right: "NameError" },
        { left: "Teks dijumlahkan dengan angka", right: "TypeError" }
      ],
      explain: "Membaca nama error membantu menemukan penyebabnya dengan cepat."
    }
  ],
  u1l4: [
    {
      type: "truefalse",
      prompt: "Hasil dari input() selalu berupa teks (string), walaupun pengguna mengetik angka.",
      answer: true,
      explain: "Betul! Gunakan int() atau float() bila ingin mengubahnya menjadi angka."
    },
    {
      type: "match",
      prompt: "Jodohkan fungsi dengan tugasnya",
      pairs: [
        { left: "input()", right: "Menerima ketikan pengguna" },
        { left: "print()", right: "Menampilkan output" },
        { left: "int()", right: "Mengubah teks jadi bilangan bulat" }
      ],
      explain: "Ketiga fungsi ini adalah bahan dasar program interaktif."
    }
  ],
  u2l1: [
    {
      type: "truefalse",
      prompt: 'Kode umur = 17 menyimpan angka 17 ke dalam variabel bernama umur.',
      answer: true,
      explain: "Betul! Tanda = dipakai untuk mengisi nilai ke variabel."
    },
    {
      type: "match",
      prompt: "Jodohkan tipe data dengan contohnya",
      pairs: [
        { left: "int", right: "17" },
        { left: "float", right: "3.14" },
        { left: "str", right: '"Halo"' }
      ],
      explain: "int bilangan bulat, float desimal, str teks, dan bool hanya True/False."
    }
  ],
  u2l2: [
    {
      type: "truefalse",
      prompt: 'Kode int("5") mengubah teks "5" menjadi angka 5.',
      answer: true,
      explain: "Betul! Itulah gunanya casting dengan int()."
    },
    {
      type: "match",
      prompt: "Jodohkan hasil castingnya",
      pairs: [
        { left: 'int("7")', right: "7" },
        { left: 'str(7)', right: '"7"' },
        { left: "float(7)", right: "7.0" }
      ],
      explain: "str() mengubah jadi teks, float() menambah bagian desimal."
    }
  ],
  u2l3: [
    {
      type: "truefalse",
      prompt: 'Kode "5" + 3 berhasil dijalankan dan menghasilkan 8.',
      answer: false,
      explain: "Salah! Teks tidak bisa dijumlahkan dengan angka — muncul TypeError. Gunakan int(\"5\") + 3."
    },
    {
      type: "match",
      prompt: "Jodohkan kode dengan hasilnya",
      pairs: [
        { left: '"a" + "b"', right: '"ab"' },
        { left: '"ha" * 3', right: '"hahaha"' },
        { left: "str(2) + str(2)", right: '"22"' }
      ],
      explain: "Tanda + menyambung teks, tanda * mengulang teks."
    }
  ],
  u2l4: [
    {
      type: "truefalse",
      prompt: "Variabel boleh isinya diganti kapan saja, misalnya x = 1 lalu x = x + 1.",
      answer: true,
      explain: "Betul! Nilai lama ditimpa oleh nilai baru, x menjadi 2."
    },
    {
      type: "match",
      prompt: "Jodohkan kode dengan nilai akhirnya",
      pairs: [
        { left: "x = 5; x = x + 5", right: "10" },
        { left: "y = 2; y = y * 3", right: "6" },
        { left: "z = 10; z = z - 1", right: "9" }
      ],
      explain: "Eksekusi program berjalan dari atas ke bawah, baris demi baris."
    }
  ],
  u3l1: [
    {
      type: "truefalse",
      prompt: "Hasil dari 7 // 2 adalah 3.5.",
      answer: false,
      explain: "Salah! // adalah pembagian bulat, hasilnya 3. Pembagian biasa / baru menghasilkan 3.5."
    },
    {
      type: "match",
      prompt: "Jodohkan operator dengan hasilnya",
      pairs: [
        { left: "7 // 2", right: "3" },
        { left: "7 % 2", right: "1" },
        { left: "7 / 2", right: "3.5" }
      ],
      explain: "// membulatkan ke bawah, % mengambil sisa, / membagi biasa."
    }
  ],
  u3l2: [
    {
      type: "truefalse",
      prompt: "Kode 5 > 3 menghasilkan nilai True.",
      answer: true,
      explain: "Betul! Perbandingan menghasilkan bool, yaitu True atau False."
    },
    {
      type: "match",
      prompt: "Jodohkan perbandingan dengan hasilnya",
      pairs: [
        { left: "5 > 3", right: "True" },
        { left: "5 == 3", right: "False" },
        { left: "5 != 3", right: "True" }
      ],
      explain: "== membandingkan kesamaan, != membandingkan ketidaksamaan."
    }
  ],
  u3l3: [
    {
      type: "truefalse",
      prompt: "Kode round(3.7) menghasilkan 4.",
      answer: true,
      explain: "Betul! round() membulatkan ke bilangan bulat terdekat."
    },
    {
      type: "match",
      prompt: "Jodohkan fungsi angka dengan hasilnya",
      pairs: [
        { left: "round(2.6)", right: "3" },
        { left: "abs(-5)", right: "5" },
        { left: "int(4.9)", right: "4" }
      ],
      explain: "int() memotong desimal (bukan membulatkan), abs() menghilangkan tanda minus."
    }
  ],
  u3l4: [
    {
      type: "truefalse",
      prompt: 'Kode "Total: " + str(10) menghasilkan teks "Total: 10".',
      answer: true,
      explain: "Betul! str() mengubah angka jadi teks agar bisa disambung."
    },
    {
      type: "match",
      prompt: "Jodohkan program mini dengan hasilnya",
      pairs: [
        { left: "2 + 3 * 2", right: "8" },
        { left: "(2 + 3) * 2", right: "10" },
        { left: "10 - 2 - 3", right: "5" }
      ],
      explain: "Perkalian dikerjakan sebelum penjumlahan, kecuali ada tanda kurung."
    }
  ],
  u4l1: [
    {
      type: "truefalse",
      prompt: "Blok kode di dalam if diberi indentasi (menjorok) agar Python tahu batasnya.",
      answer: true,
      explain: "Betul! Indentasi (biasanya 4 spasi) adalah bagian wajib dari struktur if."
    },
    {
      type: "match",
      prompt: "Jodohkan kondisi dengan hasil cetakan",
      pairs: [
        { left: "if True:", right: "blok if dijalankan" },
        { left: "if False:", right: "blok if dilewati" },
        { left: "else:", right: "jalan saat kondisi salah" }
      ],
      explain: "else tidak punya kondisi sendiri, ia menangkap sisa kasus."
    }
  ],
  u4l2: [
    {
      type: "truefalse",
      prompt: "Kode if umur >= 13 and umur <= 17 hanya jalan bila umur di antara 13 sampai 17.",
      answer: true,
      explain: "Betul! and mengharuskan kedua kondisi bernilai True."
    },
    {
      type: "match",
      prompt: "Jodohkan operator logika dengan artinya",
      pairs: [
        { left: "and", right: "keduanya harus benar" },
        { left: "or", right: "salah satu saja cukup" },
        { left: "not", right: "membalik nilai" }
      ],
      explain: "not True menjadi False, not False menjadi True."
    }
  ],
  u4l3: [
    {
      type: "truefalse",
      prompt: "Dalam satu rantai if-elif-else, hanya satu blok yang dijalankan.",
      answer: true,
      explain: "Betul! Python berhenti di kondisi pertama yang benar dan melewati sisanya."
    },
    {
      type: "match",
      prompt: "Jodohkan nilai dengan cabang yang jalan",
      pairs: [
        { left: "nilai = 95", right: "cabang if pertama" },
        { left: "nilai = 80", right: "cabang elif" },
        { left: "nilai = 40", right: "cabang else" }
      ],
      explain: "Urutan penulisan kondisi menentukan cabang mana yang menang."
    }
  ],
  u4l4: [
    {
      type: "truefalse",
      prompt: "Lupa menulis titik dua (:) setelah if akan menyebabkan SyntaxError.",
      answer: true,
      explain: "Betul! Titik dua wajib di akhir baris if, elif, dan else."
    },
    {
      type: "match",
      prompt: "Jodohkan kasus dengan struktur yang tepat",
      pairs: [
        { left: "Cek satu kondisi saja", right: "if" },
        { left: "Banyak kondisi berurutan", right: "elif" },
        { left: "Tangkap semua sisa kasus", right: "else" }
      ],
      explain: "Kombinasi ketiganya membuat program bisa mengambil keputusan."
    }
  ],
  u5l1: [
    {
      type: "truefalse",
      prompt: "Kode for i in range(3) membuat perulangan sebanyak 3 kali.",
      answer: true,
      explain: "Betul! range(3) menghasilkan 0, 1, 2 — total tiga angka."
    },
    {
      type: "match",
      prompt: "Jodohkan range dengan angka yang dihasilkan",
      pairs: [
        { left: "range(3)", right: "0, 1, 2" },
        { left: "range(1, 4)", right: "1, 2, 3" },
        { left: "range(0, 10, 5)", right: "0, 5" }
      ],
      explain: "range(mulai, berhenti, langkah) — berhenti tidak ikut dihasilkan."
    }
  ],
  u5l2: [
    {
      type: "truefalse",
      prompt: "Perintah break menghentikan perulangan sepenuhnya.",
      answer: true,
      explain: "Betul! Sementara continue hanya melewati satu putaran, break menghentikan semuanya."
    },
    {
      type: "match",
      prompt: "Jodohkan perintah dengan efeknya",
      pairs: [
        { left: "break", right: "hentikan loop" },
        { left: "continue", right: "lompat ke putaran berikutnya" },
        { left: "while", right: "ulangi selama kondisi benar" }
      ],
      explain: "Kombinasi while + break sering dipakai untuk menu berulang."
    }
  ],
  u5l3: [
    {
      type: "truefalse",
      prompt: 'Kode for huruf in "abc" mengulang 3 kali dengan huruf bernilai a, lalu b, lalu c.',
      answer: true,
      explain: "Betul! for bisa mengulang isi teks huruf demi huruf."
    },
    {
      type: "match",
      prompt: "Jodohkan perulangan dengan jumlah putarannya",
      pairs: [
        { left: 'for x in "hai"', right: "3 kali" },
        { left: "for x in [1, 2, 3, 4]", right: "4 kali" },
        { left: "for x in range(2)", right: "2 kali" }
      ],
      explain: "for mengulang sebanyak jumlah isi yang dilaluinya."
    }
  ],
  u5l4: [
    {
      type: "truefalse",
      prompt: "Variabel total = total + x di dalam loop bisa dipakai untuk menjumlahkan semua nilai.",
      answer: true,
      explain: "Betul! Pola akumulasi seperti ini disebut accumulator."
    },
    {
      type: "match",
      prompt: "Jodohkan pola loop dengan kegunaannya",
      pairs: [
        { left: "total += x", right: "menjumlahkan" },
        { left: "hitung += 1", right: "menghitung banyaknya" },
        { left: "terbesar = max(terbesar, x)", right: "mencari nilai terbesar" }
      ],
      explain: "Ini tiga pola akumulasi yang paling sering muncul dalam soal pemrograman."
    }
  ],
  u6l1: [
    {
      type: "truefalse",
      prompt: "Dalam buah = [\"apel\", \"mangga\"], indeks buah[0] adalah \"apel\".",
      answer: true,
      explain: "Betul! Indeks list dimulai dari 0."
    },
    {
      type: "match",
      prompt: "Jodohkan indeks dengan nilainya",
      pairs: [
        { left: "angka = [10, 20, 30], angka[0]", right: "10" },
        { left: "angka[1]", right: "20" },
        { left: "angka[-1]", right: "30" }
      ],
      explain: "Indeks negatif menghitung dari belakang, -1 adalah elemen terakhir."
    }
  ],
  u6l2: [
    {
      type: "truefalse",
      prompt: "Dictionary menyimpan data dalam bentuk pasangan kunci dan nilai.",
      answer: true,
      explain: "Betul! Contoh: nilai = {\"Budi\": 90}, lalu ambil dengan nilai[\"Budi\"]."
    },
    {
      type: "match",
      prompt: "Jodohkan struktur data dengan ciri khasnya",
      pairs: [
        { left: "list", right: "berurutan, bisa diubah" },
        { left: "tuple", right: "berurutan, tidak bisa diubah" },
        { left: "set", right: "tidak berurutan, tanpa duplikat" }
      ],
      explain: "Dict menyimpan pasangan kunci-nilai, sisanya punya ciri masing-masing."
    }
  ],
  u6l3: [
    {
      type: "truefalse",
      prompt: "Kode angka.append(5) menambahkan angka 5 ke akhir list.",
      answer: true,
      explain: "Betul! append() selalu menambah di posisi paling akhir."
    },
    {
      type: "match",
      prompt: "Jodohkan method list dengan tugasnya",
      pairs: [
        { left: "append()", right: "tambah ke akhir" },
        { left: "pop()", right: "ambil & hapus elemen" },
        { left: "sort()", right: "urutkan list" }
      ],
      explain: "Method dipanggil dengan tanda titik setelah nama variabel list."
    }
  ],
  u6l4: [
    {
      type: "truefalse",
      prompt: "Kode len([1, 2, 3]) menghasilkan 3.",
      answer: true,
      explain: "Betul! len() menghitung banyaknya elemen."
    },
    {
      type: "match",
      prompt: "Jodohkan kode dengan hasilnya",
      pairs: [
        { left: "len([1, 2, 3])", right: "3" },
        { left: "sum([1, 2, 3])", right: "6" },
        { left: "max([1, 5, 3])", right: "5" }
      ],
      explain: "len menghitung, sum menjumlah, max mencari terbesar."
    }
  ],
  u7l1: [
    {
      type: "truefalse",
      prompt: 'Kode "Python"[0] menghasilkan "P".',
      answer: true,
      explain: "Betul! Sama seperti list, indeks teks dimulai dari 0."
    },
    {
      type: "match",
      prompt: "Jodohkan slicing dengan hasilnya",
      pairs: [
        { left: '"Python"[0:2]', right: '"Py"' },
        { left: '"Python"[2:]', right: '"thon"' },
        { left: '"Python"[-1]', right: '"n"' }
      ],
      explain: "Slicing [mulai:berhenti] — huruf di posisi berhenti tidak ikut."
    }
  ],
  u7l2: [
    {
      type: "truefalse",
      prompt: 'Kode f"Halo {nama}" memasukkan isi variabel nama ke dalam teks.',
      answer: true,
      explain: "Betul! Huruf f di depan kutip mengaktifkan f-string."
    },
    {
      type: "match",
      prompt: "Jodohkan method string dengan tugasnya",
      pairs: [
        { left: "upper()", right: "SEMUA HURUF BESAR" },
        { left: "lower()", right: "semua huruf kecil" },
        { left: "strip()", right: "buang spasi di ujung" }
      ],
      explain: "Method string mengembalikan teks baru, teks lama tidak berubah."
    }
  ],
  u7l3: [
    {
      type: "truefalse",
      prompt: 'Kode "abc".isdigit() menghasilkan True.',
      answer: false,
      explain: "Salah! isdigit() bernilai True hanya bila seluruh isi teks adalah angka."
    },
    {
      type: "match",
      prompt: "Jodohkan pemeriksaan dengan hasilnya",
      pairs: [
        { left: '"123".isdigit()', right: "True" },
        { left: '"Halo".startswith("H")', right: "True" },
        { left: '"Halo".endswith("x")', right: "False" }
      ],
      explain: "Method is..., startswith, dan endswith menghasilkan bool."
    }
  ],
  u7l4: [
    {
      type: "truefalse",
      prompt: 'Kode "a,b,c".split(",") menghasilkan list ["a", "b", "c"].',
      answer: true,
      explain: "Betul! split() memecah teks berdasarkan pemisah yang diberikan."
    },
    {
      type: "match",
      prompt: "Jodohkan kode dengan hasilnya",
      pairs: [
        { left: '"a-b".split("-")', right: '["a", "b"]' },
        { left: '"-".join(["x", "y"])', right: '"x-y"' },
        { left: '"Halo".count("l")', right: "2" }
      ],
      explain: "split memecah teks, join menyambung kembali, count menghitung kemunculan."
    }
  ],
  u8l1: [
    {
      type: "truefalse",
      prompt: "Fungsi dibuat dengan kata kunci def.",
      answer: true,
      explain: "Betul! def nama_fungsi(): lalu isi fungsinya ditulis menjorok ke dalam."
    },
    {
      type: "match",
      prompt: "Jodohkan bagian fungsi dengan namanya",
      pairs: [
        { left: "def sapa():", right: "mendefinisikan fungsi" },
        { left: "sapa()", right: "memanggil fungsi" },
        { left: "return", right: "mengembalikan hasil" }
      ],
      explain: "Fungsi hanya jalan bila dipanggil dengan tanda kurung."
    }
  ],
  u8l2: [
    {
      type: "truefalse",
      prompt: "Fungsi tanpa return akan mengembalikan nilai None.",
      answer: true,
      explain: "Betul! Python otomatis memberi None bila tidak ada return."
    },
    {
      type: "match",
      prompt: "Jodohkan kode dengan hasilnya",
      pairs: [
        { left: "def f(): return 5", right: "f() = 5" },
        { left: "def f(x=10): return x", right: "f() = 10" },
        { left: "def f(): pass", right: "f() = None" }
      ],
      explain: "Parameter default dipakai bila argumen tidak diberikan."
    }
  ],
  u8l3: [
    {
      type: "truefalse",
      prompt: 'Pemanggilan sapa(nama="Budi") disebut argumen kata kunci.',
      answer: true,
      explain: "Betul! Menyebut nama parameternya langsung membuat urutan tidak penting."
    },
    {
      type: "match",
      prompt: "Jodohkan istilah dengan artinya",
      pairs: [
        { left: "parameter", right: "nama variabel di def" },
        { left: "argumen", right: "nilai yang dikirim saat memanggil" },
        { left: "*args", right: "menerima banyak argumen" }
      ],
      explain: "Parameter ada di definisi, argumen ada di pemanggilan."
    }
  ],
  u8l4: [
    {
      type: "truefalse",
      prompt: "Satu fungsi yang baik sebaiknya mengerjakan satu tugas saja.",
      answer: true,
      explain: "Betul! Prinsip ini membuat fungsi mudah diuji dan dipakai ulang."
    },
    {
      type: "match",
      prompt: "Jodohkan fungsi studi kasus dengan tugasnya",
      pairs: [
        { left: "def hitung_total(...)", right: "menjumlahkan nilai" },
        { left: "def cek_umur(...)", right: "memeriksa syarat usia" },
        { left: "def format_rupiah(...)", right: "mengubah angka jadi teks uang" }
      ],
      explain: "Nama fungsi yang jelas membuat program mudah dibaca orang lain."
    }
  ]
};

Object.keys(EXTRA_QUESTIONS).forEach(function (id) {
  UNITS.forEach(function (unit) {
    unit.lessons.forEach(function (lesson) {
      if (lesson.id === id) {
        lesson.questions = lesson.questions.concat(EXTRA_QUESTIONS[id]);
      }
    });
  });
});

/* ============================================================
   MORE_QUESTIONS — 3 soal unik tambahan per pelajaran
   (memastikan setiap pelajaran punya kelima tipe soal:
   choice, input, order, truefalse, match)
   ============================================================ */

const MORE_QUESTIONS = {
  u1l1: [
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'print("2" + "2")',
      placeholder: "tulis outputnya",
      answers: ["22", '"22"'],
      explain: "Kedua nilai adalah teks, jadi + menyambungnya: 22. Bandingkan dengan print(2 + 2) yang menghasilkan 4."
    },
    {
      type: "truefalse",
      prompt: "Python hanya bisa dijalankan di sistem operasi Windows.",
      answer: false,
      explain: "Salah! Python bisa jalan di Windows, macOS, dan Linux — bahkan di microcontroller seperti MicroPython."
    },
    {
      type: "order",
      prompt: "Susun kode yang mencetak angka 2026",
      tokens: ["print", "(", "2026", ")"],
      answer: ["print", "(", "2026", ")"],
      explain: "Angka tidak perlu tanda kutip: print(2026)."
    }
  ],
  u1l2: [
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'print("a", "b", sep="")',
      placeholder: "tulis outputnya",
      answers: ["ab", '"ab"'],
      explain: "sep=\"\" berarti tanpa pemisah, jadi a dan b menempel: ab."
    },
    {
      type: "order",
      prompt: 'Susun kode untuk mencetak: Saya suka Python',
      tokens: ["print", "(", '"Saya suka Python"', ")"],
      answer: ["print", "(", '"Saya suka Python"', ")"],
      explain: "Kalimat dengan spasi tetap ditulis di dalam satu tanda kutip."
    },
    {
      type: "match",
      prompt: "Jodohkan kode dengan outputnya",
      pairs: [
        { left: 'print("A", "B")', right: "A B" },
        { left: 'print("A", "B", sep="*")', right: "A*B" },
        { left: 'print("A", end="#")', right: "A#" }
      ],
      explain: "sec dan end adalah dua parameter print() yang paling sering dipakai."
    }
  ],
  u1l3: [
    {
      type: "choice",
      prompt: "Kamu menulis Print(\"Halo\") dengan P besar. Apa yang terjadi?",
      options: [
        "NameError, karena Python membedakan huruf besar/kecil",
        "Berhasil, karena Print sama dengan print",
        "Berhasil, tapi output kosong",
        "TypeError"
      ],
      answer: 0,
      explain: "Python sensitif huruf besar/kecil. Fungsinya adalah print dengan huruf kecil semua."
    },
    {
      type: "input",
      prompt: "Kode berikut error. Kata apa yang muncul di nama errornya? print(nma)",
      placeholder: "contoh: SyntaxError",
      answers: ["NameError", "nameerror"],
      explain: "nma salah tulis (seharusnya nama) dan tidak dikenal — muncul NameError."
    },
    {
      type: "truefalse",
      prompt: "Membaca pesan error dari baris paling bawah adalah cara cepat menemukan penyebabnya.",
      answer: true,
      explain: "Betul! Baris terakhir berisi nama error dan penjelasan singkatnya."
    }
  ],
  u1l4: [
    {
      type: "choice",
      prompt: "Apa yang terjadi bila kode berikut dijalankan?",
      code: 'nama = input("Siapa? ")\nprint("Hai", nama)',
      options: [
        "Program berhenti sebentar menunggu kita mengetik",
        "Langsung error",
        "Mencetak: Hai nama",
        "Tidak mencetak apa-apa"
      ],
      answer: 0,
      explain: "input() selalu menunggu ketikan pengguna sebelum program lanjut."
    },
    {
      type: "input",
      prompt: "Bila pengguna mengetik 4, apa output kode ini?",
      code: 'umur = input()\nprint(umur * 2)',
      placeholder: "tulis outputnya",
      answers: ["44", '"44"'],
      explain: "Umur adalah teks '4'. Teks dikali 2 artinya diulang dua kali: 44."
    },
    {
      type: "truefalse",
      prompt: "Urutan baris program tidak berpengaruh pada hasil akhirnya.",
      answer: false,
      explain: "Salah! Python menjalankan baris demi baris dari atas ke bawah."
    }
  ],
  u2l1: [
    {
      type: "choice",
      prompt: "Nama variabel manakah yang TIDAK sah di Python?",
      options: ["2nilai", "nilai2", "_nilai", "nilai_saya"],
      answer: 0,
      explain: "Nama variabel tidak boleh diawali angka. 2nilai error; nilai2 sah."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "x = 8\ny = x\nx = 3\nprint(y)",
      placeholder: "tulis outputnya",
      answers: ["8"],
      explain: "y menyalin nilai x saat itu (8). Mengganti x setelahnya tidak mengubah y."
    },
    {
      type: "order",
      prompt: "Susun dua baris yang mencetak isi variabel hobi",
      tokens: ["hobi = 'membaca'", "print", "(", "hobi", ")"],
      answer: ["hobi = 'membaca'", "print", "(", "hobi", ")"],
      explain: "Buat variabel dulu di atas, baru cetak di bawah."
    }
  ],
  u2l2: [
    {
      type: "choice",
      prompt: "Kode manakah yang TIDAK error?",
      options: ['int("12")', 'int("dua belas")', 'int("12.5")', "int()"],
      answer: 0,
      explain: 'int("12") sah. "dua belas" bukan angka, "12.5" mengandung titik (pakai float), dan int() tanpa isi menghasilkan 0 saja di beberapa konteks.'
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'harga = "10"\nprint(int(harga) + 5)',
      placeholder: "tulis outputnya",
      answers: ["15"],
      explain: "Teks '10' diubah jadi angka 10, lalu ditambah 5 menjadi 15."
    },
    {
      type: "truefalse",
      prompt: "Kode str(3.14) mengubah angka desimal menjadi teks.",
      answer: true,
      explain: "Betul! str() bisa mengubah tipe apa pun menjadi teks."
    }
  ],
  u2l3: [
    {
      type: "choice",
      prompt: "Cara paling rapi menampilkan teks dan angka bersama adalah...",
      options: ['f"Halo {nama}"', '"Halo " + nama', '"Halo", nama', 'print(Halo nama)'],
      answer: 0,
      explain: "f-string otomatis mengubah angka menjadi teks, jadi bebas dari TypeError."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'print("na" * 2 + "s")',
      placeholder: "tulis outputnya",
      answers: ["nanas", '"nanas"'],
      explain: '"na" diulang 2 kali menjadi "nana", lalu disambung "s" menjadi "nanas".'
    },
    {
      type: "order",
      prompt: "Susun kode yang mencetak umur dari variabel",
      tokens: ["umur = 16", "print", "(", '"Umur:",', "umur", ")"],
      answer: ["umur = 16", "print", "(", '"Umur:",', "umur", ")"],
      explain: "print() bisa menerima beberapa nilai sekaligus, dipisah koma."
    }
  ],
  u2l4: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "a, b = 1, 2\na, b = b, a\nprint(a, b)",
      options: ["2 1", "1 2", "2 2", "1 1"],
      answer: 0,
      explain: "Python bisa menukar isi dua variabel dalam satu baris: a, b = b, a."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "sisa = 100\nsisa = sisa - 30\nsisa = sisa - 20\nprint(sisa)",
      placeholder: "tulis outputnya",
      answers: ["50"],
      explain: "100 dikurangi 30 menjadi 70, lalu dikurangi 20 menjadi 50."
    },
    {
      type: "truefalse",
      prompt: "Menggabungkan beberapa konsep (variabel, casting, teks) dalam satu program disebut program mini atau program gabungan.",
      answer: true,
      explain: "Betul! Latihan gabungan menyiapkan kamu menulis program sungguhan."
    }
  ],
  u3l1: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "print(10 % 3)",
      options: ["1", "3", "3.33", "0"],
      answer: 0,
      explain: "10 dibagi 3 = 3 sisa 1. Operator % mengambil sisanya: 1."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "print(2 ** 3)",
      placeholder: "tulis outputnya",
      answers: ["8"],
      explain: "Tanda ** artinya pangkat: 2 pangkat 3 = 8."
    },
    {
      type: "truefalse",
      prompt: "Hasil dari 5 + 5 * 2 adalah 20.",
      answer: false,
      explain: "Salah! Perkalian dikerjakan dulu: 5 + 10 = 15."
    }
  ],
  u3l2: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "print(10 >= 10)",
      options: ["True", "False", "Error", "10"],
      answer: 0,
      explain: ">= berarti lebih besar ATAU sama dengan. 10 sama dengan 10, jadi True."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "print(not (3 > 5))",
      placeholder: "tulis outputnya",
      answers: ["True"],
      explain: "3 > 5 bernilai False, lalu not membaliknya menjadi True."
    },
    {
      type: "order",
      prompt: "Susun kode yang mencetak hasil perbandingan",
      tokens: ["nilai", "=", "7", "print", "(", "nilai", ">", "5", ")"],
      answer: ["nilai", "=", "7", "print", "(", "nilai", ">", "5", ")"],
      explain: "Perbandingan bisa langsung dicetak: print(nilai > 5) menghasilkan True."
    }
  ],
  u3l3: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "print(round(2.5))",
      options: ["2", "3", "2.5", "Error"],
      answer: 0,
      explain: "Python memakai banker's rounding: 2.5 dibulatkan ke angka genap terdekat, yaitu 2."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "print(min(4, 9, 2))",
      placeholder: "tulis outputnya",
      answers: ["2"],
      explain: "min() mencari nilai terkecil dari beberapa angka: 2."
    },
    {
      type: "match",
      prompt: "Jodohkan fungsi dengan hasilnya",
      pairs: [
        { left: "round(3.14159, 2)", right: "3.14" },
        { left: "min(8, 3, 6)", right: "3" },
        { left: "pow(3, 2)", right: "9" }
      ],
      explain: "round bisa menerima jumlah desimal, min mencari terkecil, pow menghitung pangkat."
    }
  ],
  u3l4: [
    {
      type: "choice",
      prompt: "Program menghitung luas: panjang = 5, lebar = 4. Ekspresi yang tepat adalah...",
      options: ["luas = panjang * lebar", "luas = panjang + lebar", "luas = panjang(lebar)", "luas = panjang ** lebar"],
      answer: 0,
      explain: "Luas persegi panjang = panjang × lebar = 20."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "harga = 3\njumlah = 4\ntotal = harga * jumlah\nprint(total)",
      placeholder: "tulis outputnya",
      answers: ["12"],
      explain: "3 dikali 4 sama dengan 12 — pola dasar program kasir."
    },
    {
      type: "truefalse",
      prompt: "Menyimpan hasil hitungan ke variabel lalu mencetaknya lebih mudah dibaca daripada menghitung langsung di dalam print().",
      answer: true,
      explain: "Betul! Variabel memberi nama pada hasil, membuat kode lebih jelas."
    }
  ],
  u4l1: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "x = 0\nif x:\n    print(\"Aktif\")\nelse:\n    print(\"Tidak aktif\")",
      options: ["Tidak aktif", "Aktif", "Error", "0"],
      answer: 0,
      explain: "Angka 0 dianggap False (falsy), jadi blok else yang dijalankan."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "suhu = 30\nif suhu > 28:\n    print(\"Panas\")\nprint(\"Selesai\")",
      placeholder: "tulis outputnya",
      answers: ["Panas Selesai", '"Panas\\nSelesai"', "Panas\\nSelesai"],
      explain: "Blok if jalan (30 > 28), lalu baris print(\"Selesai\") tetap jalan karena berada di luar if."
    },
    {
      type: "truefalse",
      prompt: "Indentasi yang tidak konsisten (misalnya 2 spasi lalu 4 spasi) bisa menyebabkan error.",
      answer: true,
      explain: "Betul! Python memakai indentasi untuk menentukan blok, jadi harus konsisten."
    }
  ],
  u4l2: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "hujan = True\nif hujan or ding:\n    print(\"Bawa payung\")",
      options: ["Error", "Bawa payung", "Tidak mencetak apa-apa", "Bawa payung sebagian"],
      answer: 0,
      explain: "Variabel ding tidak pernah dibuat, jadi muncul NameError sebelum logika or dijalankan."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "umur = 20\nif umur >= 17 and umur < 60:\n    print(\"Dewasa\")",
      placeholder: "tulis outputnya",
      answers: ["Dewasa", '"Dewasa"'],
      explain: "20 memenuhi kedua syarat, jadi and bernilai True."
    },
    {
      type: "match",
      prompt: "Jodohkan nilai dengan hasil (x = 5)",
      pairs: [
        { left: "x > 3 and x < 10", right: "True" },
        { left: "x < 3 or x > 10", right: "False" },
        { left: "not x == 5", right: "False" }
      ],
      explain: "Coba uji tiap sisi dengan x = 5, lalu gabungkan dengan aturan and/or/not."
    }
  ],
  u4l3: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "nilai = 75\nif nilai >= 90:\n    print(\"A\")\nelif nilai >= 70:\n    print(\"B\")\nelif nilai >= 60:\n    print(\"C\")\nelse:\n    print(\"D\")",
      options: ["B", "A", "C", "B dan C"],
      answer: 0,
      explain: "75 gagal di kondisi pertama, lolos di kondisi kedua (>= 70), lalu rantai berhenti. Hasilnya hanya B."
    },
    {
      type: "input",
      prompt: "Dengan kode yang sama (A: 90+, B: 70+, C: 60+, D sisanya), nilai berapa pun yang mencetak C? Tulis satu angka, misal 61.",
      placeholder: "tulis angkanya",
      answers: ["60", "61", "62", "63", "64", "65", "66", "67", "68", "69"],
      explain: "Kondisi C menangkap 60 sampai 69, karena 70 ke atas sudah diambil B."
    },
    {
      type: "truefalse",
      prompt: "Mengubah urutan elif tidak akan mengubah hasil program.",
      answer: false,
      explain: "Salah! Kondisi pertama yang cocok menang, jadi urutan sangat menentukan hasil."
    }
  ],
  u4l4: [
    {
      type: "choice",
      prompt: "Program kasir: member = True, total = 50000. Kode manakah memberi diskon dengan benar?",
      options: [
        "if member and total > 30000: harga = total * 0.9",
        "if member or total > 30000: harga = total * 0.9",
        "if not member: harga = total * 0.9",
        "if member == False: harga = total * 0.9"
      ],
      answer: 0,
      explain: "Syarat diskon: member DAN total di atas 30000 — keduanya harus benar, jadi pakai and."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "jam = 21\nif jam < 12:\n    print(\"Pagi\")\nelif jam < 18:\n    print(\"Siang\")\nelse:\n    print(\"Malam\")",
      placeholder: "tulis outputnya",
      answers: ["Malam", '"Malam"'],
      explain: "21 tidak kurang dari 12 atau 18, jadi jatuh ke else: Malam."
    },
    {
      type: "truefalse",
      prompt: "Percabangan bisa diisi di dalam percabangan lain (if di dalam if).",
      answer: true,
      explain: "Betul! Ini disebut nested if, dan indentasinya bertambah satu tingkat lagi."
    }
  ],
  u5l1: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "for i in range(1, 4):\n    print(i, end=\" \")",
      options: ["1 2 3", "0 1 2 3", "1 2 3 4", "0 1 2"],
      answer: 0,
      explain: "range(1, 4) menghasilkan 1, 2, 3 (angka 4 tidak ikut). end=\" \" membuat cetakan menyambung."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "total = 0\nfor i in range(1, 4):\n    total = total + i\nprint(total)",
      placeholder: "tulis outputnya",
      answers: ["6"],
      explain: "1 + 2 + 3 = 6 — inilah pola akumulasi dasar dengan for."
    },
    {
      type: "truefalse",
      prompt: "range(5, 0, -1) menghasilkan angka menurun: 5, 4, 3, 2, 1.",
      answer: true,
      explain: "Betul! Langkah negatif (-1) membuat range menghitung mundur."
    }
  ],
  u5l2: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "i = 0\nwhile i < 3:\n    print(\"putar\")\n    i = i + 1",
      options: ["putar dicetak 3 kali", "putar dicetak terus tanpa henti", "putar dicetak 2 kali", "Error"],
      answer: 0,
      explain: "i bertambah setiap putaran, dan saat i mencapai 3 kondisi bernilai False — loop berhenti."
    },
    {
      type: "input",
      prompt: "Berapa kali kata Hi dicetak?",
      code: "for i in range(5):\n    if i == 2:\n        continue\n    print(\"Hi\")",
      placeholder: "tulis angkanya",
      answers: ["4"],
      explain: "continue melewati putaran saat i == 2, jadi Hi tercetak hanya 4 kali."
    },
    {
      type: "truefalse",
      prompt: "Perulangan while yang kondisinya selalu True tanpa jalan keluar disebut infinite loop.",
      answer: true,
      explain: "Betul! Program akan berjalan selamanya — hindari dengan mengubah kondisi di dalam loop."
    }
  ],
  u5l3: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: 'kata = "abc"\nfor i in range(len(kata)):\n    print(kata[i], end="")',
      options: ["abc", "012", "a b c", "Error"],
      answer: 0,
      explain: "range(len('abc')) = 0,1,2 — tiap indeks mengambil satu huruf, hasilnya abc."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'buah = ["apel", "jeruk"]\nfor b in buah:\n    print(b)',
      placeholder: "tulis outputnya",
      answers: ["apel jeruk", '"apel\\njeruk"', "apel\\njeruk"],
      explain: "for bisa langsung mengulang isi list tanpa indeks: apel lalu jeruk di baris terpisah."
    },
    {
      type: "order",
      prompt: "Susun loop yang mencetak angka 1 sampai 3",
      tokens: ["for", "i", "in", "range(1, 4)", ":", "print(i)"],
      answer: ["for", "i", "in", "range(1, 4)", ":", "print(i)"],
      explain: "Struktur for: kata for, variabel, in, yang diulang, titik dua, lalu isi blok."
    }
  ],
  u5l4: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "total = 0\nfor i in range(3):\n    for j in range(2):\n        total += 1\nprint(total)",
      options: ["6", "5", "3", "2"],
      answer: 0,
      explain: "Loop luar berputar 3 kali, loop dalam 2 kali — total 3 × 2 = 6 putaran."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "terbesar = 0\nfor x in [3, 9, 4]:\n    if x > terbesar:\n        terbesar = x\nprint(terbesar)",
      placeholder: "tulis outputnya",
      answers: ["9"],
      explain: "Pola mencari nilai terbesar: simpan nilai yang lebih besar dari pemegang rekor saat ini."
    },
    {
      type: "truefalse",
      prompt: "Loop bersarang (loop dalam loop) total putarannya adalah kali dari jumlah putaran masing-masing.",
      answer: true,
      explain: "Betul! Loop luar 4 kali dan loop dalam 3 kali berarti 12 putaran."
    }
  ],
  u6l1: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "angka = [1, 2, 3, 4, 5]\nprint(angka[1] + angka[3])",
      options: ["6", "4", "5", "7"],
      answer: 0,
      explain: "angka[1] = 2 dan angka[3] = 4. Jumlahnya 6. Indeks 1 bukan elemen pertama!"
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "huruf = [\"a\", \"b\", \"c\"]\nhuruf[0] = \"z\"\nprint(huruf)",
      placeholder: "tulis outputnya",
      answers: ['["z", "b", "c"]', "z b c", "z, b, c"],
      explain: "List bisa diubah (mutable) — indeks 0 diganti dari a menjadi z."
    },
    {
      type: "truefalse",
      prompt: "List di Python hanya boleh menyimpan satu jenis tipe data.",
      answer: false,
      explain: "Salah! List bisa campur: [1, \"dua\", 3.0] sah-sah saja."
    }
  ],
  u6l2: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: 'nilai = {"budi": 90, "ani": 85}\nprint(nilai["ani"])',
      options: ["85", "90", "ani", "Error"],
      answer: 0,
      explain: "Dictionary diakses dengan kunci: nilai[\"ani\"] mengembalikan 85."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "s = {1, 2, 2, 3}\nprint(len(s))",
      placeholder: "tulis outputnya",
      answers: ["3"],
      explain: "Set menghapus duplikat otomatis: {1, 2, 3} hanya punya 3 anggota."
    },
    {
      type: "truefalse",
      prompt: "Isi tuple bisa diganti setelah dibuat, misalnya t[0] = 5.",
      answer: false,
      explain: "Salah! Tuple bersifat immutable — percobaan mengganti isinya menyebabkan TypeError."
    }
  ],
  u6l3: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "angka = [3, 1, 2]\nangka.sort()\nprint(angka)",
      options: ["[1, 2, 3]", "[3, 2, 1]", "[3, 1, 2]", "Error"],
      answer: 0,
      explain: "sort() mengurutkan dari kecil ke besar secara langsung pada list itu."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "tumpuk = [1, 2, 3]\ntumpuk.pop()\nprint(tumpuk)",
      placeholder: "tulis outputnya",
      answers: ["[1, 2]", "1 2"],
      explain: "pop() tanpa argumen menghapus elemen terakhir, sisanya [1, 2]."
    },
    {
      type: "truefalse",
      prompt: "Method insert(0, x) menambahkan elemen x di awal list.",
      answer: true,
      explain: "Betul! Argumen pertama insert adalah posisi indeks tempat elemen ditempatkan."
    }
  ],
  u6l4: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: 'data = {"nama": "Rina", "umur": 16}\nprint(data["nama"], data["umur"])',
      options: ["Rina 16", "nama umur", "16 Rina", "Error"],
      answer: 0,
      explain: "Dua kunci diambil lalu dicetak berurutan: Rina 16."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "belanja = [\"gula\", \"teh\", \"gula\"]\nprint(belanja.count(\"gula\"))",
      placeholder: "tulis outputnya",
      answers: ["2"],
      explain: "count() menghitung berapa kali gula muncul di list: 2 kali."
    },
    {
      type: "truefalse",
      prompt: "Struktur data yang tepat menyimpan daftar nilai uji yang boleh duplikat dan berurutan adalah list.",
      answer: true,
      explain: "Betul! List mempertahankan urutan dan mengizinkan duplikat."
    }
  ],
  u7l1: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: 'kata = "Python"\nprint(kata[1:4])',
      options: ["yth", "ytho", "Pyt", "tho"],
      answer: 0,
      explain: "Indeks 1 sampai sebelum 4 mengambil y, t, h — hasilnya yth."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'print("naik"[::-1])',
      placeholder: "tulis outputnya",
      answers: ["kian", '"kian"'],
      explain: "Slicing [::-1] membalik urutan teks: naik menjadi kian."
    },
    {
      type: "truefalse",
      prompt: 'Teks di Python bersifat immutable — "abc"[0] = "x" akan error.',
      answer: true,
      explain: "Betul! Isi string tidak bisa diganti langsung. Gunakan penggabungan atau replace()."
    }
  ],
  u7l2: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: 'nama = "Dina"\numur = 15\nprint(f"{nama} berumur {umur} tahun")',
      options: ["Dina berumur 15 tahun", "{nama} berumur {umur} tahun", "nama berumur umur tahun", "Error"],
      answer: 0,
      explain: "f-string mengganti setiap {variabel} dengan isinya."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'print("Halo Dunia".upper())',
      placeholder: "tulis outputnya",
      answers: ["HALO DUNIA", '"HALO DUNIA"'],
      explain: "upper() mengubah semua huruf menjadi kapital."
    },
    {
      type: "order",
      prompt: "Susun kode yang mencetak nama dalam huruf kapital",
      tokens: ["nama = 'sinta'", "print", "(", "nama", ".upper()", ")"],
      answer: ["nama = 'sinta'", "print", "(", "nama", ".upper()", ")"],
      explain: "Method string dipanggil dengan tanda titik setelah variabel: nama.upper()."
    }
  ],
  u7l3: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: 'email = "budi@mail.com"\nprint("@" in email)',
      options: ["True", "False", "@", "Error"],
      answer: 0,
      explain: "Operator in memeriksa apakah teks '@' ada di dalam email — ada, jadi True."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'print("kuda laut".find("laut"))',
      placeholder: "tulis angka indeksnya",
      answers: ["5"],
      explain: "find() mengembalikan posisi awal kemunculan: l-a-u-t mulai di indeks 5."
    },
    {
      type: "truefalse",
      prompt: "Pemeriksaan teks berguna untuk validasi, misalnya memastikan input mengandung '@' sebelum dianggap email.",
      answer: true,
      explain: "Betul! Ini pola validasi sederhana yang dipakai di banyak aplikasi nyata."
    }
  ],
  u7l4: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: 'kalimat = "aku suka python"\nkata = kalimat.split()\nprint(len(kata))',
      options: ["3", "15", "2", "Error"],
      answer: 0,
      explain: "split() tanpa argumen memecah berdasarkan spasi: [aku, suka, python] — 3 kata."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: 'data = "Rina, 16, Jakarta"\nnama = data.split(",")[0]\nprint(nama)',
      placeholder: "tulis outputnya",
      answers: ["Rina", '"Rina"'],
      explain: "split membuat list [Rina, 16, Jakarta], lalu indeks 0 mengambil Rina."
    },
    {
      type: "truefalse",
      prompt: 'Kode " ".join(["belajar", "python"]) menghasilkan "belajarpython".',
      answer: false,
      explain: "Salah! Penghubungnya spasi, jadi hasilnya belajar python (ada spasi di tengah)."
    }
  ],
  u8l1: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "def sapa():\n    print(\"Hai\")\n\ndef panggil():\n    sapa()\n    sapa()\n\npanggil()",
      options: ["Hai dicetak 2 kali", "Hai dicetak 1 kali", "Error, fungsi dipanggil 2 kali", "Tidak mencetak apa pun"],
      answer: 0,
      explain: "Panggilan panggil() memanggil sapa() dua kali — fungsi boleh dipanggil berkali-kali."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "def dobel(x):\n    return x * 2\n\nprint(dobel(7))",
      placeholder: "tulis outputnya",
      answers: ["14"],
      explain: "7 masuk sebagai x, dikembalikan sebagai 7 × 2 = 14."
    },
    {
      type: "truefalse",
      prompt: "Definisi fungsi (def) langsung dieksekusi isinya saat Python membacanya.",
      answer: false,
      explain: "Salah! def hanya mendaftarkan fungsi. Isinya baru jalan saat fungsi dipanggil."
    }
  ],
  u8l2: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "def tambah(a, b=10):\n    return a + b\n\nprint(tambah(5))",
      options: ["15", "5", "Error", "10"],
      answer: 0,
      explain: "b tidak diberikan, jadi memakai default 10: 5 + 10 = 15."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "def kali(a, b):\n    return a * b\n\nprint(kali(3, 4))",
      placeholder: "tulis outputnya",
      answers: ["12"],
      explain: "3 masuk ke a, 4 masuk ke b, hasil 12 dikembalikan."
    },
    {
      type: "truefalse",
      prompt: "return langsung menghentikan jalannya fungsi, baris setelahnya tidak dieksekusi.",
      answer: true,
      explain: "Betul! return adalah pintu keluar sekaligus pengirim nilai fungsi."
    }
  ],
  u8l3: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "def perkenalan(nama, hobi):\n    print(nama, \"suka\", hobi)\n\nperkenalan(hobi=\"ngoding\", nama=\"Rio\")",
      options: ["Rio suka ngoding", "ngoding suka Rio", "Error", "nama suka hobi"],
      answer: 0,
      explain: "Dengan argumen kata kunci, urutan tidak penting — tiap nilai masuk parameternya masing-masing."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "def jumlah(*angka):\n    return sum(angka)\n\nprint(jumlah(1, 2, 3))",
      placeholder: "tulis outputnya",
      answers: ["6"],
      explain: "*angka menampung semua argumen sebagai tuple (1, 2, 3), lalu sum menjumlahkannya: 6."
    },
    {
      type: "order",
      prompt: "Susun fungsi yang menyapa nama yang diberikan",
      tokens: ["def", "sapa", "(nama)", ":", "return", '"Hai " + nama'],
      answer: ["def", "sapa", "(nama)", ":", "return", '"Hai " + nama'],
      explain: "Struktur fungsi berparameter: def, nama, (parameter), titik dua, lalu isi fungsi."
    }
  ],
  u8l4: [
    {
      type: "choice",
      prompt: "Apa output dari kode berikut?",
      code: "def cek_lulus(nilai):\n    if nilai >= 75:\n        return \"Lulus\"\n    return \"Tidak lulus\"\n\nprint(cek_lulus(80))",
      options: ["Lulus", "Tidak lulus", "80", "Error"],
      answer: 0,
      explain: "80 >= 75 bernilai True, fungsi mengembalikan Lulus dan langsung berhenti di return pertama."
    },
    {
      type: "input",
      prompt: "Apa output dari kode berikut?",
      code: "def format_rupiah(angka):\n    return \"Rp\" + str(angka)\n\nprint(format_rupiah(25000))",
      placeholder: "tulis outputnya",
      answers: ["Rp25000", '"Rp25000"'],
      explain: "Angka diubah jadi teks dengan str(), lalu disambung dengan awalan Rp."
    },
    {
      type: "truefalse",
      prompt: "Fungsi dengan nama yang jelas (misalnya hitung_diskon) membuat program lebih mudah dipahami daripada fungsi bernama f1.",
      answer: true,
      explain: "Betul! Nama yang deskriptif adalah bentuk dokumentasi termurah dan paling efektif."
    }
  ]
};

Object.keys(MORE_QUESTIONS).forEach(function (id) {
  UNITS.forEach(function (unit) {
    unit.lessons.forEach(function (lesson) {
      if (lesson.id === id) {
        lesson.questions = lesson.questions.concat(MORE_QUESTIONS[id]);
      }
    });
  });
});

/* ============================================================
   ORDER_FILL — satu soal susun-kode untuk pelajaran yang
   belum punya tipe "order", agar semua pelajaran seragam.
   ============================================================ */

const ORDER_FILL = {
  u1l3: {
    prompt: "Susun kode yang memperbaiki cetakan nama variabel",
    tokens: ["nama = 'Budi'", "print", "(", "nama", ")"],
    answer: ["nama = 'Budi'", "print", "(", "nama", ")"],
    explain: "Cetak variabelnya (tanpa kutip), bukan teks lain. Menulis nma akan NameError."
  },
  u2l2: {
    prompt: "Susun kode yang mengubah teks jadi angka lalu mencetaknya",
    tokens: ["teks = '25'", "angka", "=", "int(teks)", "print", "(", "angka", ")"],
    answer: ["teks = '25'", "angka", "=", "int(teks)", "print", "(", "angka", ")"],
    explain: "int() mengubah teks menjadi bilangan bulat sebelum dipakai menghitung."
  },
  u3l1: {
    prompt: "Susun kode yang mencetak sisa pembagian 10 oleh 3",
    tokens: ["print", "(", "10", "%", "3", ")"],
    answer: ["print", "(", "10", "%", "3", ")"],
    explain: "Operator % mengambil sisa bagi: 10 % 3 menghasilkan 1."
  },
  u3l3: {
    prompt: "Susun kode yang mencetak pembulatan dari 3.6",
    tokens: ["angka = 3.6", "print", "(", "round", "(", "angka", ")", ")"],
    answer: ["angka = 3.6", "print", "(", "round", "(", "angka", ")", ")"],
    explain: "round(3.6) menghasilkan 4 — pembulatan ke bilangan bulat terdekat."
  },
  u4l2: {
    prompt: "Susun percabangan dengan dua syarat yang harus benar",
    tokens: ["umur = 18", "if", "umur >= 13", "and", "umur <= 19", ":", "print('Remaja')"],
    answer: ["umur = 18", "if", "umur >= 13", "and", "umur <= 19", ":", "print('Remaja')"],
    explain: "Kata and menggabungkan dua syarat; keduanya harus True agar blok jalan."
  },
  u5l2: {
    prompt: "Susun while yang berhenti setelah 3 putaran",
    tokens: ["i = 0", "while", "i < 3", ":", "print('hai')", "i = i + 1"],
    answer: ["i = 0", "while", "i < 3", ":", "print('hai')", "i = i + 1"],
    explain: "Tanpa i = i + 1 kondisi selalu True — loop tidak akan pernah berhenti."
  },
  u5l4: {
    prompt: "Susun loop dalam loop yang mencetak 2x2 kombinasi",
    tokens: ["for", "i", "in", "range(2)", "for", "j", "in", "range(2)", "print(i, j)"],
    answer: ["for", "i", "in", "range(2)", "for", "j", "in", "range(2)", "print(i, j)"],
    explain: "Loop luar i dan loop dalam j menghasilkan 4 kombinasi: 0 0, 0 1, 1 0, 1 1."
  },
  u6l1: {
    prompt: "Susun kode yang mengganti elemen pertama list",
    tokens: ["buah = ['apel', 'mangga']", "buah", "[0]", "=", "'jeruk'", "print(buah)"],
    answer: ["buah = ['apel', 'mangga']", "buah", "[0]", "=", "'jeruk'", "print(buah)"],
    explain: "Mengganti isi list cukup dengan mengisi indeksnya: buah[0] = 'jeruk'."
  },
  u6l2: {
    prompt: "Susun kode yang membuat dictionary lalu mencetak satu nilainya",
    tokens: ["nilai = {'ani': 90}", "print", "(", "nilai", "['ani']", ")"],
    answer: ["nilai = {'ani': 90}", "print", "(", "nilai", "['ani']", ")"],
    explain: "Dictionary diakses lewat kuncinya: nilai['ani'] menghasilkan 90."
  },
  u6l3: {
    prompt: "Susun kode yang menambah item lalu mengurutkan list",
    tokens: ["angka = [3, 1]", "angka.append(2)", "angka.sort()", "print(angka)"],
    answer: ["angka = [3, 1]", "angka.append(2)", "angka.sort()", "print(angka)"],
    explain: "append menambah 2 menjadi [3, 1, 2], lalu sort mengurutkan menjadi [1, 2, 3]."
  },
  u7l1: {
    prompt: "Susun kode yang mengambil 2 huruf pertama dari teks",
    tokens: ["kata = 'Python'", "print", "(", "kata", "[0:2]", ")"],
    answer: ["kata = 'Python'", "print", "(", "kata", "[0:2]", ")"],
    explain: "Slicing [0:2] mengambil indeks 0 dan 1 — hasilnya Py."
  },
  u7l3: {
    prompt: "Susun pemeriksaan apakah teks mengandung kata tertentu",
    tokens: ["pesan = 'Halo semua'", "print", "(", "'Halo'", "in", "pesan", ")"],
    answer: ["pesan = 'Halo semua'", "print", "(", "'Halo'", "in", "pesan", ")"],
    explain: "Operator in menghasilkan True bila teks pencarian ditemukan di dalam pesan."
  },
  u8l2: {
    prompt: "Susun fungsi ber-default lalu panggil tanpa argumen kedua",
    tokens: ["def", "salam", "(nama='Kawan')", ":", "return", "'Hai ' + nama", "print", "(", "salam()", ")"],
    answer: ["def", "salam", "(nama='Kawan')", ":", "return", "'Hai ' + nama", "print", "(", "salam()", ")"],
    explain: "Tanpa argumen, parameter memakai default: salam() mengembalikan Hai Kawan."
  }
};

Object.keys(ORDER_FILL).forEach(function (id) {
  UNITS.forEach(function (unit) {
    unit.lessons.forEach(function (lesson) {
      if (lesson.id === id) {
        lesson.questions.push({
          type: "order",
          prompt: ORDER_FILL[id].prompt,
          tokens: ORDER_FILL[id].tokens,
          answer: ORDER_FILL[id].answer,
          explain: ORDER_FILL[id].explain
        });
      }
    });
  });
});

/* ============================================================
   ORDER_EXTRA — 2 soal susun-kode tambahan di setiap pelajaran
   (32 pelajaran × 2 = 64 soal). Setiap "lines" adalah satu
   baris kode; siswa menyusunnya menjadi program yang benar.
   ============================================================ */

const ORDER_EXTRA = {
  u1l1: [
    {
      prompt: "Susun program yang mencetak dua baris sapaan",
      lines: ["print('Halo Dunia')", "print('Selamat belajar')"],
      explain: "Dua perintah print di baris terpisah menghasilkan dua baris output."
    },
    {
      prompt: "Susun kode yang mencetak kata tanpa tanda kutip",
      lines: ["kata = 'Python'", "print(kata)"],
      explain: "Tanda kutip hanya ditulis saat mengisi variabel, bukan saat mencetaknya."
    }
  ],
  u1l2: [
    {
      prompt: "Susun kode yang mencetak 1-2-3 dengan pemisah tanda hubung",
      lines: ["print", "(", "1, 2, 3", ",", "sep='-'", ")"],
      explain: "sep menentukan teks pemisah antar nilai: 1-2-3."
    },
    {
      prompt: "Susun kode yang mencetak kata lalu menutup baris dengan tanda seru",
      lines: ["print", "(", "'Selesai'", ",", "end='!'", ")"],
      explain: "end mengubah akhir baris; defaultnya newline."
    }
  ],
  u1l3: [
    {
      prompt: "Susun kode yang memicu TypeError",
      lines: ["print", "(", "len(123)", ")"],
      explain: "len() butuh objek berukuran seperti teks atau list; angka memicu TypeError."
    },
    {
      prompt: "Susun kode yang memicu ValueError",
      lines: ["print", "(", "int('abc')", ")"],
      explain: "int() tidak bisa mengubah teks non-angka, jadi muncul ValueError."
    }
  ],
  u1l4: [
    {
      prompt: "Susun program yang menanyakan umur lalu mencetak umur tahun depan",
      lines: ["umur = input('Umur: ')", "umur = int(umur)", "print('Tahun depan', umur + 1)"],
      explain: "input() menghasilkan teks, jadi harus diubah dengan int() sebelum ditambah."
    },
    {
      prompt: "Susun program sapaan: sambut, minta nama, lalu panggil namanya",
      lines: ["print('Selamat datang!')", "nama = input('Nama: ')", "print('Hai', nama)"],
      explain: "Urutan eksekusi dari atas ke bawah; variabel harus diisi sebelum dipakai."
    }
  ],
  u2l1: [
    {
      prompt: "Susun kode yang menyimpan dua angka lalu menjumlahkannya",
      lines: ["x = 5", "y = 10", "print(x + y)"],
      explain: "x dan y harus dibuat dulu, baru bisa dijumlahkan saat dicetak."
    },
    {
      prompt: "Susun kode yang menyimpan nama dan umur lalu mencetaknya",
      lines: ["nama = 'Siti'", "umur = 20", "print(nama, umur)"],
      explain: "print dengan koma mencetak dua nilai dipisah spasi: Siti 20."
    }
  ],
  u2l2: [
    {
      prompt: "Susun kode yang mengubah teks desimal menjadi float lalu dikali 2",
      lines: ["teks = '3.14'", "angka = float(teks)", "print(angka * 2)"],
      explain: "float() mengubah teks '3.14' menjadi angka 3.14 sehingga bisa dihitung."
    },
    {
      prompt: "Susun kode yang mengubah angka menjadi teks lalu ditambah tanda seru",
      lines: ["nilai = 7", "teks = str(nilai)", "print(teks + '!')"],
      explain: "str() wajib dipakai agar angka bisa disambung dengan teks."
    }
  ],
  u2l3: [
    {
      prompt: "Susun kode yang menyambung nama dan umur dalam satu kalimat",
      lines: ["nama = 'Andi'", "umur = 25", "print(nama + ' berumur ' + str(umur))"],
      explain: "Tanpa str(umur) akan muncul TypeError karena teks + angka tidak bisa."
    },
    {
      prompt: "Susun kode yang mencetak label umur dari variabel angka",
      lines: ["umur = 30", "print('Umur: ' + str(umur))"],
      explain: "str() membuat angka 30 menjadi teks '30' agar bisa digabung."
    }
  ],
  u2l4: [
    {
      prompt: "Susun program menghitung total harga barang",
      lines: ["harga = 5000", "jumlah = 3", "total = harga * jumlah", "print(total)"],
      explain: "Hasil perkalian disimpan dulu ke total, lalu dicetak: 15000."
    },
    {
      prompt: "Susun program konversi suhu Celsius ke Fahrenheit",
      lines: ["suhu_c = 25", "suhu_f = suhu_c * 9 / 5 + 32", "print(suhu_f)"],
      explain: "Rumus C ke F: kali 9, bagi 5, lalu tambah 32. Hasilnya 77.0."
    }
  ],
  u3l1: [
    {
      prompt: "Susun kode yang mencetak hasil bagi bulat 7 dibagi 2",
      lines: ["a = 7", "b = 2", "print(a // b)"],
      explain: "// membuang sisa pembagian, jadi 7 // 2 menghasilkan 3."
    },
    {
      prompt: "Susun kode yang mencetak 2 pangkat 10",
      lines: ["print", "(", "2", "**", "10", ")"],
      explain: "Operator ** adalah pangkat: 2 ** 10 = 1024."
    }
  ],
  u3l2: [
    {
      prompt: "Susun kode yang memeriksa apakah umur sudah di atas 17",
      lines: ["umur = 20", "print(umur > 17)"],
      explain: "Perbandingan menghasilkan nilai boolean: True."
    },
    {
      prompt: "Susun kode yang mengecek login dan bukan admin",
      lines: ["login = True", "admin = False", "print(login and not admin)"],
      explain: "True and not False = True and True = True."
    }
  ],
  u3l3: [
    {
      prompt: "Susun kode yang membulatkan angka sampai 2 angka di belakang koma",
      lines: ["angka = 2.718", "print(round(angka, 2))"],
      explain: "Argumen kedua round() menentukan jumlah digit desimal: 2.72."
    },
    {
      prompt: "Susun kode yang mencetak nilai absolut dari -15",
      lines: ["print", "(", "abs(-15)", ")"],
      explain: "abs() membuang tanda negatif sehingga hasilnya 15."
    }
  ],
  u3l4: [
    {
      prompt: "Susun program menghitung luas persegi panjang",
      lines: ["panjang = 10", "lebar = 5", "luas = panjang * lebar", "print('Luas:', luas)"],
      explain: "Hitung dulu hasilnya, baru cetak bersama labelnya: Luas: 50."
    },
    {
      prompt: "Susun program menghitung uang kembalian",
      lines: ["total = 25000", "bayar = 100000", "print('Kembalian:', bayar - total)"],
      explain: "Kembalian adalah uang dibayar dikurangi total belanja."
    }
  ],
  u4l1: [
    {
      prompt: "Susun percabangan yang mencetak Lulus jika nilai minimal 70",
      lines: ["nilai = 75", "if nilai >= 70:", "    print('Lulus')"],
      explain: "Blok di dalam if ditulis menjorok (indentasi) dan baris if diakhiri titik dua."
    },
    {
      prompt: "Susun percabangan hujan: bawa payung atau santai",
      lines: ["hujan = True", "if hujan:", "    print('Bawa payung')", "else:", "    print('Santai')"],
      explain: "else dipasangkan dengan if dan berjalan saat kondisi if salah."
    }
  ],
  u4l2: [
    {
      prompt: "Susun kondisi yang mengecek nilai berada di antara 80 dan 100",
      lines: ["nilai = 85", "if nilai >= 80 and nilai <= 100:", "    print('A')"],
      explain: "and menuntut kedua syarat benar sekaligus."
    },
    {
      prompt: "Susun kondisi libur untuk hari Sabtu atau Minggu",
      lines: ["hari = 'Sabtu'", "if hari == 'Sabtu' or hari == 'Minggu':", "    print('Libur')"],
      explain: "or cukup salah satu syarat benar; perbandingan teks memakai ==."
    }
  ],
  u4l3: [
    {
      prompt: "Susun elif yang memberi dua tingkat nilai",
      lines: ["nilai = 65", "if nilai >= 80:", "    print('A')", "elif nilai >= 60:", "    print('B')"],
      explain: "elif diperiksa hanya jika if sebelumnya salah. 65 masuk kategori B."
    },
    {
      prompt: "Susun kategorisasi umur: anak, remaja, atau dewasa",
      lines: ["umur = 10", "if umur < 13:", "    print('Anak')", "elif umur < 18:", "    print('Remaja')", "else:", "    print('Dewasa')"],
      explain: "Pemeriksaan berjalan berurutan dan berhenti pada cabang pertama yang benar."
    }
  ],
  u4l4: [
    {
      prompt: "Susun pemeriksaan username admin",
      lines: ["username = 'admin'", "if username == 'admin':", "    print('Selamat datang')", "else:", "    print('Akses ditolak')"],
      explain: "Gunakan == untuk membandingkan teks, bukan = yang berarti mengisi."
    },
    {
      prompt: "Susun pemeriksaan stok barang",
      lines: ["stok = 0", "if stok > 0:", "    print('Tersedia')", "else:", "    print('Habis')"],
      explain: "0 tidak lebih besar dari 0, jadi cabang else yang dijalankan."
    }
  ],
  u5l1: [
    {
      prompt: "Susun loop yang mencetak angka 0 sampai 4",
      lines: ["for i in range(5):", "    print(i)"],
      explain: "range(5) menghasilkan 0, 1, 2, 3, 4 — angka 5 tidak termasuk."
    },
    {
      prompt: "Susun loop yang mencetak angka ganjil 1, 3, 5",
      lines: ["for i in range(1, 7, 2):", "    print(i)"],
      explain: "Argumen ketiga range() adalah langkah: mulai 1, melompat 2."
    }
  ],
  u5l2: [
    {
      prompt: "Susun while yang mencetak 1 sampai 5",
      lines: ["i = 1", "while i <= 5:", "    print(i)", "    i = i + 1"],
      explain: "Penambahan i di dalam loop membuat kondisi akhirnya False."
    },
    {
      prompt: "Susun loop yang berhenti saat i mencapai 3",
      lines: ["for i in range(10):", "    if i == 3:", "        break", "    print(i)"],
      explain: "break menghentikan seluruh loop; angka 0, 1, 2 saja yang tercetak."
    }
  ],
  u5l3: [
    {
      prompt: "Susun loop yang mencetak setiap buah dalam list",
      lines: ["for buah in ['apel', 'jeruk']:", "    print(buah)"],
      explain: "for langsung bisa menelusuri isi list satu per satu."
    },
    {
      prompt: "Susun loop yang mencetak setiap huruf dari teks",
      lines: ["for huruf in 'abc':", "    print(huruf)"],
      explain: "Teks juga bisa diulang huruf demi huruf: a, b, c."
    }
  ],
  u5l4: [
    {
      prompt: "Susun loop yang menjumlahkan angka 1 sampai 3",
      lines: ["total = 0", "for i in range(1, 4):", "    total = total + i", "print(total)"],
      explain: "Akumulasi menambah total tiap putaran; hasilnya 6."
    },
    {
      prompt: "Susun loop bersarang yang mencetak 6 kombinasi",
      lines: ["for i in range(2):", "    for j in range(3):", "        print(i, j)"],
      explain: "Loop dalam berjalan penuh setiap kali loop luar bergerak: 2 × 3 = 6 baris."
    }
  ],
  u6l1: [
    {
      prompt: "Susun kode yang mengambil buah kedua dari list",
      lines: ["buah = ['apel', 'jeruk', 'mangga']", "print(buah[1])"],
      explain: "Indeks dimulai dari 0, jadi buah kedua ada di indeks 1."
    },
    {
      prompt: "Susun kode yang mengambil elemen terakhir dengan indeks negatif",
      lines: ["angka = [10, 20, 30]", "print(angka[-1])"],
      explain: "Indeks -1 menunjuk elemen terakhir tanpa perlu tahu panjang list."
    }
  ],
  u6l2: [
    {
      prompt: "Susun kode yang mencetak nilai dari sebuah dictionary",
      lines: ["data = {'nama': 'Rina', 'umur': 21}", "print(data['nama'])"],
      explain: "Dictionary diakses lewat kuncinya, bukan lewat nomor urut."
    },
    {
      prompt: "Susun kode yang mengambil anggota pertama dari tuple",
      lines: ["warna = ('merah', 'biru')", "print(warna[0])"],
      explain: "Tuple diakses seperti list, tapi isinya tidak bisa diubah."
    }
  ],
  u6l3: [
    {
      prompt: "Susun kode yang menambah item ke list dengan append",
      lines: ["buah = ['apel']", "buah.append('jeruk')", "print(buah)"],
      explain: "append() menambahkan di akhir list."
    },
    {
      prompt: "Susun kode yang mengurutkan list angka",
      lines: ["angka = [5, 2, 9]", "angka.sort()", "print(angka)"],
      explain: "sort() mengurutkan list dari kecil ke besar: [2, 5, 9]."
    }
  ],
  u6l4: [
    {
      prompt: "Susun loop yang mencetak nama dan nilai siswa",
      lines: ["siswa = {'Budi': 80, 'Ani': 90}", "for nama in siswa:", "    print(nama, siswa[nama])"],
      explain: "Loop atas dict memberi kuncinya; nilainya diambil lewat siswa[nama]."
    },
    {
      prompt: "Susun kode yang menjumlahkan seluruh isi list",
      lines: ["angka = [1, 2, 3]", "print(sum(angka))"],
      explain: "sum() langsung menjumlahkan semua angka dalam list."
    }
  ],
  u7l1: [
    {
      prompt: "Susun kode yang mengambil huruf pertama dari teks",
      lines: ["kata = 'Belajar'", "print(kata[0])"],
      explain: "Karakter pertama selalu berada di indeks 0."
    },
    {
      prompt: "Susun kode yang mengambil tiga huruf terakhir",
      lines: ["kata = 'Belajar'", "print(kata[-3:])"],
      explain: "Slicing [-3:] mengambil dari indeks -3 sampai akhir: jar."
    }
  ],
  u7l2: [
    {
      prompt: "Susun kode f-string yang menyapa nama dari variabel",
      lines: ["nama = 'Sinta'", "print(f'Halo {nama}!')"],
      explain: "Huruf f di depan kutip membuat {nama} diganti isi variabelnya."
    },
    {
      prompt: "Susun kode yang mengubah teks kapital menjadi huruf kecil",
      lines: ["teks = 'HALO'", "print(teks.lower())"],
      explain: "lower() mengembalikan salinan teks dengan semua huruf kecil."
    }
  ],
  u7l3: [
    {
      prompt: "Susun kode yang memeriksa awal sebuah teks",
      lines: ["teks = 'saya suka python'", "print(teks.startswith('saya'))"],
      explain: "startswith() menghasilkan True karena teks diawali 'saya'."
    },
    {
      prompt: "Susun kode yang menghitung jumlah huruf a",
      lines: ["kata = 'abcabc'", "print(kata.count('a'))"],
      explain: "count() menghitung kemunculan: ada 2 huruf a."
    }
  ],
  u7l4: [
    {
      prompt: "Susun kode yang memecah kalimat menjadi daftar kata",
      lines: ["kalimat = 'Belajar Python Itu Seru'", "print(kalimat.split())"],
      explain: "split() tanpa argumen memecah pada setiap spasi."
    },
    {
      prompt: "Susun kode yang mengecek email mengandung tanda @",
      lines: ["email = 'a@b.com'", "print('@' in email)"],
      explain: "Operator in memeriksa keberadaan potongan teks di dalam teks."
    }
  ],
  u8l1: [
    {
      prompt: "Susun fungsi sederhana lalu panggil",
      lines: ["def sapa():", "    print('Halo')", "sapa()"],
      explain: "Fungsi harus didefinisikan dulu sebelum dipanggil."
    },
    {
      prompt: "Susun fungsi kuadrat yang mengembalikan hasil",
      lines: ["def kuadrat(x):", "    return x * x", "print(kuadrat(4))"],
      explain: "return mengirim hasil keluar dari fungsi; 4 * 4 = 16."
    }
  ],
  u8l2: [
    {
      prompt: "Susun fungsi dengan parameter default lalu panggil satu argumen",
      lines: ["def tambah(a, b=0):", "    return a + b", "print(tambah(5))"],
      explain: "Karena b tidak diisi, nilai default 0 dipakai: hasilnya 5."
    },
    {
      prompt: "Susun fungsi luas yang memakai dua parameter",
      lines: ["def luas(p, l):", "    return p * l", "print(luas(4, 3))"],
      explain: "Argumen 4 masuk ke p dan 3 ke l sesuai posisi."
    }
  ],
  u8l3: [
    {
      prompt: "Susun fungsi yang menerima keyword argument tak terbatas",
      lines: ["def data(**info):", "    print(info)", "data(nama='Budi')"],
      explain: "**info menampung semua argumen bernama menjadi dictionary."
    },
    {
      prompt: "Susun fungsi yang menerima banyak argumen posisi",
      lines: ["def total(*angka):", "    return sum(angka)", "print(total(1, 2, 3))"],
      explain: "*angka mengubah argumen menjadi tuple, lalu sum() menjumlahkannya."
    }
  ],
  u8l4: [
    {
      prompt: "Susun fungsi rata-rata dari sebuah list nilai",
      lines: ["def rata2(nilai):", "    return sum(nilai) / len(nilai)", "print(rata2([80, 90, 100]))"],
      explain: "Rata-rata = jumlah semua nilai dibagi banyaknya nilai: 90.0."
    },
    {
      prompt: "Susun fungsi faktorial dengan rekursi",
      lines: ["def faktorial(n):", "    if n == 1:", "        return 1", "    return n * faktorial(n - 1)", "print(faktorial(4))"],
      explain: "Fungsi memanggil dirinya sendiri dengan n yang mengecil sampai 1."
    }
  ]
};

Object.keys(ORDER_EXTRA).forEach(function (id) {
  const tambahan = ORDER_EXTRA[id].map(function (item) {
    return {
      type: "order",
      prompt: item.prompt,
      tokens: item.lines.slice(),
      answer: item.lines.slice(),
      explain: item.explain
    };
  });
  UNITS.forEach(function (unit) {
    unit.lessons.forEach(function (lesson) {
      if (lesson.id === id) {
        lesson.questions = lesson.questions.concat(tambahan);
      }
    });
  });
});
