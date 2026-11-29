"""
engine.py - Mesin inferensi Sistem Pakar Diagnosis Gangguan Komputer
Metode: Forward Chaining (berantai, 2 tingkat) + Certainty Factor (CF)

Dua mekanisme yang saling melengkapi:
  1. Forward Chaining  -> menentukan ATURAN MANA yang aktif dan menurunkan
                          fakta baru (fakta antara) hingga mencapai kesimpulan.
  2. Certainty Factor  -> menghitung TINGKAT KEYAKINAN setiap fakta/kesimpulan.

Rumus CF yang dipakai:
  - Premis AND         : CF_premis = min(CF semua premis)
  - CF aturan          : CF_aturan = CF_pakar * CF_premis
  - Kombinasi 2 aturan : CF_gabung = CF1 + CF2 * (1 - CF1)   (CF positif)
"""

# ---------------------------------------------------------------------------
# 1. BASIS PENGETAHUAN
# ---------------------------------------------------------------------------

# Fakta awal: gejala yang dapat dipilih pengguna (13 gejala)
GEJALA = {
    "G01": "Komputer tidak menyala sama sekali (tidak ada lampu/kipas)",
    "G02": "Lampu menyala tetapi layar tetap hitam (blank)",
    "G03": "Terdengar bunyi beep berulang saat dinyalakan",
    "G04": "Komputer sering restart atau mati sendiri",
    "G05": "Kinerja komputer sangat lambat",
    "G06": "Bodi sangat panas dan/atau kipas berisik",
    "G07": "Muncul layar biru (Blue Screen / BSOD)",
    "G08": "Harddisk berbunyi klik atau tidak terdeteksi",
    "G09": "Tidak bisa terhubung ke internet/WiFi padahal jaringan normal",
    "G10": "Muncul iklan pop-up atau file/program asing",
    "G11": "Aplikasi sering not responding atau crash",
    "G12": "Layar bergaris atau berkedip",
    "G13": "Proses booting sangat lama",
}

# Fakta antara: dihasilkan oleh aturan tingkat 1, dipakai aturan tingkat 2
FAKTA_ANTARA = {
    "M1": "Pasokan daya tidak stabil",
    "M2": "Suhu sistem terlalu tinggi",
    "M3": "Memori (RAM) tidak stabil",
    "M4": "Media penyimpanan bermasalah",
    "M5": "Perilaku perangkat lunak mencurigakan",
    "M6": "Sinyal tampilan terganggu",
}

# Kesimpulan akhir (7 diagnosis) beserta solusi
KESIMPULAN = {
    "K01": {
        "nama": "Kerusakan Power Supply (PSU)",
        "solusi": "Periksa kabel power dan stop kontak, uji dengan PSU pengganti, "
                  "lalu ganti PSU bila terbukti rusak.",
    },
    "K02": {
        "nama": "Kerusakan / Masalah RAM",
        "solusi": "Cabut dan pasang ulang modul RAM, bersihkan kontak, uji satu per "
                  "satu (MemTest86), ganti RAM yang bermasalah.",
    },
    "K03": {
        "nama": "Overheat (Pendinginan Bermasalah)",
        "solusi": "Bersihkan debu pada kipas dan heatsink, ganti thermal paste, "
                  "pastikan sirkulasi udara baik.",
    },
    "K04": {
        "nama": "Kerusakan Harddisk / SSD",
        "solusi": "Segera cadangkan data, cek kondisi dengan S.M.A.R.T., ganti "
                  "harddisk/SSD bila ditemukan bad sector.",
    },
    "K05": {
        "nama": "Infeksi Malware / Virus",
        "solusi": "Putuskan koneksi internet, jalankan pemindaian antivirus penuh, "
                  "hapus program asing, lalu perbarui sistem operasi.",
    },
    "K06": {
        "nama": "Kerusakan VGA / Kabel Monitor",
        "solusi": "Periksa dan ganti kabel video, uji dengan monitor lain, pasang "
                  "ulang kartu grafis, perbarui driver VGA.",
    },
    "K07": {
        "nama": "Masalah Adapter / Driver Jaringan",
        "solusi": "Perbarui atau instal ulang driver WiFi/LAN, reset pengaturan "
                  "jaringan, uji dengan adapter lain.",
    },
}

