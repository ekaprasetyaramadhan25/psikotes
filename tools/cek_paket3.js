// Pemeriksaan otomatis bank soal Paket 3.
// Jalankan: node tools/cek_paket3.js
// Menghitung ulang kunci untuk soal yang bisa dihitung, dan memeriksa struktur semua soal.
const fs = require("fs");
const path = require("path");
global.window = {};
const WEB = path.join(__dirname, "..", "website");
require(path.join(WEB, "soal3.js"));
const BANK = window.BANK3;

const errs = [];
const err = (s, q, m) => errs.push(`[${s.no}. ${s.title}] soal ${q ? q.no : "-"}: ${m}`);

// pecahan sederhana
const gcd = (a, b) => (b ? gcd(b, a % b) : Math.abs(a));
const F = (n, d = 1) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d) || 1; return [n / g, d / g]; };
const parseF = t => { const m = String(t).trim().match(/^(-?\d+)(?:\/(\d+))?$/); return m ? F(+m[1], m[2] ? +m[2] : 1) : null; };
const eq = (a, b) => a && b && a[0] === b[0] && a[1] === b[1];
const mul = (a, b) => F(a[0] * b[0], a[1] * b[1]);
const div = (a, b) => F(a[0] * b[1], a[1] * b[0]);
const add = (a, b) => F(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const sub = (a, b) => F(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);

const allNo = new Set();
for (const s of BANK) {
  if (!s.questions.length) err(s, null, "bank kosong");
  if (s.draw && s.draw > s.questions.length) err(s, null, "draw lebih besar dari bank");
  if (s.mix) {
    const tot = Object.values(s.mix).reduce((a, b) => a + b, 0);
    if (tot !== s.draw) err(s, null, `jumlah mix ${tot} ≠ draw ${s.draw}`);
    for (const [k, n] of Object.entries(s.mix)) {
      const have = s.questions.filter(q => q.kind === k).length;
      if (have < n) err(s, null, `jenis ${k} hanya ${have}, butuh ${n}`);
    }
    const kinds = new Set(s.questions.map(q => q.kind));
    for (const k of kinds) if (!(k in s.mix)) err(s, null, `jenis ${k} tidak ada di mix (tidak akan pernah muncul)`);
  }
  const seenText = new Map();
  for (const q of s.questions) {
    if (allNo.has(q.no)) err(s, q, "nomor soal kembar di paket");
    allNo.add(q.no);
    const keys = q.options.map(o => o.key);
    if (!keys.includes(q.answer)) err(s, q, `kunci ${q.answer} tidak ada di pilihan`);
    if (new Set(keys).size !== keys.length) err(s, q, "huruf pilihan kembar");
    const texts = q.options.map(o => o.text);
    if (texts.some(t => t !== "") && new Set(texts).size !== texts.length) err(s, q, `teks pilihan kembar: ${texts.join(" / ")}`);
    const nOpt = { "Selisih Angka": 3, "Selisih Huruf": 2 }[s.title] || 4;
    if (q.options.length !== nOpt) err(s, q, `jumlah pilihan ${q.options.length}`);
    if (q.image && !fs.existsSync(path.join(WEB, q.image))) err(s, q, `gambar hilang: ${q.image}`);
    if (!q.explain) err(s, q, "pembahasan kosong");
    if (q.image && !q.labels && texts.some(t => t)) err(s, q, "soal bergambar dengan teks pilihan tapi tanpa labels");
    const sig = JSON.stringify([q.text, q.image, q.show, texts]);
    if (seenText.has(sig)) err(s, q, `soal kembar dengan no ${seenText.get(sig)}`);
    seenText.set(sig, q.no);
    const ans = q.options.find(o => o.key === q.answer)?.text;

    // --- hitung ulang kunci ---
    if (s.title === "Hitung Pecahan") {
      let m, val;
      if ((m = q.text.match(/^(\d+\/\d+) ([×:+−]) (\d+\/\d+) = …$/))) {
        const a = parseF(m[1]), b = parseF(m[3]);
        val = { "×": mul, ":": div, "+": add, "−": sub }[m[2]](a, b);
      } else if ((m = q.text.match(/^… ([×:]) (\d+\/\d+) = (\d+)$/))) {
        const f = parseF(m[2]), c = parseF(m[3]);
        val = m[1] === "×" ? div(c, f) : mul(c, f);
      } else err(s, q, `format tak dikenal: ${q.text}`);
      if (val) {
        const ok = q.options.filter(o => eq(parseF(o.text), val));
        if (ok.length !== 1 || ok[0].key !== q.answer) err(s, q, `kunci salah: ${q.text} → ${val.join("/")}, kunci ${ans}`);
      }
    }
    if (s.title === "Selisih Angka") {
      const it = q.show.items.map(i => ({ k: i.k, v: +i.v }));
      const sorted = [...it].sort((a, b) => a.v - b.v);
      const d1 = sorted[1].v - sorted[0].v, d2 = sorted[2].v - sorted[1].v;
      if (d1 === d2) err(s, q, "selisih seri");
      const near = d1 < d2 ? sorted[0] : sorted[2];
      if (near.k !== q.answer) err(s, q, `kunci salah: harusnya ${near.k}`);
    }
    if (s.title === "Selisih Huruf") {
      const v = q.show.items.map(i => i.v.charCodeAt(0));
      if (!(v[0] < v[1] && v[1] < v[2])) err(s, q, "huruf tidak urut / tengah tidak di tengah");
      const d1 = v[1] - v[0], d2 = v[2] - v[1];
      if (d1 === d2) err(s, q, "selisih seri");
      const near = String.fromCharCode(d1 < d2 ? v[0] : v[2]);
      if (near !== ans) err(s, q, `kunci salah: harusnya ${near}, kunci ${ans}`);
      if (q.options[0].text !== q.show.items[0].v || q.options[1].text !== q.show.items[2].v) err(s, q, "pilihan bukan huruf pinggir");
    }
    if (s.title === "Deret Angka & Huruf" || s.title === "Bangun Ruang" || s.title === "Penalaran Verbal") {
      // pembahasan harus menyebut jawaban yang sama dengan kunci
      if (["angka", "huruf"].includes(q.kind)) {
        const m = q.explain.match(/adalah (\S+)\.$/);
        if (!m || m[1] !== ans) err(s, q, `pembahasan (${m && m[1]}) ≠ kunci (${ans})`);
      }
      if (["hitung", "lengkapi", "cat", "dadu"].includes(q.kind)) {
        const nums = (q.explain.match(/\d+/g) || []).map(Number);
        const a = parseInt(ans);
        const last = q.kind === "hitung" || q.kind === "lengkapi" ? nums[nums.length - 1] : nums[nums.length - 1];
        if (last !== a) err(s, q, `angka akhir pembahasan ${last} ≠ kunci ${a}`);
      }
      if (q.kind === "luas") {
        const m = q.explain.match(/= (\d+) cm[²³]\.$/);
        if (!m || +m[1] !== parseInt(ans)) err(s, q, `pembahasan luas ≠ kunci (${m && m[1]} vs ${ans})`);
      }
      if (q.kind === "sinonim" || q.kind === "antonim") {
        if (!q.explain.includes(ans)) err(s, q, `pembahasan tidak menyebut kunci ${ans}`);
      }
      if (q.kind === "analogi") {
        const [c, d] = ans.split(" : ").map(x => x.toLowerCase());
        if (!q.explain.toLowerCase().includes(`${c} → ${d}`)) err(s, q, `pembahasan analogi tidak cocok dengan kunci ${ans}`);
      }
    }
    if (s.title === "Deret Angka & Huruf" && q.kind === "angka") {
      // deret angka: pastikan pilihan unik dan kunci bukan angka yang sudah tampil di posisi lain bila ditanya "berikutnya"
      const shown = q.text.split(", ").filter(t => t !== "…").map(Number);
      if (q.text.endsWith("…") && shown.includes(+ans) && !/Fibonacci|jumlah dua/.test(q.explain)) {
        // boleh, tapi catat bila terlalu mudah
      }
    }
    if (s.title === "Rotasi Huruf F & R") {
      const m = q.explain.match(/Jadi ada (\d) pasangan/);
      if (!m || String(+m[1]) !== ans) err(s, q, `pembahasan ${m && m[1]} ≠ kunci ${ans}`);
      const same = (q.explain.match(/SAMA/g) || []).length;
      if (same !== +ans) err(s, q, `jumlah "SAMA" di pembahasan ${same} ≠ kunci ${ans}`);
    }
  }
  // sebaran kunci
  const dist = {};
  s.questions.forEach(q => { dist[q.answer] = (dist[q.answer] || 0) + 1; });
  console.log(`${s.no}. ${s.title}: ${s.questions.length} soal, draw ${s.draw}, kunci ${JSON.stringify(dist)}`);
}
console.log(errs.length ? `\n${errs.length} MASALAH:\n` + errs.join("\n") : "\nTidak ada masalah ditemukan.");
process.exit(errs.length ? 1 : 0);
