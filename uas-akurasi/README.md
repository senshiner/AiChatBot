# Pengujian Akurasi AiChatBot

Hasil sementara UAS Kecerdasan Buatan, sesuai instruksi dosen.
Kelompok ini berisi dua orang, jadi peran perhitungan manual dan
peran akurasi-validasi digabung dipegang satu orang. Poin utama project ini adalah AiChatBot, sedangkan
deteksi gambar adalah fitur tambahan di dalam aplikasinya. Karena itu
pengujian akurasi dilakukan pada dua bagian:

1. Akurasi jawaban AiChatBot, sebagai pengujian utama.
2. Akurasi fitur deteksi gambar, sebagai pengujian fitur tambahan.

## Pembagian kerja

1. Orang pertama, perhitungan manual serta akurasi dan validasi
   dengan sistem: menjalankan pengujian di AiChatBot, mencatat
   hasilnya ke CSV, menghitung akurasi secara manual memakai formula
   masing-masing pengujian, lalu memvalidasi hasilnya dengan keluaran
   sistem AiChatBot.
2. Orang kedua, implementasi model dengan coding: membuat dan
   menjalankan codingan akurasi (`2-hitung_akurasi_chatbot.py` dan
   `2-hitung_akurasi_gambar.py`), lalu menjelaskan syntax dan tahap-tahapnya.

Hasil perhitungan manual, hasil validasi sistem, dan hasil codingan
harus sama.

Angka di awal nama file menunjukkan pemiliknya: file berawalan `1-`
dipelajari orang 1, file berawalan `2-` dipelajari orang 2. Tanda
**[Orang 1]** dan **[Orang 2]** di bawah menunjukkan bagian yang
harus dipelajari masing-masing orang.

## Pengujian utama: akurasi jawaban AiChatBot

Siapkan 20 pertanyaan yang jawaban benarnya sudah diketahui. Setiap
pertanyaan diajukan ke AiChatBot, lalu jawabannya dicatat dan dinilai
BENAR atau SALAH dengan membandingkannya terhadap jawaban yang
diharapkan. Penilaian dilakukan manusia karena jawaban chatbot
bersifat generatif, sehingga tidak bisa dinilai hanya dari kesamaan
teks persis.

Data dicatat pada `hasil_uji_chatbot.csv` dengan kolom
`nomor,kategori,pertanyaan,jawaban_diharapkan,jawaban_chatbot,penilaian`.
Template-nya ada di `1-template_hasil_uji_chatbot.csv`.

**[Orang 1]** Perhitungan manual:

```text
Akurasi jawaban = jumlah jawaban benar / total pertanyaan x 100%
```

Contoh pada `1-contoh_hasil_uji_chatbot.csv` (contoh angka, bukan hasil uji
sebenarnya): 8 benar dari 10 pertanyaan, sehingga akurasinya
8/10 x 100% = 80,00%.

**[Orang 2]** Codingan:

```bash
python 2-hitung_akurasi_chatbot.py hasil_uji_chatbot.csv
```

Tahap-tahapnya: membaca CSV, memeriksa penilaian tiap baris,
menghitung jumlah BENAR dan SALAH, lalu menghitung akurasinya.

## Pengujian fitur tambahan: akurasi deteksi gambar

Objek uji adalah fitur Deteksi AI di AiChatBot
(`POST /api/ai/detect`, score dari Sightengine). Jangan memakai mode
demo karena score-nya acak.

Data uji sementara: 20 gambar berlabel jelas, terdiri dari 10 gambar
hasil AI dan 10 foto asli. Score dicatat pada `hasil_uji_gambar.csv` dengan
kolom `nama_file,label_asli,score`. Template-nya ada di
`1-template_hasil_uji_gambar.csv`.

Prediksi mengikuti tampilan aplikasi:

- score >= 70: AI
- score 40-69: Meragukan
- score < 40: Asli

**[Orang 1]** Perhitungan manual memakai confusion matrix: TP (AI terdeteksi AI),
TN (asli terdeteksi asli), FP (asli terdeteksi AI), FN (AI
terdeteksi asli), dan jumlah Meragukan.

```text
Akurasi ketat = (TP + TN) / total data x 100%
```

Hasil Meragukan dihitung tidak benar karena sistem tidak memberi
keputusan yang tegas. Aturan ini disepakati sebelum pengujian dan
tidak diubah setelah melihat hasil.

Contoh pada `1-contoh_hasil_uji_gambar.csv` (contoh angka, bukan hasil uji
sebenarnya): TP=8, TN=9, FP=1, FN=1, Meragukan=1, sehingga akurasi
ketatnya (8+9)/20 x 100% = 85,00%.

**[Orang 2]** Codingan:

```bash
python 2-hitung_akurasi_gambar.py hasil_uji_gambar.csv
```

Tahap-tahapnya: membaca CSV, menentukan prediksi dari score dengan
batas 70 dan 40, membandingkan prediksi dengan label asli,
menghitung TP, TN, FP, FN, dan Meragukan, lalu menghitung akurasi
ketat sebagai angka utama serta akurasi tegas sebagai pembanding.

## Isi folder

- **[Orang 1]** `1-template_hasil_uji_chatbot.csv`: template 20 pertanyaan uji chatbot.
- **[Orang 1]** `1-contoh_hasil_uji_chatbot.csv`: contoh angka akurasi jawaban chatbot.
- **[Orang 2]** `2-hitung_akurasi_chatbot.py`: codingan akurasi jawaban chatbot.
- **[Orang 1]** `1-template_hasil_uji_gambar.csv`: template pencatatan 20 gambar uji.
- **[Orang 1]** `1-contoh_hasil_uji_gambar.csv`: contoh angka akurasi deteksi gambar.
- **[Orang 2]** `2-hitung_akurasi_gambar.py`: codingan akurasi deteksi gambar.
