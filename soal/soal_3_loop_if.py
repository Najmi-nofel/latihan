# ============================================================
# SOAL 3: LOOP + IF (gabungan)
# ============================================================
# Isi setiap function di bawah. Ganti baris "pass" dengan kodemu.
# Aturan: pakai for/while dan if. Jangan pakai max(), count(),
# atau list comprehension.
#
# Cara mencoba : python soal_3_loop_if.py
# Cara cek     : python cek.py 3
# ============================================================


# ------------------------------------------------------------
# 3A. Hitung angka genap
# ------------------------------------------------------------
# Hitung ada BERAPA angka genap di dalam list.
#
# Contoh:
#   hitung_genap([1, 2, 3, 4, 6])  -> 3
#   hitung_genap([1, 3, 5])        -> 0
#   hitung_genap([])               -> 0
#
# Langkah:
#   1. Buat penghitung: jumlah = 0
#   2. Loop setiap angka di daftar
#   3. Kalau angka genap (angka % 2 == 0), tambah penghitung dengan 1
#   4. return penghitung
def hitung_genap(daftar):
    jumlah = 0
    for angka in daftar:
        if angka % 2 == 0:
            jumlah += 1
    return jumlah


# ------------------------------------------------------------
# 3B. Angka terbesar
# ------------------------------------------------------------
# Cari angka paling besar di dalam list.
# Kalau list-nya kosong, kembalikan None.
#
# Contoh:
#   angka_terbesar([3, 9, 2, 7])   -> 9
#   angka_terbesar([-5, -2, -9])   -> -2
#   angka_terbesar([])             -> None
#
# Langkah:
#   1. Kalau daftar kosong (len(daftar) == 0), return None
#   2. Anggap dulu angka pertama yang terbesar: terbesar = daftar[0]
#   3. Loop setiap angka. Kalau angka > terbesar, ganti terbesar = angka
#   4. return terbesar
#   Pertanyaan: kenapa tidak mulai dari terbesar = 0?
#   (petunjuk: lihat contoh angka negatif)
def angka_terbesar(daftar):
    if len(daftar) == 0:
        return None
    terbesar = daftar[0]
    for angka in daftar:
        if angka > terbesar:
            terbesar = angka
    return terbesar


# ------------------------------------------------------------
# 3C. FizzBuzz (soal klasik interview!)
# ------------------------------------------------------------
# Kembalikan LIST berisi teks untuk angka 1 sampai n, dengan aturan:
#   - habis dibagi 3 DAN 5  -> "FizzBuzz"
#   - habis dibagi 3 saja   -> "Fizz"
#   - habis dibagi 5 saja   -> "Buzz"
#   - selain itu            -> angkanya dalam bentuk teks, misal "7"
#
# Contoh:
#   fizzbuzz(5)  -> ["1", "2", "Fizz", "4", "Buzz"]
#   fizzbuzz(15) -> [... , "14", "FizzBuzz"]  (angka 15 jadi "FizzBuzz")
#
# Langkah:
#   1. Buat list kosong: hasil = []
#   2. Loop i dari 1 sampai n
#   3. Cek "habis dibagi 3 DAN 5" PALING DULU (i % 3 == 0 and i % 5 == 0)
#   4. elif habis dibagi 3 -> append "Fizz"
#   5. elif habis dibagi 5 -> append "Buzz"
#   6. else -> append str(i)    (str() mengubah angka jadi teks)
#   7. return hasil
#   Pertanyaan: apa yang terjadi kalau cek "habis dibagi 3" ditaruh paling atas?
def fizzbuzz(n):
    hasil = []
    for i in range(1, n+1):
        if int(i) % 3 == 0 and int(i) % 5 == 0:
            hasil.append("FizzBuzz")
        elif int(i) % 3 == 0:
            hasil.append("Fizz")
        elif int(i) % 5 == 0:
            hasil.append("Buzz")
        else:
            hasil.append(str(i))
    return hasil


# ------------------------------------------------------------
# 3D. Hitung huruf vokal
# ------------------------------------------------------------
# Hitung berapa huruf vokal (a, i, u, e, o) di dalam teks.
# Huruf besar juga dihitung.
#
# Contoh:
#   hitung_vokal("halo dunia")  -> 5
#   hitung_vokal("PYTHON")      -> 1
#   hitung_vokal("xyz")         -> 0
#
# Langkah:
#   1. Buat penghitung = 0
#   2. Loop setiap huruf di teks
#   3. Ubah huruf jadi kecil dengan huruf.lower()
#   4. Kalau huruf kecil itu ada di "aiueo"  (pakai: if ... in "aiueo":),
#      tambah penghitung dengan 1
#   5. return penghitung
def hitung_vokal(teks: str):
    peghitung = 0
    vokal = "aiueo"
    for huruf in list(teks):
        if huruf.lower() in vokal:
            peghitung += 1
    return peghitung


# Bagian di bawah ini untuk mencoba. Tidak perlu diubah.
if __name__ == "__main__":
    print("hitung_genap([2,4,5])     =", hitung_genap([2, 4, 5]))
    print("angka_terbesar([4,8,1])   =", angka_terbesar([4, 8, 1]))
    print("fizzbuzz(15)              =", fizzbuzz(15))
    print('hitung_vokal("Indonesia") =', hitung_vokal("Indonesia"))
