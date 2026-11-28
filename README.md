# ByteQuest

ByteQuest adalah game kuis desktop berbahasa Indonesia untuk berlatih mengubah bilangan desimal ke biner dan sebaliknya. Game ini dibuat dengan Python dan Tkinter, jadi kamu bisa memainkannya langsung dari komputer.

## Yang bisa kamu lakukan

- Memainkan tiga level: Pemula (0–15), Menengah (0–255), dan Sulit (0–1023).
- Menjawab 10 soal di setiap level. Ada lima soal desimal ke biner dan lima soal biner ke desimal; urutannya diacak.
- Mendapatkan 10 poin untuk setiap jawaban benar. Jawaban yang salah tetap mengakhiri soal itu, tetapi kamu bisa lanjut bermain.
- Membuka level berikutnya setelah menyelesaikan seluruh soal di level sebelumnya. Tidak ada nilai minimum untuk membuka level.
- Melihat predikat hasil yang sesuai dengan level yang dimainkan.

> Progres permainan hanya tersimpan selama aplikasi masih berjalan.

## Menjalankan game

Pastikan Python 3 terpasang dan Tkinter tersedia. ByteQuest tidak memerlukan package tambahan. Buka terminal di folder project, lalu jalankan:

```bash
python main.py
```

## Cara menjawab

Untuk soal biner, masukkan hanya angka `0` dan `1`. Untuk soal desimal, masukkan angka `0` sampai `9`. Isian kosong atau format yang tidak sesuai tidak akan menghabiskan soal. Setelah mengirim jawaban dengan format yang benar, kamu bisa melihat hasilnya lalu melanjutkan ke soal berikutnya.

## Susunan file

```text
Tugas_Praktikum/
├── main.py                 # Menjalankan aplikasi
├── app.py                  # Tampilan dan interaksi game
├── game_logic.py           # Soal, level, dan perhitungan skor
├── converter.py            # Konversi dan validasi bilangan
├── README.md
└── assets/
    ├── menu_background.png
    └── bytequest_ui_kit.png # Referensi visual
```

## Materi yang digunakan

- **Tkinter dan GUI:** `main.py` membuka jendela aplikasi, sedangkan `app.py` mengatur tampilan, tombol, dan masukan pemain.
- **Perulangan:** `converter.py` memakai perulangan untuk mengonversi bilangan. `game_logic.py` menyiapkan kumpulan soal untuk setiap sesi.
- **Percabangan:** program memeriksa format jawaban, menentukan hasilnya, dan mengatur level yang terbuka.
- **Fungsi dan method:** bagian konversi, validasi, pembuatan soal, pemeriksaan jawaban, dan perpindahan layar dibagi ke fungsi atau method masing-masing.
- **OOP:** class `Question`, `GameSession`, dan `ByteQuestApp` mengelola data serta perilaku soal, sesi permainan, dan aplikasi.
