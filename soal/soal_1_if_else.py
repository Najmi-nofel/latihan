# ============================================================
# SOAL 1: IF / ELIF / ELSE
# ============================================================
# Isi setiap function di bawah. Ganti baris "pass" dengan kodemu.
# Setiap function harus memakai "return" untuk mengembalikan hasil
# (bukan print).
#
# Cara mencoba : python soal_1_if_else.py
# Cara cek     : python cek.py 1
# (Di Mac pakai python3)
# ============================================================


# ------------------------------------------------------------
# 1A. Genap atau ganjil
# ------------------------------------------------------------
# Kembalikan teks "genap" kalau angka habis dibagi 2,
# dan "ganjil" kalau tidak.
#
# Contoh:
#   genap_ganjil(4)  -> "genap"
#   genap_ganjil(7)  -> "ganjil"
#   genap_ganjil(0)  -> "genap"
#
# Langkah:
#   1. Hitung sisa bagi angka dengan 2 memakai operator %
#      (contoh: 7 % 2 hasilnya 1, 4 % 2 hasilnya 0)
#   2. Kalau sisanya 0, return "genap"
#   3. Selain itu (else), return "ganjil"
def genap_ganjil(angka):
    if angka % 2 == 0:
        return "genap"
    return "ganjil"


# ------------------------------------------------------------
# 1B. Ongkos kirim
# ------------------------------------------------------------
# Toko online memberi gratis ongkir untuk belanja minimal 100.000.
# Di bawah itu, ongkirnya 15.000.
# Kembalikan besar ongkirnya (angka).
#
# Contoh:
#   ongkir(150000) -> 0
#   ongkir(100000) -> 0       (pas 100.000 sudah gratis)
#   ongkir(99999)  -> 15000
#
# Langkah:
#   1. Kalau total_belanja lebih besar ATAU SAMA DENGAN 100000 (>=), return 0
#   2. Selain itu, return 15000


def ongkir(total_belanja):
    if total_belanja >= 100000:
        return 0
    return 15000


# ------------------------------------------------------------
# 1C. Nilai huruf
# ------------------------------------------------------------
# Ubah nilai angka (0-100) menjadi huruf:
#   85 - 100 -> "A"
#   70 - 84  -> "B"
#   55 - 69  -> "C"
#   0  - 54  -> "D"
# Kalau nilai di bawah 0 atau di atas 100, kembalikan "tidak valid".
#
# Contoh:
#   nilai_huruf(90)  -> "A"
#   nilai_huruf(85)  -> "A"
#   nilai_huruf(70)  -> "B"
#   nilai_huruf(10)  -> "D"
#   nilai_huruf(101) -> "tidak valid"
#   nilai_huruf(-5)  -> "tidak valid"
#
# Langkah:
#   1. CEK YANG TIDAK VALID DULU: kalau nilai < 0 atau nilai > 100,
#      return "tidak valid". (pakai kata "or")
#   2. Lalu cek dari yang paling tinggi: if nilai >= 85 -> "A"
#   3. elif nilai >= 70 -> "B"
#   4. elif nilai >= 55 -> "C"
#   5. else -> "D"
#   Pertanyaan: kenapa urutannya harus dari yang paling tinggi?
#   jawab: karena python membaca code dari paling atas baris perbaris, jika pakai > angak kecil dulu maka otomatis akan true sehingga berpeluang menghasilkan bug seperti nilai_huruf(90)  -> "c", dan code tidak mendeteksi adanya error karena logikanya benar.
def nilai_huruf(nilai):
    if nilai < 0 or nilai > 100:
        return "tidak valid"
    elif nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 55:
        return "C"
    return "D"


# ------------------------------------------------------------
# 1D. Login sederhana
# ------------------------------------------------------------
# Hanya ada satu akun: username "admin" dengan password "rahasia".
# Kembalikan:
#   "username tidak ditemukan"  kalau username bukan "admin"
#   "password salah"            kalau username benar tapi password salah
#   "login berhasil"            kalau dua-duanya benar
#
# Contoh:
#   login("admin", "rahasia") -> "login berhasil"
#   login("admin", "12345")   -> "password salah"
#   login("budi", "rahasia")  -> "username tidak ditemukan"
#
# Langkah:
#   1. Cek username dulu. Kalau username != "admin", return "username tidak ditemukan"
#   2. Kalau sampai di sini, username pasti benar. Cek password-nya.
#      Kalau password != "rahasia", return "password salah"
#   3. Kalau lolos semua, return "login berhasil"
#
# Kenapa penting: di backend, kasus gagal ini nanti dibalas dengan
# status 401 Unauthorized. Pola "cek yang gagal dulu, lalu return"
# akan sering kamu pakai.
def login(username, password):
    if username != "admin":
        return "username tidak ditemukan"
    elif password != "rahasia":
        return "password salah"
    else:
        return "login berhasil"


# Bagian di bawah ini untuk mencoba. Tidak perlu diubah.
if __name__ == "__main__":
    print("genap_ganjil(7)       =", genap_ganjil(7))
    print("ongkir(99999)         =", ongkir(99999))
    print("nilai_huruf(72)       =", nilai_huruf(72))
    print('login("admin","123")  =', login("admin", "123"))