# Aturan: (id, premis [AND], konsekuen, CF pakar)
# Tingkat 1: gejala -> fakta antara    Tingkat 2: fakta antara/gejala -> kesimpulan
ATURAN = [
    # --- Tingkat 1 ---
    ("R01", ["G01"],        "M1", 0.90),
    ("R02", ["G04"],        "M1", 0.40),
    ("R03", ["G06"],        "M2", 0.70),
    ("R04", ["G04", "G06"], "M2", 0.90),
    ("R05", ["G03"],        "M3", 0.80),
    ("R06", ["G07"],        "M3", 0.50),
    ("R07", ["G11"],        "M3", 0.30),
    ("R08", ["G08"],        "M4", 0.90),
    ("R09", ["G13", "G05"], "M4", 0.60),
    ("R10", ["G10"],        "M5", 0.90),
    ("R11", ["G05", "G11"], "M5", 0.50),
    ("R12", ["G02"],        "M6", 0.50),
    ("R13", ["G12"],        "M6", 0.80),
    # --- Tingkat 2 ---
    ("R14", ["M1"],         "K01", 0.85),
    ("R15", ["M2"],         "K03", 0.90),
    ("R16", ["M2", "G07"],  "K03", 0.50),
    ("R17", ["M3"],         "K02", 0.85),
    ("R18", ["G02", "M3"],  "K02", 0.80),
    ("R19", ["M4"],         "K04", 0.90),
    ("R20", ["M4", "G07"],  "K04", 0.70),
    ("R21", ["M5"],         "K05", 0.85),
    ("R22", ["M6"],         "K06", 0.80),
    ("R23", ["G09"],        "K07", 0.80),
]

# Pilihan tingkat keyakinan pengguna (bobot CF pengguna)
PILIHAN_CF = {
    0.0: "Tidak",
    0.2: "Sedikit yakin",
    0.4: "Cukup yakin",
    0.6: "Yakin",
    0.8: "Sangat yakin",
    1.0: "Pasti",
}


# ---------------------------------------------------------------------------
# 2. FUNGSI BANTU
# ---------------------------------------------------------------------------

def nama_fakta(kode):
    """Mengembalikan nama yang mudah dibaca untuk sebuah kode fakta."""
    if kode in GEJALA:
        return GEJALA[kode]
    if kode in FAKTA_ANTARA:
        return FAKTA_ANTARA[kode]
    if kode in KESIMPULAN:
        return KESIMPULAN[kode]["nama"]
    return kode


def gabung_cf(cf_lama, cf_baru):
    """Kombinasi dua CF positif: CF1 + CF2 * (1 - CF1)."""
    return cf_lama + cf_baru * (1 - cf_lama)


def label_keyakinan(cf):
    """Mengubah nilai CF menjadi label kualitatif."""
    if cf >= 0.80:
        return "Sangat tinggi"
    if cf >= 0.60:
        return "Tinggi"
    if cf >= 0.40:
        return "Sedang"
    return "Rendah"


def validasi_input(masukan):
    """
    Memvalidasi masukan pengguna.
    masukan: dict {kode_gejala: nilai CF}
    Mengembalikan (dict_bersih, daftar_error).
    """
    bersih, error = {}, []
    if not isinstance(masukan, dict):
        return {}, ["Format masukan tidak valid."]
    for kode, nilai in masukan.items():
        if kode not in GEJALA:
            error.append(f"Kode gejala tidak dikenal: {kode}.")
            continue
        try:
            v = round(float(nilai), 2)
        except (TypeError, ValueError):
            error.append(f"Nilai keyakinan untuk {kode} harus berupa angka.")
            continue
        if v not in PILIHAN_CF:
            error.append(
                f"Nilai keyakinan {kode} = {nilai} tidak valid "
                f"(pilih salah satu dari 0, 0.2, 0.4, 0.6, 0.8, 1.0)."
            )
            continue
        if v > 0:
            bersih[kode] = v
    if not error and not bersih:
        error.append("Pilih minimal satu gejala dengan tingkat keyakinan lebih dari 0.")
    return bersih, error


