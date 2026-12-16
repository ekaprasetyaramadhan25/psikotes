# Simulasi Psikotes (CBT)

Website latihan psikotes berbasis browser, tanpa build step dan tanpa backend. Semua progres disimpan di
`localStorage` browser. Ini latihan mandiri, bukan situs resmi penyelenggara seleksi.

## Isi

Tujuh subtes. Setiap kali tes dimulai, soalnya diambil acak dari bank soal dan urutannya juga acak.

| Subtes | Bank soal | Diambil per tes | Waktu |
|---|---|---|---|
| 1. Rotasi Huruf F & R | 240 | 40 | 8 menit |
| 2. Hitung Pecahan | 200 | 20 | 5 menit |
| 3. Selisih Angka | 210 | 30 | 4 menit |
| 4. Selisih Huruf | 210 | 30 | 4 menit |
| 5. Penalaran Verbal | 411 | 30 (8 sinonim, 8 antonim, 7 analogi, 7 kesimpulan) | 10 menit |
| 6. Deret Angka & Huruf | 300 (220 angka, 80 huruf) | 20 (14 angka, 6 huruf) | 8 menit |
| 7. Bangun Ruang | 290 | 20 (6 kubus dari jaring, 4 hitung kubus, 2 lengkapi balok, 2 jaring sah, 2 dadu, 2 kubus dicat, 2 luas/volume) | 10 menit |

Fitur: tryout lengkap atau latihan per subtes, timer per subtes, tanda ragu-ragu, navigasi nomor soal,
pintasan keyboard (A–D, ← →), hasil per subtes, pembahasan, dan riwayat skor.

## Struktur

| Path | Isi |
|---|---|
| `website/` | Situs statis yang di-deploy (`index.html`, `app.js`, `style.css`, `soal3.js`, `img/p3/`) |
| `tools/buat_paket3.py` | Membuat `soal3.js` dan gambar rotasi huruf |
| `tools/pecahan.py` | Generator soal hitung pecahan |
| `tools/selisih.py` | Generator soal selisih angka dan huruf |
| `tools/verbal.py` | Daftar kata dan template soal penalaran verbal |
| `tools/deret.py` | Generator soal deret angka (11 jenis pola) |
| `tools/bangun_ruang.py` | Generator soal dan gambar bangun ruang |
| `vercel.json` | Konfigurasi Vercel: menyajikan folder `website/` tanpa build |

## Menjalankan di komputer

```
python -m http.server 8765 --directory website
```

Lalu buka http://localhost:8765.

## Membuat ulang bank soal

```
python tools/buat_paket3.py
```

Ukuran bank dan jumlah soal per tes diatur lewat argumen `n` dan `draw` di `main()` pada `tools/buat_paket3.py`.
Skrip ini memastikan tidak ada soal kembar dan setiap kunci jawaban benar.

Untuk memeriksa ulang seluruh bank soal (kunci pecahan dan selisih dihitung ulang, pembahasan dicocokkan
dengan kunci, gambar dicek keberadaannya):

```
node tools/cek_paket3.js
```

## Deploy

Repository ini siap di-deploy ke Vercel tanpa pengaturan tambahan, karena `vercel.json` sudah menentukan
folder `website/` sebagai output.
