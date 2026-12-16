"""Hitung akurasi jawaban AiChatBot.

Input : file CSV dengan kolom
        nomor,kategori,pertanyaan,jawaban_diharapkan,jawaban_chatbot,penilaian
        penilaian berisi BENAR atau SALAH, ditentukan dengan membandingkan
        jawaban chatbot terhadap jawaban yang diharapkan.
Output: jumlah jawaban benar, salah, dan akurasi dalam persen.

Penilaian dilakukan manusia karena jawaban chatbot bersifat generatif,
sehingga tidak bisa dinilai hanya dari kesamaan teks persis.
"""

import csv
import sys


def main():
    if len(sys.argv) != 2:
        print("Pakai: python hitung_akurasi_chatbot.py contoh_hasil_uji_chatbot.csv")
        print("   atau: python hitung_akurasi_chatbot.py template_hasil_uji_chatbot.csv")
        return 1

    benar = 0
    salah = 0

    with open(sys.argv[1], newline="", encoding="utf-8") as berkas:
        for baris in csv.DictReader(berkas):
            penilaian = (baris.get("penilaian") or "").strip().upper()
            if not penilaian:
                continue
            if penilaian not in ("BENAR", "SALAH"):
                print(f"Penilaian tidak dikenal: {penilaian}")
                return 1
            print(f"{baris['nomor']}. {baris['pertanyaan']} -> {penilaian}")
            if penilaian == "BENAR":
                benar += 1
            else:
                salah += 1

    total = benar + salah
    if total == 0:
        print("Tidak ada baris yang sudah dinilai.")
        return 1

    print()
    print(f"Jawaban benar : {benar}")
    print(f"Jawaban salah : {salah}")
    print(f"Total data    : {total}")
    print(f"Akurasi       = {benar}/{total} x 100% = {benar / total * 100:.2f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
