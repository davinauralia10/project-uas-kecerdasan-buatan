/** scenarios.js — Skenario uji (dipakai halaman "Uji Skenario", tombol contoh kasus, dan tests/run-tests.js) */
(function (root) {
  const S = [
    { id: "S1", nama: "Busuk akar klasik", deskripsi: "Media becek, daun menguning, pangkal batang lunak berbau busuk, daun rontok.",
      masukan: { namaTanaman: "Monstera", gejala: { G05: 0.8, G01: 0.8, G06: 1.0, G12: 0.6 } }, harapan: { jenis: "diagnosa", utama: "P01" } },
    { id: "S2", nama: "Embun tepung", deskripsi: "Serbuk putih pada daun disertai daun menggulung.",
      masukan: { namaTanaman: "Begonia", gejala: { G04: 1.0, G14: 0.8 } }, harapan: { jenis: "diagnosa", utama: "P02" } },
    { id: "S3", nama: "Tungau laba-laba", deskripsi: "Jaring halus di bawah daun, daun menggulung.",
      masukan: { namaTanaman: "Calathea", gejala: { G09: 1.0, G14: 0.6 } }, harapan: { jenis: "diagnosa", utama: "P03" } },
    { id: "S4", nama: "Kutu putih", deskripsi: "Serangga seperti kapas dan cairan lengket pada batang.",
      masukan: { namaTanaman: "Aglaonema", gejala: { G10: 1.0, G13: 0.8 } }, harapan: { jenis: "diagnosa", utama: "P04" } },
    { id: "S5", nama: "Kekurangan air", deskripsi: "Daun layu, media kering, ujung daun cokelat.",
      masukan: { namaTanaman: "Sirih gading", gejala: { G08: 1.0, G02: 0.8 } }, harapan: { jenis: "diagnosa", utama: "P05" } },
    { id: "S6", nama: "Gejala campuran (bercak dan menguning)", deskripsi: "Beberapa penyakit terpicu sekaligus; sistem mengurutkan berdasarkan CF.",
      masukan: { namaTanaman: "Philodendron", gejala: { G03: 0.8, G01: 0.6, G05: 0.6, G11: 0.8 } }, harapan: { jenis: "diagnosa", utama: "P06", juga: ["P07"] } },
    { id: "S7", nama: "Validasi: gejala bertentangan", deskripsi: "Media becek dan kering dipilih bersamaan.",
      masukan: { namaTanaman: "Monstera", gejala: { G05: 0.8, G08: 0.8 } }, harapan: { jenis: "galat", pesan: "bertentangan" } },
    { id: "S8", nama: "Validasi: gejala kurang dari dua", deskripsi: "Hanya satu gejala dipilih.",
      masukan: { namaTanaman: "Monstera", gejala: { G01: 0.8 } }, harapan: { jenis: "galat", pesan: "minimal 2 gejala" } },
    { id: "S9", nama: "Tidak ada aturan yang cocok", deskripsi: "Dua gejala valid tetapi tidak memenuhi premis aturan mana pun.",
      masukan: { namaTanaman: "Kaktus", gejala: { G12: 0.8, G14: 0.8 } }, harapan: { jenis: "diagnosa", utama: null } }
  ];
  if (typeof module !== "undefined" && module.exports) module.exports = S; else root.SKENARIO = S;
})(typeof window !== "undefined" ? window : globalThis);
