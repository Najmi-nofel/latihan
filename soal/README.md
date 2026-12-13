# Latihan Dasar Logika

Latihan if/else, loop, list, dan dict dengan Python. Setiap soal berbentuk **function** yang sudah disiapkan namanya. Tugasmu: **isi bagian dalam function-nya**.

## Isi repo
| File | Topik | Isi |
|---|---|---|
| `soal_1_if_else.py` | if / elif / else | genap-ganjil, ongkir, nilai huruf, login |
| `soal_2_loop.py` | for dan while | jumlah 1..n, hitung mundur, faktorial, balik teks |
| `soal_3_loop_if.py` | loop + if | hitung genap, angka terbesar, FizzBuzz, hitung vokal |
| `soal_4_list_dict.py` | list dan dict | cari posisi, hapus duplikat, hitung kemunculan, produk murah |
| `cek.py` | | Pengecek otomatis. Tidak perlu diubah. |

Kerjakan berurutan dari soal 1. Setiap file berisi 4 function.

## Cara mengerjakan satu function
1. Baca penjelasan di atas function: **tugas**, **contoh**, dan **langkah**.
2. Hapus baris `pass`, lalu tulis kodemu mengikuti langkah-langkahnya.
3. Pastikan memakai `return` untuk mengembalikan hasil, **bukan** `print`.
4. Coba jalankan filenya untuk melihat hasilnya:
   ```bash
   python soal_1_if_else.py
   ```
5. Cek apakah sudah benar:
   ```bash
   python cek.py 1
   ```
   Arti hasilnya:
   - `[BENAR]`: function sudah benar untuk semua kasus
   - `[SALAH]`: ada kasus yang hasilnya beda. Lihat "hasilmu" dan "seharusnya"
   - `[ERROR]`: kodenya error. Baca pesan errornya baik-baik
   - `[BELUM]`: function belum dikerjakan

Di Mac, ganti `python` dengan `python3`.

## Cara mengumpulkan (satu file soal = satu PR)
```bash
git switch main
git pull
git switch -c soal-1-if-else

# kerjakan soal_1_if_else.py sampai python cek.py 1 semuanya [BENAR]

git add soal_1_if_else.py
git commit -m "Kerjakan soal 1: if else"
git push -u origin soal-1-if-else
```
Lalu buka GitHub → **Compare & pull request** → isi deskripsinya → **Create pull request**.
Kalau ada komentar review, perbaiki di branch yang sama, lalu commit dan push lagi.

Nama branch untuk soal berikutnya: `soal-2-loop`, `soal-3-loop-if`, `soal-4-list-dict`.

## Aturan
- Jangan mengubah nama function atau isi `cek.py`.
- Pakai `for`, `while`, dan `if`. Jangan pakai jalan pintas seperti `sum()`, `max()`, `[::-1]`, `set()`, atau list comprehension. Aturan lengkapnya ada di atas setiap file.
- Commit boleh lebih dari satu, misalnya satu commit per function. Itu malah bagus.
- Boleh googling dan bertanya. Tapi kamu harus bisa menjelaskan setiap baris kodemu saat review.
- Ada pertanyaan "Pertanyaan: ..." di beberapa soal. Jawab di deskripsi PR.
