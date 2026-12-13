# ============================================================
# SOAL 2: LOOP (for dan while)
# ============================================================
# Isi setiap function di bawah. Ganti baris "pass" dengan kodemu.
# Aturan: pakai loop. Jangan pakai sum(), reversed(), atau [::-1].
#
# Cara mencoba : python soal_2_loop.py
# Cara cek     : python cek.py 2
# ============================================================


# ------------------------------------------------------------
# 2A. Jumlah 1 sampai n
# ------------------------------------------------------------
# Kembalikan hasil 1 + 2 + 3 + ... + n.
#
# Contoh:
#   jumlah_sampai(5)  -> 15     (1+2+3+4+5)
#   jumlah_sampai(1)  -> 1
#   jumlah_sampai(0)  -> 0
#
# Langkah:
#   1. Buat variabel total = 0
#   2. Loop i dari 1 sampai n. Ingat: range(1, n + 1)
#      (range(1, 5) hanya sampai 4, karena angka akhirnya tidak ikut)
#   3. Di setiap putaran, tambahkan i ke total
#   4. Setelah loop selesai, return total
def jumlah_sampai(n):
    total = 0
    for i in range(1, n+1):
        total += i
    return total


# ------------------------------------------------------------
# 2B. Hitung mundur
# ------------------------------------------------------------
# Kembalikan LIST berisi angka dari n turun sampai 1.
#
# Contoh:
#   hitung_mundur(5) -> [5, 4, 3, 2, 1]
#   hitung_mundur(1) -> [1]
#   hitung_mundur(0) -> []
#
# Langkah (coba pakai while):
#   1. Buat list kosong: hasil = []
#   2. Selama (while) n lebih besar dari 0:
#        - masukkan n ke list: hasil.append(n)
#        - kurangi n dengan 1: n = n - 1
#   3. return hasil
#   Pertanyaan: apa yang terjadi kalau lupa menulis n = n - 1?
def hitung_mundur(n):
    hasil = []
    while n > 0:
        hasil.append(n)
        n -= 1
    return hasil


# ------------------------------------------------------------
# 2C. Faktorial
# ------------------------------------------------------------
# Faktorial n = 1 x 2 x 3 x ... x n. Faktorial 0 adalah 1.
#
# Contoh:
#   faktorial(5) -> 120    (1x2x3x4x5)
#   faktorial(1) -> 1
#   faktorial(0) -> 1
#
# Langkah:
#   1. Buat variabel hasil = 1   (kenapa 1, bukan 0?)
#   2. Loop i dari 1 sampai n
#   3. Kalikan hasil dengan i
#   4. return hasil
def faktorial(n):
    hasil = 1
    for i in range(1, n+1):
        hasil *= i
    return hasil


# ------------------------------------------------------------
# 2D. Balik teks
# ------------------------------------------------------------
# Kembalikan teks yang urutan hurufnya dibalik.
#
# Contoh:
#   balik_teks("halo")    -> "olah"
#   balik_teks("python")  -> "nohtyp"
#   balik_teks("")        -> ""
#
# Langkah:
#   1. Buat teks kosong: hasil = ""
#   2. Loop setiap huruf di teks:  for huruf in teks:
#   3. Taruh huruf itu DI DEPAN hasil:  hasil = huruf + hasil
#      (coba bayangkan di kertas untuk "abc": "a" -> "ba" -> "cba")
#   4. return hasil
def balik_teks(teks):
    hasil = ""
    panjang = len(teks)-1
    while panjang >= 0:
        hasil += teks[panjang]
        panjang -= 1
    return hasil


# Bagian di bawah ini untuk mencoba. Tidak perlu diubah.
if __name__ == "__main__":
    print("jumlah_sampai(10)   =", jumlah_sampai(10))
    print("hitung_mundur(3)    =", hitung_mundur(3))
    print("faktorial(4)        =", faktorial(4))
    print('balik_teks("kodok") =', balik_teks("kodok"))