# ---------------------------------------------------------------------------
# 3. MESIN INFERENSI (FORWARD CHAINING + CF)
# ---------------------------------------------------------------------------

def inferensi(gejala_pengguna):
    """
    Menjalankan forward chaining dengan perhitungan CF.

    gejala_pengguna: dict {kode_gejala: CF pengguna} (sudah tervalidasi, CF > 0)

    Mengembalikan dict berisi:
      fakta     : seluruh fakta (gejala + turunan) beserta CF akhir
      langkah   : daftar langkah inferensi berurutan (jejak penalaran)
      aturan_aktif : daftar aturan yang berhasil menyala
      hasil     : daftar kesimpulan terurut dari CF tertinggi
    """
    fakta = dict(gejala_pengguna)          # working memory
    sudah_menyala = set()                  # aturan yang sudah dievaluasi
    aturan_aktif, langkah = [], []

    # Penghasil tiap fakta turunan: dipakai agar sebuah fakta turunan baru
    # dipakai sebagai premis setelah SEMUA aturan penghasilnya dievaluasi,
    # sehingga CF gabungan sudah final.
    penghasil = {}
    for rid, _, kons, _ in ATURAN:
        penghasil.setdefault(kons, []).append(rid)

    def premis_siap(premis):
        for p in premis:
            if p in GEJALA:
                continue
            if any(r not in sudah_menyala for r in penghasil.get(p, [])):
                return False
        return True

    ada_perubahan = True
    putaran = 0
    while ada_perubahan:
        ada_perubahan = False
        putaran += 1
        for rid, premis, kons, cf_pakar in ATURAN:
            if rid in sudah_menyala or not premis_siap(premis):
                continue
            sudah_menyala.add(rid)     # aturan ini sudah dievaluasi
            ada_perubahan = True
            if all(fakta.get(p, 0) > 0 for p in premis):
                cf_premis = min(fakta[p] for p in premis)
                cf_aturan = round(cf_pakar * cf_premis, 4)
                cf_lama = fakta.get(kons, 0)
                cf_baru = round(gabung_cf(cf_lama, cf_aturan), 4) if cf_lama > 0 else cf_aturan
                fakta[kons] = cf_baru
                aturan_aktif.append(rid)
                teks = (
                    f"[Putaran {putaran}] {rid}: JIKA "
                    + " DAN ".join(f"{nama_fakta(p)} (CF={fakta[p]:.2f})" for p in premis)
                    + f" MAKA {nama_fakta(kons)}. "
                    f"CF = {cf_pakar:.2f} x min({cf_premis:.2f}) = {cf_aturan:.4f}"
                )
                if cf_lama > 0:
                    teks += (f"; digabung dengan CF sebelumnya {cf_lama:.4f} "
                             f"-> CF akhir {cf_baru:.4f}")
                langkah.append(teks)

    hasil = []
    for k, info in KESIMPULAN.items():
        if fakta.get(k, 0) > 0:
            hasil.append({
                "kode": k,
                "nama": info["nama"],
                "solusi": info["solusi"],
                "cf": round(fakta[k], 4),
                "persen": round(fakta[k] * 100, 1),
                "label": label_keyakinan(fakta[k]),
            })
    hasil.sort(key=lambda h: h["cf"], reverse=True)

    aturan_detail = []
    for rid in aturan_aktif:
        r = next(a for a in ATURAN if a[0] == rid)
        aturan_detail.append({
            "id": rid,
            "premis": [nama_fakta(p) for p in r[1]],
            "konsekuen": nama_fakta(r[2]),
            "cf_pakar": r[3],
        })

    return {
        "fakta": fakta,
        "langkah": langkah,
        "aturan_aktif": aturan_detail,
        "hasil": hasil,
    }
