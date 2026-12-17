# Hasil Akurasi AiChatBot — Orang 2

Pembagian kerja: Haidar (Orang 1) implementasi dan menghitung akurasi,
Senshiner (Orang 2) mencari dan membuat kodingan akurasi.

## Referensi rumus akurasi

Referensi dari materi yang pernah diberikan:

1. Materi Algoritma NLP & LLM (`Materi_Algoritma_NLP_LLM__1.pptx`),
   slide Studi Kasus: Chatbot Layanan Akademik, menyebut evaluasi
   chatbot dilakukan dengan:

   > "Evaluasi dengan akurasi jawaban, waktu respons, dan kepuasan pengguna."

   AiChatBot adalah chatbot berbasis LLM, jadi evaluasinya memakai
   akurasi jawaban seperti pada materi tersebut.

2. Materi Kecerdasan Buatan Delta Rule pada Perceptron
   (`Delta_Rule_pada_Perceptron_Pertemuan_14-15_AI.pdf`) menyebut
   tujuan pembelajaran:

   > "Menghitung akurasi model untuk mengevaluasi hasil pelatihan."

Kedua materi tersebut tidak menuliskan rumus akurasi secara eksplisit.
Rumus yang dipakai adalah definisi akurasi jawaban, yaitu persentase
jawaban benar dari seluruh pertanyaan uji:

```text
Akurasi = Jumlah jawaban BENAR / Total pertanyaan x 100%
```

## Kodingan

Program `hitung_akurasi_chatbot.py` membaca file CSV hasil pengujian
dari Orang 1, menghitung jumlah penilaian `BENAR` dan `SALAH`, lalu
menghitung akurasinya dengan rumus di atas.

Cara menjalankan dari folder `uas-akurasi`:

```bash
python hitung_akurasi_chatbot.py template_hasil_uji_chatbot.csv
```

## Hasil program

Data uji dari Orang 1: 20 pertanyaan.

```text
Jawaban benar : 18
Jawaban salah : 2
Total data    : 20
Akurasi       = 18/20 x 100% = 90.00%
```

## Pencocokan hitungan manual

Hitungan manual Orang 1 di kertas:

```text
Akurasi = 18 / 20 x 100%
        = 0,9 x 100%
        = 90%
```

Hasil program (90,00%) sama dengan hitungan manual (90%),
jadi perhitungan akurasinya valid.

## Kesimpulan

Dari 20 pertanyaan uji, AiChatBot menjawab benar 18 pertanyaan dan
salah 2 pertanyaan, sehingga akurasi jawabannya 90%. Dua jawaban salah
berada pada pertanyaan pembuktian formal tentang halusinasi LLM.
Hasil program dan hitungan manual cocok.
