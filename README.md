# Daunku — Sistem Pakar Diagnosis Kesehatan Tanaman Hias

Proyek UAS **Kecerdasan Buatan** · Fakultas Ilmu Komputer, Universitas Pamulang · Kategori **A. Sistem Pakar Cerdas**

| Identitas | Keterangan |
|---|---|
| Nama | DAVINA AURALIA FAHTUR SALSABIL |
| NIM | 241011403320 |
| Kelas | 05TPLP013/V.410 |
| Dosen pengampu | HARDIANSYAH S.Kom., M.M., M.Kom |

## Deskripsi

Daunku membantu menduga penyebab masalah pada tanaman hias dari gejala yang diamati pengguna. Aplikasi menampilkan diagnosis berperingkat, tingkat keyakinan, aturan yang aktif, jejak inferensi langkah demi langkah, dan saran perawatan.

## Metode AI

Dua mekanisme penalaran yang saling melengkapi:

1. **Forward chaining** — dimulai dari gejala, memicu aturan JIKA–MAKA secara bertahap. Hasil aturan tingkat 1 (kondisi antara, misalnya "media kelebihan air") menjadi fakta bagi aturan tingkat 2 (diagnosis).
2. **Certainty Factor (CF)** — setiap fakta memiliki derajat keyakinan 0–1.
   - CF premis = min(CF semua premis)
   - CF aturan = CF premis × CF pakar
   - CF gabungan = CF_lama + CF_baru × (1 − CF_lama)

Nilai CF pakar ditetapkan pengembang berdasarkan literatur dan pertimbangan, dan belum divalidasi pakar hortikultura. Aplikasi ini adalah prototipe akademik.

## Fitur

- Beranda dengan petunjuk penggunaan
- Form konsultasi dengan validasi (nama, minimal 2 gejala, gejala bertentangan, rentang nilai)
- Hasil: diagnosis utama, semua kemungkinan, saran perawatan, aturan aktif, tabel jejak inferensi dengan rumus CF
- Halaman **Basis Pengetahuan** (seluruh gejala, aturan, kesimpulan)
- Halaman **Uji Skenario** (9 skenario, hasil diharapkan vs aktual), contoh kasus, dan tombol konsultasi baru untuk menjalankan ulang
- Tanpa pustaka eksternal; berjalan offline

## Cara menjalankan

1. Unduh atau *clone* repositori ini.
2. Buka berkas `index.html` pada peramban (Chrome, Edge, Firefox). Tidak perlu instalasi.
3. Alternatif: `python -m http.server 8000`, lalu buka http://localhost:8000.

Pengujian otomatis (butuh Node.js):

```bash
node tests/run-tests.js
```

Hasil terakhir: **9/9 skenario lulus.**

## Struktur proyek

```
.
├── index.html          # kerangka aplikasi
├── css/style.css       # gaya dan palet warna
├── js/
│   ├── knowledge.js    # basis pengetahuan (gejala, aturan, kesimpulan)
│   ├── engine.js       # mesin inferensi: validasi, forward chaining, CF
│   ├── scenarios.js    # skenario uji
│   └── app.js          # antarmuka
├── tests/run-tests.js  # pengujian otomatis
└── docs/               # laporan dan gambar (tangkapan layar, diagram)
```

## Basis pengetahuan

**14 gejala**

| Kode | Gejala |
|---|---|
| G01 | Daun menguning (terutama daun bagian bawah) |
| G02 | Ujung atau tepi daun cokelat dan kering |
| G03 | Bercak cokelat atau hitam di permukaan daun |
| G04 | Lapisan serbuk putih seperti tepung di permukaan daun |
| G05 | Media tanam selalu basah atau becek |
| G06 | Pangkal batang lunak dan berbau busuk |
| G07 | Daun layu padahal media tanam lembap |
| G08 | Daun layu dan media tanam kering |
| G09 | Bintik halus atau jaring tipis di sisi bawah daun |
| G10 | Serangga kecil seperti kapas putih menempel di batang atau ketiak daun |
| G11 | Pertumbuhan lambat dan warna daun pucat |
| G12 | Daun rontok |
| G13 | Cairan lengket pada daun atau batang |
| G14 | Daun menggulung atau keriting |

**3 kondisi antara dan 7 kesimpulan**

| Kode | Nama |
|---|---|
| C1 | Media tanam kelebihan air (kondisi antara) |
| C2 | Gangguan pada perakaran (kondisi antara) |
| C3 | Aktivitas hama penghisap cairan (kondisi antara) |
| P01 | Busuk akar |
| P02 | Embun tepung (powdery mildew) |
| P03 | Tungau laba-laba |
| P04 | Kutu putih (mealybug) |
| P05 | Kekurangan air |
| P06 | Bercak daun (leaf spot) |
| P07 | Kekurangan cahaya atau nutrisi |

**18 aturan**

