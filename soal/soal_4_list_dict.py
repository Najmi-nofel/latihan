# ============================================================
# SOAL 4: LIST DAN DICT
# ============================================================
# Isi setiap function di bawah. Ganti baris "pass" dengan kodemu.
# Aturan: pakai loop dan if. Jangan pakai .index(), set(), Counter,
# atau list comprehension.
#
# Soal-soal ini adalah bentuk paling dasar dari pekerjaan backend:
# mencari data, membersihkan data, menghitung, dan menyaring.
#
# Cara mencoba : python soal_4_list_dict.py
# Cara cek     : python cek.py 4
# ============================================================


# ------------------------------------------------------------
# 4A. Cari posisi
# ------------------------------------------------------------
# Kembalikan POSISI (index) pertama dari target di dalam list.
# Kalau target tidak ada, kembalikan -1.
# Ingat: index di Python mulai dari 0.
#
# Contoh:
#   cari_posisi(["apel", "jeruk", "mangga"], "jeruk")  -> 1
#   cari_posisi(["apel", "jeruk", "apel"], "apel")     -> 0   (yang pertama)
#   cari_posisi(["apel"], "durian")                    -> -1
#
# Langkah:
#   1. Loop memakai posisi: for i in range(len(daftar)):
#   2. Kalau daftar[i] == target, langsung return i
#   3. Kalau loop selesai dan tidak ketemu, return -1
#      (taruh di LUAR loop, bukan di dalam else)
def cari_posisi(daftar, target):
    for i in range(len(daftar)):
        if daftar[i] == target:
            return i
    return -1


# ------------------------------------------------------------
# 4B. Hapus duplikat
# ------------------------------------------------------------
# Kembalikan LIST BARU tanpa data kembar. Urutan tetap seperti aslinya.
#
# Contoh:
#   hapus_duplikat([1, 2, 2, 3, 1])           -> [1, 2, 3]
#   hapus_duplikat(["a", "b", "a"])           -> ["a", "b"]
#   hapus_duplikat([])                        -> []
#
# Langkah:
#   1. Buat list kosong: hasil = []
#   2. Loop setiap item di daftar
#   3. Kalau item BELUM ada di hasil (if item not in hasil:), append ke hasil
#   4. return hasil
def hapus_duplikat(daftar):
    hasil = []
    for item in daftar:
        if item in hasil:
            continue
        hasil.append(item)
    return hasil


# ------------------------------------------------------------
# 4C. Hitung kemunculan
# ------------------------------------------------------------
# Hitung berapa kali setiap item muncul. Kembalikan DICT:
# key = item, value = berapa kali muncul.
#
# Contoh:
#   hitung_kemunculan(["kopi", "teh", "kopi", "susu", "kopi"])
#       -> {"kopi": 3, "teh": 1, "susu": 1}
#   hitung_kemunculan([]) -> {}
#
# Langkah:
#   1. Buat dict kosong: hasil = {}
#   2. Loop setiap item
#   3. Kalau item belum ada di dict (if item not in hasil:), isi dulu: hasil[item] = 0
#   4. Tambah 1: hasil[item] = hasil[item] + 1
#   5. return hasil
#   Pertanyaan: error apa yang muncul kalau langkah 3 dihapus?
def hitung_kemunculan(daftar):
    hasil = {}
    for item in daftar:
        if item not in hasil.keys():
            hasil[item] = 0
        hasil[item] += 1
    return hasil


# ------------------------------------------------------------
# 4D. Produk murah
# ------------------------------------------------------------
# Setiap produk berbentuk dict, contoh:
#   {"nama": "Roti", "harga": 5000}
# Kembalikan LIST NAMA produk yang harganya DI BAWAH batas.
#
# Contoh:
#   produk = [
#       {"nama": "Roti",  "harga": 5000},
#       {"nama": "Susu",  "harga": 8000},
#       {"nama": "Keju",  "harga": 30000},
#   ]
#   nama_produk_murah(produk, 10000) -> ["Roti", "Susu"]
#   nama_produk_murah(produk, 5000)  -> []       (5000 tidak di bawah 5000)
#
# Langkah:
#   1. Buat list kosong: hasil = []
#   2. Loop setiap produk di daftar_produk
#   3. Ambil harganya: produk["harga"]
#   4. Kalau harga < batas, append produk["nama"] ke hasil
#   5. return hasil
#
# Kenapa penting: nanti di database, ini sama dengan
#   SELECT nama FROM produk WHERE harga < 10000;
def nama_produk_murah(daftar_produk: list[dict], batas):
    hasil = []
    for items in daftar_produk:
        if items["harga"] < batas:
            hasil.append(items["nama"])
    return hasil


# Bagian di bawah ini untuk mencoba. Tidak perlu diubah.
if __name__ == "__main__":
    print("cari_posisi        =", cari_posisi(["a", "b", "c"], "c"))
    print("hapus_duplikat     =", hapus_duplikat([5, 5, 6, 5, 7]))
    print("hitung_kemunculan  =", hitung_kemunculan(["x", "y", "x"]))
    print("nama_produk_murah  =", nama_produk_murah(
        [{"nama": "Roti", "harga": 5000}, {"nama": "Keju", "harga": 30000}], 10000))
