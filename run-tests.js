/** Jalankan: node tests/run-tests.js — menguji mesin inferensi terhadap seluruh skenario. */
const Engine = require("../js/engine.js");
const SKENARIO = require("../js/scenarios.js");

function jalankan(s) {
  const h = s.harapan;
  try {
    const r = Engine.diagnosa(s.masukan);
    const utama = r.diagnosisUtama ? r.diagnosisUtama.id : null;
    const kode = r.hasil.map((x) => x.id);
    const lulus = h.jenis === "diagnosa" && utama === h.utama && (h.juga || []).every((x) => kode.includes(x));
    return { lulus, aktual: r.hasil.length ? r.hasil.map((x) => `${x.nama} (${x.persen}%)`).join("; ") : "Tidak ada diagnosis" };
  } catch (e) {
    if (!e.daftar) throw e;
    const lulus = h.jenis === "galat" && e.daftar.join(" ").toLowerCase().includes(h.pesan.toLowerCase());
    return { lulus, aktual: "Ditolak: " + e.daftar.join(" ") };
  }
}

module.exports = { jalankan };

if (require.main === module) {
  let gagal = 0;
  for (const s of SKENARIO) {
    const { lulus, aktual } = jalankan(s);
    if (!lulus) gagal++;
    console.log(`${lulus ? "LULUS" : "GAGAL"} | ${s.id} ${s.nama}\n        -> ${aktual}`);
  }
  console.log(`\nRingkasan: ${SKENARIO.length - gagal}/${SKENARIO.length} skenario lulus`);
  process.exit(gagal ? 1 : 0);
}
