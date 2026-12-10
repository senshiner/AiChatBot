# Pengujian Akurasi AiChatBot

Hasil sementara UAS Kecerdasan Buatan, sesuai instruksi dosen: satu tim
berisi tiga orang dengan pembagian kerja berikut.

## Pembagian kerja

1. Orang pertama, implementasi akurasi: menjalankan fitur Deteksi AI
   AiChatBot ke semua gambar uji dan mencatat score ke CSV.
2. Orang kedua, perhitungan manual: menghitung akurasi dari tabel yang
   sama memakai confusion matrix.
3. Orang ketiga, codingan akurasi: menjalankan `hitung_akurasi.py`
   dan menjelaskan tahap-tahapnya.

Hasil perhitungan manual dan hasil codingan harus sama.

## Objek dan data uji

Objek uji adalah fitur Deteksi AI di AiChatBot
(`POST /api/ai/detect`, score dari Sightengine). Jangan memakai mode
demo karena score-nya acak.

Data uji sementara: 20 gambar berlabel jelas, terdiri dari 10 gambar
hasil AI dan 10 foto asli. Score dicatat pada `hasil_uji.csv` dengan
kolom `nama_file,label_asli,score`. Template-nya ada di
`hasil_uji_template.csv`.

Prediksi mengikuti tampilan aplikasi:

- score >= 70: AI
- score 40-69: Meragukan
- score < 40: Asli

## Perhitungan manual

Dari label asli dan prediksi, hitung:

- TP: gambar AI terdeteksi AI
- TN: foto asli terdeteksi asli
- FP: foto asli terdeteksi AI
- FN: gambar AI terdeteksi asli
- Meragukan: score 40-69

Akurasi utama yang dipakai adalah akurasi ketat:

```text
Akurasi ketat = (TP + TN) / total data x 100%
```

Hasil Meragukan dihitung tidak benar karena sistem tidak memberi
keputusan yang tegas. Aturan ini disepakati sebelum pengujian dan
tidak diubah setelah melihat hasil.

Contoh pada `contoh_hasil.csv` (contoh angka, bukan hasil uji
sebenarnya): TP=8, TN=9, FP=1, FN=1, Meragukan=1, sehingga akurasi
ketatnya (8+9)/20 x 100% = 85,00%.

## Codingan akurasi

Jalankan:

```bash
python hitung_akurasi.py hasil_uji.csv
```

Tahap-tahapnya:

1. Membaca CSV berisi nama file, label asli, dan score.
2. Menentukan prediksi dari score dengan batas 70 dan 40.
3. Membandingkan prediksi dengan label asli.
4. Menghitung TP, TN, FP, FN, dan jumlah Meragukan.
5. Menghitung akurasi ketat sebagai angka utama, serta akurasi tegas
   (Meragukan dikeluarkan dari penyebut) sebagai pembanding.

## Isi folder

- `PANDUAN.txt`: panduan singkat pembagian kerja dan tahap pengujian.
- `hasil_uji_template.csv`: template pencatatan 20 gambar uji.
- `contoh_hasil.csv`: contoh angka untuk memeriksa hitungan.
- `hitung_akurasi.py`: codingan perhitungan akurasi.
