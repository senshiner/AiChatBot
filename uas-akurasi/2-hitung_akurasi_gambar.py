"""Hitung akurasi fitur Deteksi AI pada AiChatBot.

Input : file CSV dengan kolom nama_file,label_asli,score
        label_asli berisi AI atau ASLI, score berisi angka 0-100.
Output: confusion matrix dan akurasi.

Aturan prediksi mengikuti tampilan AiChatBot:
score >= 70  -> AI
score < 40   -> ASLI
40-69        -> MERAGUKAN

Cara pakai:
    python 2-hitung_akurasi_gambar.py hasil_uji_gambar.csv
"""

import csv
import sys


def prediksi(score):
    if score >= 70:
        return "AI"
    if score < 40:
        return "ASLI"
    return "MERAGUKAN"


def main():
    nama_file = sys.argv[1] if len(sys.argv) > 1 else "hasil_uji_gambar.csv"

    tp = tn = fp = fn = meragukan = 0
    total = 0

    with open(nama_file, newline="", encoding="utf-8") as f:
        for baris in csv.DictReader(f):
            label = baris["label_asli"].strip().upper()
            score = float(baris["score"])
            hasil = prediksi(score)
            total += 1

            print(f"{baris['nama_file']}: label={label} score={score:g} prediksi={hasil}")

            if hasil == "MERAGUKAN":
                meragukan += 1
            elif label == "AI" and hasil == "AI":
                tp += 1
            elif label == "ASLI" and hasil == "ASLI":
                tn += 1
            elif label == "ASLI" and hasil == "AI":
                fp += 1
            elif label == "AI" and hasil == "ASLI":
                fn += 1

    benar = tp + tn
    tegas = total - meragukan

    print()
    print(f"TP (AI terdeteksi AI)       : {tp}")
    print(f"TN (asli terdeteksi asli)   : {tn}")
    print(f"FP (asli terdeteksi AI)     : {fp}")
    print(f"FN (AI terdeteksi asli)     : {fn}")
    print(f"Meragukan (score 40-69)     : {meragukan}")
    print(f"Total data                  : {total}")
    print()
    print(f"Akurasi ketat   = (TP+TN)/total = ({tp}+{tn})/{total} = {benar / total * 100:.2f}%")
    if tegas > 0:
        print(f"Akurasi tegas   = (TP+TN)/(total-meragukan) = {benar}/{tegas} = {benar / tegas * 100:.2f}%")


if __name__ == "__main__":
    main()
