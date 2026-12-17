# Pengujian Akurasi AiChatBot

Hasil sementara UAS Kecerdasan Buatan, sesuai instruksi dosen.
Kelompok ini berisi dua orang, jadi peran perhitungan manual dan
peran akurasi-validasi digabung dipegang satu orang. Poin utama project ini adalah AiChatBot, sedangkan
deteksi gambar adalah fitur tambahan di dalam aplikasinya. Karena itu
pengujian akurasi dilakukan pada dua bagian:

1. Akurasi jawaban AiChatBot, sebagai pengujian utama.
2. Akurasi fitur deteksi gambar, sebagai pengujian fitur tambahan.

File `contoh_...` berisi data dummy untuk mencoba program. File
`template_...` yang diisi data hasil uji sebenarnya, lalu file
template itu juga yang dijalankan.

## Pembagian kerja

Sesuai arahan dosen: Orang 1 mengimplementasikan dan menghitung
akurasi, Orang 2 mencari codingan akurasinya beserta tahap-tahapnya.
Di folder ini Orang 1 disebut Orang A dan Orang 2 disebut Orang B.

**Orang A (Orang 1): implementasi dan menghitung akurasi**

1. Siapkan 20 pertanyaan uji beserta kunci jawaban BENAR/SALAH.
2. Kirim pertanyaan satu per satu ke AiChatBot.
3. Catat jawaban chatbot apa adanya ke tabel/CSV.
4. Beri penilaian BENAR jika jawaban sesuai kunci, SALAH jika tidak sesuai.
5. Hitung manual di kertas jumlah BENAR dan SALAH.
6. Hitung manual akurasi chatbot di kertas: jumlah BENAR / 20 x 100%.
7. Siapkan 20 gambar uji berlabel AI/ASLI, jalankan fitur deteksi
   gambar AiChatBot, dan catat score tiap gambar ke tabel/CSV.
8. Hitung manual di kertas confusion matrix deteksi gambar
   (TP, TN, FP, FN, Meragukan) dan akurasi ketatnya:
   (TP + TN) / 20 x 100%.
9. Serahkan kedua hasil pengujian dan kertas hitungan manual ke Orang B.

**Orang B (Orang 2): mencari dan membuat codingan akurasi**

1. Cari referensi rumus dan cara menghitung akurasi.
2. Buat dua program berdasarkan rumus akurasi:
   `hitung_akurasi_chatbot.py` untuk akurasi jawaban chatbot dan
   `hitung_akurasi_gambar.py` untuk akurasi deteksi gambar.
3. Terima tabel hasil pengujian dan hitungan manual dari Orang A.
4. Masukkan data ke kedua program dan jalankan.
5. Catat hasil akurasi dari kedua program.
6. Cocokkan hasil kedua program dengan hitungan manual Orang A. Jika
   berbeda, periksa ulang datanya.
7. Jelaskan tahapan codingan kedua program dan tulis kesimpulan
   hasil akurasinya.

Hasil hitungan manual di kertas dan hasil codingan harus sama.

Tanda **[Orang A]** dan **[Orang B]** di bawah menunjukkan bagian yang
harus dipelajari masing-masing orang.

## Pengujian utama: akurasi jawaban AiChatBot

Siapkan 20 pertanyaan yang jawaban benarnya sudah diketahui. Setiap
pertanyaan diajukan ke AiChatBot, lalu jawabannya dicatat dan dinilai
BENAR atau SALAH dengan membandingkannya terhadap jawaban yang
diharapkan. Penilaian dilakukan manusia karena jawaban chatbot
bersifat generatif, sehingga tidak bisa dinilai hanya dari kesamaan
teks persis.

Data dicatat pada `template_hasil_uji_chatbot.csv` dengan kolom
`nomor,kategori,pertanyaan,jawaban_diharapkan,jawaban_chatbot,penilaian`.
Isi file template itu mengikuti cara pengisian pada file contoh.

**[Orang A]** Perhitungan manual:

```text
Akurasi jawaban = jumlah jawaban benar / total pertanyaan x 100%
```

Contoh pada `contoh_hasil_uji_chatbot.csv` (contoh angka, bukan hasil uji
sebenarnya): 8 benar dari 10 pertanyaan, sehingga akurasinya
8/10 x 100% = 80,00%.

**[Orang B]** Codingan:

```bash
python hitung_akurasi_chatbot.py contoh_hasil_uji_chatbot.csv
python hitung_akurasi_chatbot.py template_hasil_uji_chatbot.csv
```

Tahap-tahapnya: membaca CSV, memeriksa penilaian tiap baris,
menghitung jumlah BENAR dan SALAH, lalu menghitung akurasinya.

## Pengujian fitur tambahan: akurasi deteksi gambar

Objek uji adalah fitur Deteksi AI di AiChatBot
(`POST /api/ai/detect`, score dari Sightengine). Jangan memakai mode
demo karena score-nya acak.

Data uji sementara: 20 gambar berlabel jelas, terdiri dari 10 gambar
hasil AI dan 10 foto asli. Score dicatat pada `template_hasil_uji_gambar.csv` dengan
kolom `nama_file,label_asli,score`. Isi file template itu mengikuti
cara pengisian pada file contoh.

Prediksi mengikuti tampilan aplikasi:

- score >= 70: AI
- score 40-69: Meragukan
- score < 40: Asli

**[Orang A]** Perhitungan manual memakai confusion matrix: TP (AI terdeteksi AI),
TN (asli terdeteksi asli), FP (asli terdeteksi AI), FN (AI
terdeteksi asli), dan jumlah Meragukan.

```text
Akurasi ketat = (TP + TN) / total data x 100%
```

Hasil Meragukan dihitung tidak benar karena sistem tidak memberi
keputusan yang tegas. Aturan ini disepakati sebelum pengujian dan
tidak diubah setelah melihat hasil.

Contoh pada `contoh_hasil_uji_gambar.csv` (contoh angka, bukan hasil uji
sebenarnya): TP=8, TN=9, FP=1, FN=1, Meragukan=1, sehingga akurasi
ketatnya (8+9)/20 x 100% = 85,00%.

**[Orang B]** Codingan:

```bash
python hitung_akurasi_gambar.py contoh_hasil_uji_gambar.csv
python hitung_akurasi_gambar.py template_hasil_uji_gambar.csv
```

Tahap-tahapnya: membaca CSV, menentukan prediksi dari score dengan
batas 70 dan 40, membandingkan prediksi dengan label asli,
menghitung TP, TN, FP, FN, dan Meragukan, lalu menghitung akurasi
ketat sebagai angka utama serta akurasi tegas sebagai pembanding.

## Isi folder

- **[Orang A]** `template_hasil_uji_chatbot.csv`: template 20 pertanyaan uji chatbot.
- **[Orang A]** `contoh_hasil_uji_chatbot.csv`: contoh angka akurasi jawaban chatbot.
- **[Orang B]** `hitung_akurasi_chatbot.py`: codingan akurasi jawaban chatbot.
- **[Orang A]** `template_hasil_uji_gambar.csv`: template pencatatan 20 gambar uji.
- **[Orang A]** `contoh_hasil_uji_gambar.csv`: contoh angka akurasi deteksi gambar.
- **[Orang B]** `hitung_akurasi_gambar.py`: codingan akurasi deteksi gambar.
