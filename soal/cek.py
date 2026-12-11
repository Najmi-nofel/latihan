# Pengecek otomatis. TIDAK PERLU DIUBAH.
#
# Cara pakai (di Mac ganti python dengan python3):
#   python cek.py      -> cek semua soal
#   python cek.py 2    -> cek soal 2 saja

import importlib
import sys
import traceback

PRODUK = [
    {"nama": "Roti", "harga": 5000},
    {"nama": "Susu", "harga": 8000},
    {"nama": "Keju", "harga": 30000},
]
FB15 = ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
        "11", "Fizz", "13", "14", "FizzBuzz"]

# nomor soal: (nama file, {nama function: [(argumen, hasil yang diharapkan), ...]})
# Kasus PERTAMA setiap function selalu punya jawaban (bukan None).
SOAL = {
    1: ("soal_1_if_else", {
        "genap_ganjil": [((4,), "genap"), ((7,), "ganjil"), ((0,), "genap"), ((-3,), "ganjil")],
        "ongkir": [((150000,), 0), ((100000,), 0), ((99999,), 15000), ((0,), 15000)],
        "nilai_huruf": [((90,), "A"), ((85,), "A"), ((84,), "B"), ((70,), "B"), ((69,), "C"),
                        ((55,), "C"), ((54,), "D"), ((0,), "D"), ((100,), "A"),
                        ((101,), "tidak valid"), ((-5,), "tidak valid")],
        "login": [(("admin", "rahasia"), "login berhasil"), (("admin", "12345"), "password salah"),
                  (("budi", "rahasia"), "username tidak ditemukan"),
                  (("budi", "salah"), "username tidak ditemukan")],
    }),
    2: ("soal_2_loop", {
        "jumlah_sampai": [((5,), 15), ((1,), 1), ((0,), 0), ((100,), 5050)],
        "hitung_mundur": [((5,), [5, 4, 3, 2, 1]), ((1,), [1]), ((0,), [])],
        "faktorial": [((5,), 120), ((1,), 1), ((0,), 1), ((6,), 720)],
        "balik_teks": [(("halo",), "olah"), (("python",), "nohtyp"), (("a",), "a"), (("",), "")],
    }),
    3: ("soal_3_loop_if", {
        "hitung_genap": [(([1, 2, 3, 4, 6],), 3), (([1, 3, 5],), 0), (([],), 0)],
        "angka_terbesar": [(([3, 9, 2, 7],), 9), (([-5, -2, -9],), -2), (([4],), 4), (([],), None)],
        "fizzbuzz": [((5,), ["1", "2", "Fizz", "4", "Buzz"]), ((15,), FB15), ((1,), ["1"])],
        "hitung_vokal": [(("halo dunia",), 5), (("PYTHON",), 1), (("xyz",), 0), (("",), 0)],
    }),
    4: ("soal_4_list_dict", {
        "cari_posisi": [((["apel", "jeruk", "mangga"], "jeruk"), 1),
                        ((["apel", "jeruk", "apel"], "apel"), 0),
                        ((["apel"], "durian"), -1), (([], "apel"), -1)],
        "hapus_duplikat": [(([1, 2, 2, 3, 1],), [1, 2, 3]), ((["a", "b", "a"],), ["a", "b"]), (([],), [])],
        "hitung_kemunculan": [((["kopi", "teh", "kopi", "susu", "kopi"],), {"kopi": 3, "teh": 1, "susu": 1}),
                              (([],), {})],
        "nama_produk_murah": [((PRODUK, 10000), ["Roti", "Susu"]), ((PRODUK, 5000), []),
                              ((PRODUK, 100000), ["Roti", "Susu", "Keju"])],
    }),
}


def tampil_argumen(args):
    return ", ".join(repr(a) for a in args)


def cek_soal(nomor):
    nama_file, daftar_fungsi = SOAL[nomor]
    print("=== Soal %d (%s.py) ===" % (nomor, nama_file))
    total_kasus = sum(len(k) for k in daftar_fungsi.values())
    try:
        modul = importlib.import_module(nama_file)
    except Exception:
        print("  [ERROR] File %s.py tidak bisa dibaca. Pesan error:" % nama_file)
        print("  " + traceback.format_exc().strip().splitlines()[-1])
        print()
        return 0, total_kasus

    benar = 0
    for nama_fungsi, kasus in daftar_fungsi.items():
        fungsi = getattr(modul, nama_fungsi, None)
        if fungsi is None:
            print("  [ERROR] function %s tidak ditemukan (namanya jangan diubah)" % nama_fungsi)
            continue
        # Kasus pertama selalu punya jawaban. Kalau hasilnya None, berarti belum dikerjakan.
        try:
            if fungsi(*kasus[0][0]) is None:
                print("  [BELUM] %s belum dikerjakan (masih pass atau lupa return)" % nama_fungsi)
                continue
        except Exception:
            pass  # errornya ditampilkan di bawah

        benar_fungsi = 0
        for args, harapan in kasus:
            panggilan = "%s(%s)" % (nama_fungsi, tampil_argumen(args))
            try:
                hasil = fungsi(*args)
            except Exception as e:
                print("  [ERROR] %s -> %s: %s" % (panggilan, type(e).__name__, e))
                continue
            if hasil == harapan:
                benar_fungsi += 1
            else:
                print("  [SALAH] %s" % panggilan)
                print("          hasilmu    : %r" % (hasil,))
                print("          seharusnya : %r" % (harapan,))
        if benar_fungsi == len(kasus):
            print("  [BENAR] %s (%d kasus)" % (nama_fungsi, len(kasus)))
        benar += benar_fungsi
    print("  %d dari %d kasus benar" % (benar, total_kasus))
    print()
    return benar, total_kasus


def main():
    if len(sys.argv) > 1:
        try:
            nomor = int(sys.argv[1])
        except ValueError:
            nomor = 0
        if nomor not in SOAL:
            print("Nomor soal harus 1 sampai 4. Contoh: python cek.py 2")
            return
        daftar = [nomor]
    else:
        daftar = sorted(SOAL)

    total_benar = total = 0
    for nomor in daftar:
        b, t = cek_soal(nomor)
        total_benar += b
        total += t
    if len(daftar) > 1:
        print("TOTAL: %d dari %d kasus benar" % (total_benar, total))


if __name__ == "__main__":
    main()
