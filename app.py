"""
app.py - Antarmuka web (Flask) Sistem Pakar Diagnosis Gangguan Komputer.
Jalankan:  python app.py   lalu bukapip install flask
"""
from flask import Flask, render_template, request

import engine

app = Flask(__name__)


@app.route("/")
def beranda():
    """Halaman utama: petunjuk singkat + form konsultasi."""
    return render_template(
        "index.html",
        gejala=engine.GEJALA,
        pilihan_cf=engine.PILIHAN_CF,
        nilai={},
        error=[],
        hasil=None,
    )


@app.route("/diagnosis", methods=["POST"])
def diagnosis():
    """Memproses form: validasi -> inferensi -> tampilkan hasil + penjelasan."""
    mentah = {k: request.form.get(k, "0") for k in engine.GEJALA}
    bersih, error = engine.validasi_input(mentah)
    hasil = None
    if not error:
        hasil = engine.inferensi(bersih)
    return render_template(
        "index.html",
        gejala=engine.GEJALA,
        pilihan_cf=engine.PILIHAN_CF,
        nilai=mentah,
        error=error,
        hasil=hasil,
        nama_fakta=engine.nama_fakta,
        kesimpulan_ada=bool(hasil and hasil["hasil"]),
    )


if __name__ == "__main__":
    app.run(debug=False)
