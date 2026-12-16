(() => {
  "use strict";

  const PACKS = [
    { id: 1, name: "Paket 1", desc: "Soal dari PDF latihan", bank: window.BANK },
    { id: 2, name: "Paket 2", desc: "Soal baru, tingkat setara", bank: window.BANK2 },
    { id: 3, name: "Paket 3", desc: "7 subtes, soal acak dari bank soal", bank: window.BANK3,
      intro: "Latihan psikotes dengan soal acak dari bank soal: rotasi huruf, hitung pecahan, selisih angka dan huruf, penalaran verbal, deret angka dan huruf, dan bangun ruang. Kerjakan secepat dan seteliti mungkin, seperti tes aslinya." },
  ].filter(p => p.bank);
  const PACK_KEY = "psikotes_pack_v1";
  let PACK = PACKS[0];
  let BANK = PACK.bank;
  function setPack(id) {
    PACK = PACKS.find(p => p.id === id) || PACKS[0];
    BANK = PACK.bank;
  }
  // Durasi pengerjaan tiap subtes (menit). Subtes 11 punya tambahan waktu hafalan.
  const MINUTES = { 1: 10, 2: 3, 3: 5, 4: 5, 5: 7, 6: 5, 7: 6, 8: 4, 9: 5, 10: 8, 11: 3 };
  const MEMORIZE_SEC = 120;
  const mins = s => s.minutes ?? MINUTES[s.no];
  // Subtes non-kognitif (dinilai terpisah) hanya ada di Paket 1 dan 2, yaitu subtes 6 "Inventori Kepribadian".
  // Dicek lewat judul, supaya subtes 6 paket lain (mis. Deret Angka di Paket 3) tetap dihitung sebagai kemampuan.
  const isPers = s => s.personality ?? /kepribadian/i.test(s.title);
  const STORE = "psikotes_state_v1";
  const HIST = "psikotes_history_v1";

  const $app = document.getElementById("app");
  const $right = document.getElementById("topbarRight");
  let S = load(STORE) || null;
  let tick = null;

  // ---------- util ----------
  function load(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }
  function save() { if (S) localStorage.setItem(STORE, JSON.stringify(S)); else localStorage.removeItem(STORE); }
  function esc(t) { return String(t ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
  function fmt(sec) { sec = Math.max(0, Math.ceil(sec)); return `${String(Math.floor(sec / 60)).padStart(2, "0")}:${String(sec % 60).padStart(2, "0")}`; }
  const sub = no => BANK.find(s => s.no === no);
  const curSub = () => sub(S.order[S.pos]);

  function confirmBox(title, text, okLabel = "Ya") {
    return new Promise(res => {
      const m = document.getElementById("modal");
      document.getElementById("modalTitle").textContent = title;
      document.getElementById("modalText").textContent = text;
      const ok = document.getElementById("modalOk"), no = document.getElementById("modalCancel");
      ok.textContent = okLabel;
      m.hidden = false;
      const done = v => { m.hidden = true; ok.onclick = no.onclick = null; res(v); };
      ok.onclick = () => done(true); no.onclick = () => done(false);
    });
  }

  // ---------- bank soal acak ----------
  // Subtes dengan field "draw" mengambil sejumlah soal acak dari bank setiap kali tes dimulai.
  const nOf = s => s.draw || s.questions.length;
  function qs(s) {
    const pick = S && S.picks && S.picks[s.no];
    if (!pick) return s.questions;
    const byNo = s._byNo || (s._byNo = Object.fromEntries(s.questions.map(q => [q.no, q])));
    return pick.map(no => byNo[no]).filter(Boolean);
  }
  function drawPicks(order) {
    const picks = {};
    order.map(sub).filter(s => s.draw).forEach(s => {
      const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
      // "mix" menentukan jumlah soal per jenis (mis. sinonim 8, antonim 8, ...), supaya komposisinya seimbang.
      const pick = s.mix
        ? Object.entries(s.mix).flatMap(([kind, n]) => shuffle(s.questions.filter(q => q.kind === kind).map(q => q.no)).slice(0, n))
        : shuffle(s.questions.map(q => q.no)).slice(0, s.draw);
      picks[s.no] = shuffle(pick);
    });
    return picks;
  }

  // ---------- skor ----------
  function scoreSub(s, answers) {
    let ok = 0, empty = 0;
    const list = qs(s);
    list.forEach(q => { const a = answers[q.no]; if (!a) empty++; else if (a === q.answer) ok++; });
    return { ok, empty, total: list.length };
  }
  function verdict(p) {
    if (p >= 80) return ["Sangat Baik", "var(--green-soft)", "var(--green)"];
    if (p >= 65) return ["Baik", "var(--teal-soft)", "var(--teal)"];
    if (p >= 50) return ["Cukup", "var(--amber-soft)", "#7a5200"];
    return ["Perlu Latihan", "var(--red-soft)", "var(--red)"];
  }

  // ---------- alur ----------
  function start(mode, order, name, timed) {
    S = { pack: PACK.id, mode, order, name, timed, pos: 0, phase: "intro", qi: 0, answers: {}, flags: {}, endAt: null, used: {}, phaseStart: null, finishedAt: null };
    S.picks = drawPicks(order);
    save(); render();
  }
  function beginPhase(phase) {
    const s = curSub();
    S.phase = phase; S.qi = 0; S.phaseStart = Date.now();
    if (phase === "memorize") S.endAt = Date.now() + MEMORIZE_SEC * 1000;
    else if (phase === "test") S.endAt = S.timed ? Date.now() + mins(s) * 60000 : null;
    save(); render();
  }
  function finishSub() {
    const s = curSub();
    S.used[s.no] = Math.round((Date.now() - S.phaseStart) / 1000);
    S.endAt = null;
    if (S.pos + 1 < S.order.length) { S.pos++; S.phase = "intro"; }
    else { S.phase = "result"; S.finishedAt = Date.now(); recordHistory(); }
    save(); render(); window.scrollTo(0, 0);
  }
  function recordHistory() {
    const h = load(HIST) || [];
    const per = {};
    S.order.forEach(no => { per[no] = scoreSub(sub(no), S.answers).ok; });
    h.unshift({ at: S.finishedAt, pack: S.pack, mode: S.mode, name: S.name, order: S.order, per, tot: S.order.reduce((a, no) => a + qs(sub(no)).length, 0) });
    localStorage.setItem(HIST, JSON.stringify(h.slice(0, 30)));
  }
  function quit() { S = null; save(); render(); }

  // ---------- timer ----------
  function startTick() {
    clearInterval(tick);
    tick = setInterval(() => {
      if (!S || !S.endAt) return;
      const left = (S.endAt - Date.now()) / 1000;
      const el = document.getElementById("timer");
      if (el) {
        el.textContent = fmt(left);
        el.classList.toggle("warn", left <= 60 && left > 15);
        el.classList.toggle("danger", left <= 15);
      }
      if (left <= 0) {
        if (S.phase === "memorize") beginPhase("test");
        else if (S.phase === "test") finishSub();
      }
    }, 250);
  }

  // ---------- render ----------
  function render() {
    $right.innerHTML = "";
    if (!S) return renderHome();
    if (S.phase === "intro") return renderIntro();
    if (S.phase === "memorize") return renderMemorize();
    if (S.phase === "test") return renderTest();
    if (S.phase === "result") return renderResult();
    if (S.phase === "review") return renderReview();
  }

  // Soal hitung pecahan: "7/9" ditampilkan sebagai pecahan bersusun.
  function tx(q, t) {
    const h = esc(t);
    return q.math ? h.replace(/(\d+)\/(\d+)/g, '<span class="frac"><span>$1</span><span>$2</span></span>') : h;
  }
  // Soal selisih angka/huruf: angka atau huruf ditampilkan besar, bersusun (col) atau berjajar (row).
  function showHtml(q) {
    if (!q.show) return "";
    return `<div class="show ${q.show.dir}">${q.show.items.map(it =>
      `<div><b>${esc(it.v)}</b>${it.k ? `<span>${esc(it.k)}</span>` : ""}</div>`).join("")}</div>`;
  }
  function timerHtml() {
    if (!S.endAt) return `<span class="timer">∞</span>`;
    return `<span class="timer" id="timer">${fmt((S.endAt - Date.now()) / 1000)}</span>`;
  }

  function renderHome() {
    setPack(+localStorage.getItem(PACK_KEY) || PACKS[0].id);
    const hist = load(HIST) || [];
    const best = {};
    hist.filter(h => (h.pack || 1) === PACK.id).forEach(h => Object.entries(h.per).forEach(([no, v]) => { best[no] = Math.max(best[no] ?? 0, v); }));
    const lastName = hist[0]?.name || "";
    const nQ = BANK.reduce((a, s) => a + nOf(s), 0);
    $app.innerHTML = `
      ${PACKS.length > 1 ? `
      <div class="packs" role="tablist">
        ${PACKS.map(p => `<button role="tab" aria-selected="${p.id === PACK.id}" class="pack ${p.id === PACK.id ? "on" : ""}" data-pack="${p.id}">
          <b>${esc(p.name)}</b><span>${esc(p.desc)}</span></button>`).join("")}
      </div>` : ""}
      <section class="hero">
        <div class="card">
          <span class="pill">Simulasi CBT</span>
          <h1 style="margin-top:10px">Latihan Psikotes Rekrutmen</h1>
          <p class="muted">${PACK.intro ? esc(PACK.intro) : `Simulasi baterai tes kognitif dan kepribadian: numerik, ketelitian, figural, spasial, verbal, logika, dan daya ingat. Setiap subtes punya batas waktu sendiri, seperti tes aslinya.`}</p>
          <div class="stats">
            <div><b>${BANK.length}</b><span>Subtes</span></div>
            <div><b>${nQ}</b><span>Soal</span></div>
            <div><b>±${BANK.reduce((a, s) => a + mins(s) + (s.memory ? MEMORIZE_SEC / 60 : 0), 0)}</b><span>Menit</span></div>
          </div>
        </div>
        <div class="card">
          <h3>Mulai Tryout Lengkap</h3>
          <p class="muted" style="font-size:14px">Kerjakan ${BANK.length} subtes berurutan. Subtes yang sudah selesai tidak bisa dibuka lagi.</p>
          <div class="field"><label for="nm">Nama peserta</label><input type="text" id="nm" placeholder="Nama Anda" value="${esc(lastName)}"></div>
          <label class="check"><input type="checkbox" id="timed" checked> Gunakan batas waktu</label>
          <button class="btn primary" id="goFull" style="width:100%">Mulai Tryout (${nQ} soal)</button>
        </div>
      </section>

      <div class="section-title"><h2>Latihan per Subtes</h2><span class="muted" style="font-size:14px">Pilih satu subtes untuk dilatih</span></div>
      <div class="grid-sub">
        ${BANK.map(s => `
          <button class="sub-card" data-sub="${s.no}">
            <div class="num">SUBTES ${s.no} · ${nOf(s)} soal${s.draw ? ` acak dari ${s.questions.length}` : ""} · ${mins(s)}${s.memory ? "+2" : ""} menit</div>
            <h4>${esc(s.title)}</h4>
            <p>${esc(s.subtitle)}</p>
            <div class="best muted">${best[s.no] != null ? `Skor terbaik: <b>${best[s.no]}/${nOf(s)}</b>` : "Belum dikerjakan"}</div>
          </button>`).join("")}
      </div>

      ${hist.length ? `
      <div class="section-title" style="margin-top:28px"><h2>Riwayat</h2><button class="btn ghost" id="clr">Hapus riwayat</button></div>
      <div class="card" style="padding:8px 16px">
        <table class="history">
          <thead><tr><th>Tanggal</th><th>Nama</th><th>Jenis</th><th>Benar</th></tr></thead>
          <tbody>${hist.slice(0, 10).map(h => {
            const ok = Object.values(h.per).reduce((a, b) => a + b, 0);
            const tot = h.tot ?? h.order.reduce((a, no) => a + (sub(no) ? nOf(sub(no)) : 0), 0);
            return `<tr><td>${new Date(h.at).toLocaleString("id-ID", { dateStyle: "medium", timeStyle: "short" })}</td>
              <td>${esc(h.name || "-")}</td>
              <td>Paket ${h.pack || 1} · ${h.mode === "full" ? "Tryout lengkap" : "Subtes " + h.order[0] + " · " + esc(sub(h.order[0]).title)}</td>
              <td><b>${ok}</b>/${tot}</td></tr>`;
          }).join("")}</tbody>
        </table>
      </div>` : ""}
    `;
    const name = () => document.getElementById("nm").value.trim();
    const timed = () => document.getElementById("timed").checked;
    document.getElementById("goFull").onclick = () => start("full", BANK.map(s => s.no), name(), timed());
    $app.querySelectorAll("[data-pack]").forEach(b => b.onclick = () => { localStorage.setItem(PACK_KEY, b.dataset.pack); render(); });
    $app.querySelectorAll("[data-sub]").forEach(b => b.onclick = () => start("single", [+b.dataset.sub], name(), timed()));
    const clr = document.getElementById("clr");
    if (clr) clr.onclick = async () => { if (await confirmBox("Hapus riwayat?", "Semua riwayat skor di perangkat ini akan dihapus.", "Hapus")) { localStorage.removeItem(HIST); render(); } };
  }

  function stepsHtml() {
    if (S.order.length < 2) return "";
    return `<div class="steps">${S.order.map((_, i) => `<i class="${i < S.pos ? "done" : i === S.pos ? "now" : ""}"></i>`).join("")}</div>`;
  }

  function renderIntro() {
    const s = curSub();
    $right.innerHTML = `<button class="btn ghost" id="quit" style="color:#fff;border-color:rgba(255,255,255,.3)">Keluar</button>`;
    $app.innerHTML = `
      <div class="intro">
        ${stepsHtml()}
        <div class="card">
          <span class="pill">${esc(PACK.name)} · Subtes ${s.no}${S.mode === "full" ? " dari " + BANK.length : ""}</span>
          <h1 style="margin-top:10px">${esc(s.title)}</h1>
          <p class="muted">${esc(s.subtitle)}</p>
          <div class="meta">
            <div><b>${qs(s).length}</b>soal${s.draw ? ` (acak dari bank ${s.questions.length})` : ""}</div>
            <div><b>${S.timed ? mins(s) + " menit" : "Tanpa batas"}</b>waktu mengerjakan</div>
            ${s.memory ? `<div><b>2 menit</b>waktu menghafal</div>` : ""}
          </div>
          <h3>Petunjuk</h3>
          <p>${esc(s.instruction)}</p>
          ${isPers(s) ? `<p class="muted" style="font-size:14px">Subtes ini mengukur sikap kerja. Skornya ditampilkan terpisah sebagai kesesuaian profil, tidak dihitung ke skor kemampuan.</p>` : ""}
          <div style="display:flex;gap:10px;margin-top:20px">
            <button class="btn primary" id="go">${s.memory ? "Mulai Menghafal" : "Mulai Mengerjakan"}</button>
          </div>
        </div>
      </div>`;
    document.getElementById("go").onclick = () => beginPhase(s.memory ? "memorize" : "test");
    document.getElementById("quit").onclick = async () => { if (await confirmBox("Keluar dari tes?", "Progres tes ini akan dihapus.", "Keluar")) quit(); };
  }

  function renderMemorize() {
    const s = curSub();
    $right.innerHTML = `<span>Waktu menghafal</span>${timerHtml()}`;
    $app.innerHTML = `
      <div class="intro" style="max-width:900px">
        ${stepsHtml()}
        <div class="card">
          <span class="pill">Materi Hafalan</span>
          <h2 style="margin-top:10px">Hafalkan ${s.memory.length} pasangan kategori dan kata kunci berikut</h2>
          <p class="muted">Setelah waktu habis, daftar ini ditutup dan soal langsung dimulai.</p>
          <div class="mem-table">${s.memory.map((m, i) => `<div><span>${i + 1}. ${esc(m.cat)}</span><b>${esc(m.word)}</b></div>`).join("")}</div>
          <button class="btn navy" id="skip">Saya sudah hafal, mulai soal</button>
        </div>
      </div>`;
    document.getElementById("skip").onclick = () => beginPhase("test");
  }

  function renderTest() {
    const s = curSub();
    const list = qs(s);
    const q = list[S.qi];
    const n = list.length;
    const answered = list.filter(x => S.answers[x.no]).length;
    $right.innerHTML = `<span>${answered}/${n} dijawab</span>${timerHtml()}`;
    const figural = !!q.image && !q.labels;
    $app.innerHTML = `
      ${stepsHtml()}
      <div class="exam">
        <div class="card">
          <div class="q-head">
            <span class="q-no">Soal ${S.qi + 1} dari ${n} ${s.draw ? "" : `<span class="muted" style="font-weight:400">· No. ${q.no}</span>`}</span>
            <span class="pill">${esc(s.title)}</span>
          </div>
          <div class="q-text ${q.math || q.big ? "math" : ""}">${tx(q, q.text)}</div>
          ${showHtml(q)}
          ${q.grid ? `
            <table class="letters">
              <tr><th>Kolom</th>${q.grid.top.map((_, i) => `<th>${i + 1}</th>`).join("")}</tr>
              <tr><th>Atas</th>${q.grid.top.map(c => `<td>${esc(c)}</td>`).join("")}</tr>
              <tr><th>Bawah</th>${q.grid.bottom.map(c => `<td>${esc(c)}</td>`).join("")}</tr>
            </table>` : ""}
          ${q.image ? `<img class="q-img" src="${esc(q.image)}" alt="Gambar soal nomor ${q.no}">` : ""}
          <div class="options ${figural ? "compact" : ""} ${q.tiles ? "tiles" : ""}" style="${q.tiles ? `--n:${q.options.length}` : ""}">
            ${q.options.map(o => `
              <button class="opt ${S.answers[q.no] === o.key ? "sel" : ""}" data-k="${o.key}">
                <span class="k">${o.key}</span>${figural ? `<span>Pilihan ${o.key}</span>` : `<span${q.math ? ' class="math"' : ""}>${tx(q, o.text)}</span>`}
              </button>`).join("")}
          </div>
          <div class="q-nav">
            <button class="btn" id="prev" ${S.qi === 0 ? "disabled" : ""}>← Sebelumnya</button>
            <button class="btn warn ${S.flags[q.no] ? "on" : ""}" id="flag">${S.flags[q.no] ? "✓ Ragu-ragu" : "Ragu-ragu"}</button>
            ${S.qi < n - 1
              ? `<button class="btn navy" id="next">Berikutnya →</button>`
              : `<button class="btn primary" id="end">Selesai Subtes</button>`}
          </div>
        </div>
        <aside class="card side">
          <h4>Navigasi Soal</h4>
          <div class="nums">
            ${list.map((x, i) => `<button data-i="${i}" class="${S.flags[x.no] ? "flag" : S.answers[x.no] ? "ans" : ""} ${i === S.qi ? "cur" : ""}">${i + 1}</button>`).join("")}
          </div>
          <div class="legend">
            <span><i class="a"></i>Sudah dijawab</span>
            <span><i class="f"></i>Ragu-ragu</span>
            <span><i></i>Belum dijawab</span>
          </div>
          <button class="btn primary" id="end2" style="width:100%">Selesai Subtes</button>
          <div class="kbd">Pintasan: <kbd>A</kbd>–<kbd>D</kbd> pilih jawaban, <kbd>←</kbd> <kbd>→</kbd> pindah soal</div>
        </aside>
      </div>`;

    $app.querySelectorAll(".opt").forEach(b => b.onclick = () => pick(b.dataset.k));
    $app.querySelectorAll(".nums button").forEach(b => b.onclick = () => go(+b.dataset.i));
    document.getElementById("prev").onclick = () => go(S.qi - 1);
    document.getElementById("flag").onclick = () => { S.flags[q.no] = !S.flags[q.no]; save(); renderTest(); };
    const next = document.getElementById("next"); if (next) next.onclick = () => go(S.qi + 1);
    const end = document.getElementById("end"); if (end) end.onclick = askEnd;
    document.getElementById("end2").onclick = askEnd;
  }

  function pick(k) {
    const q = qs(curSub())[S.qi];
    if (!q.options.some(o => o.key === k)) return;
    S.answers[q.no] = S.answers[q.no] === k ? undefined : k;
    if (!S.answers[q.no]) delete S.answers[q.no];
    save(); renderTest();
  }
  function go(i) {
    const n = qs(curSub()).length;
    if (i < 0 || i >= n) return;
    S.qi = i; save(); renderTest();
  }
  async function askEnd() {
    const s = curSub();
    const empty = qs(s).filter(q => !S.answers[q.no]).length;
    const flagged = qs(s).filter(q => S.flags[q.no]).length;
    const more = S.pos + 1 < S.order.length;
    const msg = [
      empty ? `${empty} soal belum dijawab.` : "Semua soal sudah dijawab.",
      flagged ? `${flagged} soal ditandai ragu-ragu.` : "",
      more ? "Subtes ini tidak bisa dibuka lagi setelah diselesaikan." : "",
    ].filter(Boolean).join(" ");
    if (await confirmBox("Selesaikan subtes?", msg, "Selesai")) finishSub();
  }

  function renderResult() {
    const subs = S.order.map(sub);
    const cog = subs.filter(s => !isPers(s));
    const pers = subs.find(isPers);
    const cogOk = cog.reduce((a, s) => a + scoreSub(s, S.answers).ok, 0);
    const cogTot = cog.reduce((a, s) => a + qs(s).length, 0);
    const pct = cogTot ? Math.round(cogOk / cogTot * 100) : 0;
    const [vText, vBg, vFg] = verdict(pct);
    const C = 2 * Math.PI * 88;
    const totalSec = Object.values(S.used).reduce((a, b) => a + b, 0);
    const persScore = pers ? scoreSub(pers, S.answers) : null;

    $right.innerHTML = "";
    $app.innerHTML = `
      <div class="card score-hero">
        <div class="ring">
          <svg width="200" height="200" viewBox="0 0 200 200">
            <circle cx="100" cy="100" r="88" fill="none" stroke="var(--bg)" stroke-width="16"/>
            <circle cx="100" cy="100" r="88" fill="none" stroke="${vFg}" stroke-width="16" stroke-linecap="round"
              stroke-dasharray="${C}" stroke-dashoffset="${C * (1 - pct / 100)}"/>
          </svg>
          <div class="v"><div><b>${cog.length ? pct : "–"}</b><br><span>${cog.length ? "skor kemampuan" : "subtes sikap kerja"}</span></div></div>
        </div>
        <div>
          <span class="pill">${esc(PACK.name)} · Hasil ${S.mode === "full" ? "Tryout Lengkap" : "Latihan Subtes"}</span>
          <h1 style="margin-top:10px">${S.name ? esc(S.name) + ", " : ""}tes selesai</h1>
          ${cog.length ? `<p>Benar <b>${cogOk}</b> dari <b>${cogTot}</b> soal kemampuan. <span class="verdict" style="background:${vBg};color:${vFg}">${vText}</span></p>` : ""}
          ${persScore ? `<p>Kesesuaian sikap kerja: <b>${persScore.ok}/${persScore.total}</b> pernyataan sesuai profil yang diharapkan.</p>` : ""}
          <p class="muted">Waktu total: ${fmt(totalSec)} menit</p>
          <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:12px">
            <button class="btn primary" id="rev">Lihat Pembahasan</button>
            <button class="btn" id="again">Ulangi</button>
            <button class="btn ghost" id="home">Beranda</button>
          </div>
        </div>
      </div>

      <div class="card" style="margin-top:20px">
        <h2>Skor per Subtes</h2>
        <div class="bars">
          ${subs.map(s => {
            const r = scoreSub(s, S.answers);
            const p = r.ok / r.total * 100;
            return `<div class="bar-row">
              <span>${s.no}. ${esc(s.title)}${isPers(s) ? " <span class='muted'>(sikap)</span>" : ""}</span>
              <div class="bar"><i class="${p < 50 ? "low" : p < 70 ? "mid" : ""}" style="width:${p}%"></i></div>
              <span class="val">${r.ok}/${r.total}</span>
            </div>`;
          }).join("")}
        </div>
      </div>`;
    document.getElementById("rev").onclick = () => { S.phase = "review"; S.filter = "all"; save(); render(); window.scrollTo(0, 0); };
    document.getElementById("again").onclick = () => start(S.mode, S.order, S.name, S.timed);
    document.getElementById("home").onclick = quit;
  }

  function renderReview() {
    const f = S.filter || "all";
    const items = S.order.map(sub).flatMap(s => qs(s).map((q, i) => ({ s, q, i })));
    const status = q => !S.answers[q.no] ? "empty" : S.answers[q.no] === q.answer ? "ok" : "bad";
    const shown = items.filter(({ q }) => f === "all" || status(q) === f || (f === "bad" && status(q) === "empty"));
    const cnt = k => items.filter(({ q }) => status(q) === k).length;
    let lastSub = null;
    $app.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <h1>Pembahasan</h1>
        <div style="display:flex;gap:8px"><button class="btn" id="back">← Kembali ke Hasil</button><button class="btn ghost" id="home">Beranda</button></div>
      </div>
      <div class="filters">
        <button class="btn ${f === "all" ? "on" : ""}" data-f="all">Semua (${items.length})</button>
        <button class="btn ${f === "bad" ? "on" : ""}" data-f="bad">Salah & kosong (${cnt("bad") + cnt("empty")})</button>
        <button class="btn ${f === "ok" ? "on" : ""}" data-f="ok">Benar (${cnt("ok")})</button>
      </div>
      ${shown.length ? "" : `<div class="card muted">Tidak ada soal untuk filter ini.</div>`}
      ${shown.map(({ s, q, i }) => {
        const st = status(q);
        const head = s !== lastSub ? `<h2 style="margin:22px 0 10px">Subtes ${s.no}: ${esc(s.title)}</h2>` : "";
        lastSub = s;
        const mine = S.answers[q.no];
        return `${head}<div class="rev ${st}">
          <div style="display:flex;justify-content:space-between;gap:10px">
            <b>No. ${s.draw ? i + 1 : q.no}</b>
            <span class="tag ${st}">${st === "ok" ? "Benar" : st === "bad" ? "Salah" : "Tidak dijawab"}</span>
          </div>
          <div style="margin:6px 0" class="${q.math || q.big ? "math" : ""}">${tx(q, q.text)}</div>
          ${showHtml(q)}
          ${q.grid ? `<table class="letters">
              <tr><th>Atas</th>${q.grid.top.map(c => `<td>${esc(c)}</td>`).join("")}</tr>
              <tr><th>Bawah</th>${q.grid.bottom.map(c => `<td>${esc(c)}</td>`).join("")}</tr></table>` : ""}
          ${q.image ? `<img class="q-img" src="${esc(q.image)}" alt="Gambar soal nomor ${q.no}">` : ""}
          <div class="opts">
            ${q.options.map(o => `<div class="o ${o.key === q.answer ? "key" : o.key === mine ? "wrong" : ""}">
              <b>${o.key}.</b> ${q.image && !q.labels ? "Pilihan " + o.key : tx(q, o.text)}
              ${o.key === q.answer ? " ✓ <b>Kunci</b>" : ""}${o.key === mine && o.key !== q.answer ? " · jawaban Anda" : ""}${o.key === mine && o.key === q.answer ? " · jawaban Anda" : ""}
            </div>`).join("")}
          </div>
          <div class="explain"><b>Pembahasan:</b> ${esc(q.explain)}</div>
        </div>`;
      }).join("")}`;
    $app.querySelectorAll("[data-f]").forEach(b => b.onclick = () => { S.filter = b.dataset.f; save(); renderReview(); });
    document.getElementById("back").onclick = () => { S.phase = "result"; save(); render(); window.scrollTo(0, 0); };
    document.getElementById("home").onclick = quit;
  }

  // ---------- keyboard ----------
  document.addEventListener("keydown", e => {
    if (!S || S.phase !== "test" || !document.getElementById("modal").hidden) return;
    if (e.target.tagName === "INPUT") return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;   // jangan ganggu Ctrl+C, Ctrl+R, dll.
    const k = e.key.toUpperCase();
    if (["A", "B", "C", "D"].includes(k)) pick(k);   // pick() mengabaikan huruf yang tidak ada di soal
    else if (e.key === "ArrowRight") go(S.qi + 1);
    else if (e.key === "ArrowLeft") go(S.qi - 1);
  });

  document.getElementById("brand").onclick = async () => {
    if (!S || S.phase === "result" || S.phase === "review") return quit();
    if (await confirmBox("Kembali ke beranda?", "Tes yang sedang berjalan akan dihentikan dan progresnya dihapus.", "Ya, keluar")) quit();
  };

  // Lanjutkan sesi tersimpan; jika waktu habis saat halaman ditutup, tutup fase tersebut.
  if (S) setPack(S.pack || 1);
  // Sesi lama yang merujuk subtes yang sudah tidak ada (bank soal diubah) dibuang.
  if (S && !(S.order || []).every(no => BANK.some(s => s.no === no))) { S = null; save(); }
  if (S && S.endAt && Date.now() >= S.endAt) {
    if (S.phase === "memorize") { S.phase = "test"; S.qi = 0; S.phaseStart = Date.now(); S.endAt = S.timed ? Date.now() + mins(curSub()) * 60000 : null; }
    else if (S.phase === "test") { render(); finishSub(); }
  }
  render();
  startTick();
})();