| Aturan | JIKA (semua terpenuhi) | MAKA | CF pakar |
|---|---|---|---|
| R01 | G05 Media tanam selalu basah atau becek **DAN** G01 Daun menguning (terutama daun bagian bawah) | C1 Media tanam kelebihan air | 0,8 |
| R02 | G07 Daun layu padahal media tanam lembap **DAN** G05 Media tanam selalu basah atau becek | C2 Gangguan pada perakaran | 0,7 |
| R03 | G06 Pangkal batang lunak dan berbau busuk | C2 Gangguan pada perakaran | 0,9 |
| R04 | G13 Cairan lengket pada daun atau batang | C3 Aktivitas hama penghisap cairan | 0,6 |
| R05 | G09 Bintik halus atau jaring tipis di sisi bawah daun | C3 Aktivitas hama penghisap cairan | 0,7 |
| R06 | G10 Serangga kecil seperti kapas putih menempel di batang atau ketiak daun | C3 Aktivitas hama penghisap cairan | 0,7 |
| R07 | C1 Media tanam kelebihan air **DAN** C2 Gangguan pada perakaran | P01 Busuk akar | 0,9 |
| R08 | C2 Gangguan pada perakaran **DAN** G12 Daun rontok | P01 Busuk akar | 0,7 |
| R09 | G04 Lapisan serbuk putih seperti tepung di permukaan daun | P02 Embun tepung (powdery mildew) | 0,9 |
| R10 | G04 Lapisan serbuk putih seperti tepung di permukaan daun **DAN** G14 Daun menggulung atau keriting | P02 Embun tepung (powdery mildew) | 0,8 |
| R11 | C3 Aktivitas hama penghisap cairan **DAN** G09 Bintik halus atau jaring tipis di sisi bawah daun | P03 Tungau laba-laba | 0,85 |
| R12 | C3 Aktivitas hama penghisap cairan **DAN** G10 Serangga kecil seperti kapas putih menempel di batang atau ketiak daun | P04 Kutu putih (mealybug) | 0,85 |
| R13 | G08 Daun layu dan media tanam kering **DAN** G02 Ujung atau tepi daun cokelat dan kering | P05 Kekurangan air | 0,8 |
| R14 | G08 Daun layu dan media tanam kering **DAN** G12 Daun rontok | P05 Kekurangan air | 0,7 |
| R15 | G03 Bercak cokelat atau hitam di permukaan daun **DAN** G05 Media tanam selalu basah atau becek | P06 Bercak daun (leaf spot) | 0,75 |
| R16 | G03 Bercak cokelat atau hitam di permukaan daun **DAN** G01 Daun menguning (terutama daun bagian bawah) | P06 Bercak daun (leaf spot) | 0,6 |
| R17 | G11 Pertumbuhan lambat dan warna daun pucat **DAN** G01 Daun menguning (terutama daun bagian bawah) | P07 Kekurangan cahaya atau nutrisi | 0,6 |
| R18 | G11 Pertumbuhan lambat dan warna daun pucat **DAN** G02 Ujung atau tepi daun cokelat dan kering | P07 Kekurangan cahaya atau nutrisi | 0,5 |

## Hasil pengujian

| ID | Skenario | Input (gejala dan CF) | Diharapkan | Aktual | Status |
|---|---|---|---|---|---|
| S1 | Busuk akar klasik | G05 (0,8), G01 (0,8), G06 (1), G12 (0,6) | Diagnosis utama: Busuk akar | Busuk akar (75.4%) | Sesuai |
| S2 | Embun tepung | G04 (1), G14 (0,8) | Diagnosis utama: Embun tepung (powdery mildew) | Embun tepung (powdery mildew) (96.4%) | Sesuai |
| S3 | Tungau laba-laba | G09 (1), G14 (0,6) | Diagnosis utama: Tungau laba-laba | Tungau laba-laba (59.5%) | Sesuai |
| S4 | Kutu putih | G10 (1), G13 (0,8) | Diagnosis utama: Kutu putih (mealybug) | Kutu putih (mealybug) (71.7%) | Sesuai |
| S5 | Kekurangan air | G08 (1), G02 (0,8) | Diagnosis utama: Kekurangan air | Kekurangan air (64%) | Sesuai |
| S6 | Gejala campuran (bercak dan menguning) | G03 (0,8), G01 (0,6), G05 (0,6), G11 (0,8) | Diagnosis utama: Bercak daun (leaf spot) | Bercak daun (leaf spot) (64.8%); Kekurangan cahaya atau nutrisi (36%) | Sesuai |
| S7 | Validasi: gejala bertentangan | G05 (0,8), G08 (0,8) | Masukan ditolak dengan pesan kesalahan | Ditolak: Gejala bertentangan: Media tidak mungkin sekaligus basah/becek (G05) dan kering (G08). | Sesuai |
| S8 | Validasi: gejala kurang dari dua | G01 (0,8) | Masukan ditolak dengan pesan kesalahan | Ditolak: Pilih minimal 2 gejala yang Anda amati. | Sesuai |
| S9 | Tidak ada aturan yang cocok | G12 (0,8), G14 (0,8) | Tidak ada diagnosis | Tidak ada diagnosis | Sesuai |

Catatan: skenario disusun oleh pengembang, sehingga hasil ini menunjukkan konsistensi implementasi dengan basis pengetahuan, bukan akurasi pada kasus tanaman nyata.

## Keterbatasan

- Nilai CF pakar subjektif dan belum divalidasi pakar.
- Cakupan kecil (14 gejala, 7 gangguan).
- Premis hanya memakai operator DAN.
- Validasi kontradiksi baru mencakup dua pasangan gejala.
- Belum ada riwayat konsultasi dan pengujian kepada pengguna nyata.

## Pengungkapan penggunaan AI generatif

Alat: Claude (Anthropic). Tujuan: membantu merancang dan memperbaiki kode program, menyusun serta merapikan dokumentasi proyek, dan membantu mengatasi kendala selama pengembangan. Seluruh keluaran telah diperiksa dan diuji oleh pemilik proyek.

## Referensi

- Agrios, G. N. (2005). *Plant Pathology* (5th ed.). Elsevier Academic Press.
- Kusumadewi, S. (2003). *Artificial Intelligence (Teknik dan Aplikasinya)*. Graha Ilmu.
- Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
- Shortliffe, E. H., & Buchanan, B. G. (1975). A model of inexact reasoning in medicine. *Mathematical Biosciences, 23*(3–4), 351–379.
- Turban, E., Aronson, J. E., & Liang, T.-P. (2005). *Decision Support Systems and Intelligent Systems* (7th ed.). Pearson Prentice Hall.
