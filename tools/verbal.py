"""Subtes Penalaran Verbal untuk Paket 3 (dipakai oleh buat_paket3.py).

Empat jenis soal:
- Sinonim (persamaan kata)
- Antonim (lawan kata)
- Analogi (A : B = C : ...)
- Penarikan kesimpulan / silogisme (logika dari dua premis)

Pengecoh sinonim/antonim diambil dari jawaban soal lain. Kata-kata yang maknanya berdekatan
dikelompokkan di GRUP_* supaya tidak saling menjadi pengecoh (yang bisa membuat dua jawaban benar).
"""

# ---------------- sinonim ----------------
SINONIM = [
    ("absolut", "mutlak"), ("adaptasi", "penyesuaian"), ("akurat", "tepat"), ("ambigu", "bermakna ganda"),
    ("anomali", "keganjilan"), ("bahtera", "perahu"), ("bias", "berat sebelah"), ("cakrawala", "kaki langit"),
    ("dedikasi", "pengabdian"), ("defisit", "kekurangan"), ("deviasi", "penyimpangan"), ("domain", "ranah"),
    ("efektif", "berhasil guna"), ("efisien", "berdaya guna"), ("eksplisit", "tersurat"), ("implisit", "tersirat"),
    ("ekspansi", "perluasan"), ("eskalasi", "peningkatan"), ("estimasi", "perkiraan"), ("evakuasi", "pengungsian"),
    ("fiktif", "rekaan"), ("fluktuasi", "naik turun"), ("gradual", "bertahap"), ("imitasi", "tiruan"),
    ("insinuasi", "sindiran"), ("interpretasi", "tafsiran"), ("jemu", "bosan"), ("kendala", "hambatan"),
    ("kolaborasi", "kerja sama"), ("kompeten", "cakap"), ("konklusi", "kesimpulan"), ("konkret", "nyata"),
    ("kontradiksi", "pertentangan"), ("kredibel", "dapat dipercaya"), ("laik", "pantas"), ("lugas", "terus terang"),
    ("mafhum", "paham"), ("mitigasi", "pengurangan risiko"), ("nisbi", "relatif"), ("otentik", "asli"),
    ("paradigma", "kerangka berpikir"), ("pionir", "pelopor"), ("prematur", "belum waktunya"), ("prestise", "gengsi"),
    ("prioritas", "yang didahulukan"), ("prospek", "peluang"), ("rasional", "masuk akal"), ("relevan", "berkaitan"),
    ("renovasi", "pemugaran"), ("sanksi", "hukuman"), ("senjang", "timpang"), ("sintesis", "paduan"),
    ("skeptis", "ragu-ragu"), ("spontan", "serta-merta"), ("stagnan", "mandek"), ("substansi", "inti"),
    ("tenggat", "batas waktu"), ("transparan", "tembus pandang"), ("urgen", "mendesak"), ("vakum", "kosong"),
    ("verbal", "lisan"), ("wahana", "sarana"), ("zenit", "titik puncak"), ("nirlaba", "tidak mencari untung"),
    ("integritas", "keutuhan"), ("amandemen", "perubahan"), ("dispensasi", "pengecualian"), ("emisi", "pancaran"),
    ("evaluasi", "penilaian"), ("frasa", "gabungan kata"), ("heterogen", "beragam"), ("homogen", "sejenis"),
    ("inovasi", "pembaruan"), ("kompatibel", "cocok"), ("legal", "sah"), ("mutakhir", "terbaru"),
    ("oposisi", "pihak lawan"), ("polemik", "perdebatan"), ("rehabilitasi", "pemulihan"), ("sporadis", "sesekali"),
    ("tendensi", "kecenderungan"), ("vital", "sangat penting"), ("yurisdiksi", "wilayah hukum"),
]
GRUP_SINONIM = [
    {"renovasi", "inovasi", "amandemen", "mutakhir", "fluktuasi", "rehabilitasi"},
    {"kompatibel", "laik", "relevan"},
    {"kontradiksi", "polemik", "oposisi"},
    {"bias", "tendensi", "deviasi", "anomali"},
    {"urgen", "vital", "prioritas"},
    {"domain", "yurisdiksi"},
    {"kredibel", "otentik", "legal"},
    {"efektif", "efisien"},
    {"konkret", "eksplisit"},
    {"imitasi", "fiktif"},
    {"stagnan", "vakum"},
    {"sintesis", "frasa"},
    {"estimasi", "prospek"},
    {"ekspansi", "eskalasi"},
    {"defisit", "vakum"},
    {"senjang", "bias"},
]

# ---------------- antonim ----------------
ANTONIM = [
    ("abadi", "fana"), ("absurd", "masuk akal"), ("agresif", "pasif"), ("akrab", "renggang"),
    ("amatir", "profesional"), ("apatis", "peduli"), ("arogan", "rendah hati"), ("artifisial", "alami"),
    ("defensif", "ofensif"), ("destruktif", "konstruktif"), ("dinamis", "statis"), ("eksklusif", "inklusif"),
    ("ekspor", "impor"), ("eksternal", "internal"), ("ekstrovert", "introvert"), ("elastis", "kaku"),
    ("formal", "informal"), ("fiksi", "fakta"), ("heterogen", "homogen"), ("hulu", "hilir"),
    ("imigrasi", "emigrasi"), ("induktif", "deduktif"), ("inferior", "superior"), ("klimaks", "antiklimaks"),
    ("kontra", "pro"), ("konvergen", "divergen"), ("kreditur", "debitur"), ("legal", "ilegal"),
    ("lazim", "janggal"), ("makro", "mikro"), ("mayor", "minor"), ("modern", "kuno"),
    ("monoton", "variatif"), ("nihil", "ada"), ("objektif", "subjektif"), ("optimis", "pesimis"),
    ("orisinal", "tiruan"), ("pasang", "surut"), ("permanen", "sementara"), ("positif", "negatif"),
    ("pragmatis", "idealis"), ("progresif", "konservatif"), ("proaktif", "reaktif"), ("rigid", "fleksibel"),
    ("riil", "semu"), ("rumit", "sederhana"), ("senior", "junior"), ("simpati", "antipati"),
    ("sinonim", "antonim"), ("skeptis", "yakin"), ("sporadis", "terus-menerus"), ("surplus", "defisit"),
    ("transparan", "tertutup"), ("universal", "parsial"), ("vertikal", "horizontal"), ("virtual", "nyata"),
    ("mutlak", "relatif"), ("mandiri", "bergantung"), ("lamban", "gesit"), ("boros", "hemat"),
    ("ceroboh", "teliti"), ("canggung", "luwes"), ("prolog", "epilog"), ("maksimum", "minimum"),
    ("promosi", "demosi"), ("ekspansi", "penyusutan"), ("sentralisasi", "desentralisasi"), ("akselerasi", "perlambatan"),
    ("konkaf", "cembung"), ("zenit", "nadir"),
]
GRUP_ANTONIM = [
    {"virtual", "fiksi", "riil", "nihil", "artifisial"},
    {"dinamis", "agresif", "proaktif", "lamban"},
    {"rigid", "canggung", "elastis"},
    {"mayor", "makro", "inferior", "senior", "amatir"},
    {"modern", "progresif", "orisinal"},
    {"transparan", "eksklusif"},
    {"mutlak", "universal"},
    {"skeptis", "optimis"},
    {"boros", "surplus"},
    {"permanen", "sporadis", "abadi"},
]
# Pengecoh jebakan: sinonim dari kata yang ditanyakan (bukan lawan katanya).
JEBAKAN_ANTONIM = {
    "abadi": "kekal", "agresif": "menyerang", "akrab": "karib", "apatis": "acuh tak acuh", "arogan": "sombong",
    "dinamis": "bergerak", "elastis": "lentur", "heterogen": "beragam", "legal": "sah", "lazim": "biasa",
    "modern": "mutakhir", "monoton": "membosankan", "nihil": "kosong", "optimis": "yakin berhasil",
    "orisinal": "asli", "permanen": "tetap", "rigid": "kaku", "rumit": "pelik", "skeptis": "ragu-ragu",
    "sporadis": "sesekali", "surplus": "kelebihan", "transparan": "tembus pandang", "virtual": "maya",
    "mutlak": "absolut", "mandiri": "swadaya", "lamban": "lambat", "boros": "royal", "ceroboh": "lalai",
    "canggung": "kikuk", "akselerasi": "percepatan", "ekspansi": "perluasan", "riil": "nyata", "fiksi": "rekaan",
}

# ---------------- analogi ----------------
ANALOGI = {
    "pekerja dan alat utamanya": [
        ("petani", "cangkul"), ("penulis", "pena"), ("pelukis", "kuas"), ("nelayan", "jala"),
        ("tukang kayu", "gergaji"), ("dokter", "stetoskop"), ("penjahit", "jarum"), ("fotografer", "kamera")],
    "bahan dan hasil olahannya": [
        ("kapas", "benang"), ("tanah liat", "gerabah"), ("kedelai", "tempe"), ("susu", "keju"),
        ("kayu", "mebel"), ("gandum", "roti"), ("tebu", "gula"), ("pasir", "kaca")],
    "bagian dan keseluruhannya": [
        ("roda", "mobil"), ("halaman", "buku"), ("daun", "pohon"), ("jari", "tangan"),
        ("kelopak", "bunga"), ("atap", "rumah"), ("kata", "kalimat"), ("gerbong", "kereta")],
    "profesi dan tempat kerjanya": [
        ("guru", "sekolah"), ("hakim", "pengadilan"), ("koki", "dapur"), ("pilot", "kokpit"),
        ("pustakawan", "perpustakaan"), ("apoteker", "apotek"), ("montir", "bengkel"), ("teller", "bank")],
    "sebab dan akibatnya": [
        ("hujan deras", "banjir"), ("kemarau panjang", "kekeringan"), ("virus", "penyakit"), ("gesekan", "panas"),
        ("penggundulan hutan", "longsor"), ("polusi udara", "sesak napas"), ("begadang", "mengantuk")],
    "alat ukur dan besaran yang diukur": [
        ("termometer", "suhu"), ("barometer", "tekanan udara"), ("anemometer", "kecepatan angin"),
        ("higrometer", "kelembapan"), ("speedometer", "kecepatan kendaraan"), ("timbangan", "berat"),
        ("penggaris", "panjang"), ("seismograf", "getaran gempa")],
    "anggota dan golongannya": [
        ("mawar", "bunga"), ("mangga", "buah"), ("merpati", "burung"), ("hiu", "ikan"),
        ("biola", "alat musik"), ("bayam", "sayuran"), ("kobra", "ular"), ("merkurius", "planet")],
    "kata dan lawan katanya": [
        ("tinggi", "rendah"), ("panas", "dingin"), ("siang", "malam"), ("kaya", "miskin"),
        ("maju", "mundur"), ("terang", "gelap"), ("lebar", "sempit")],
}

# Kata yang tidak boleh jadi pengecoh untuk relasi tertentu karena bisa ikut benar (mis. "mangga : pohon").
TERLARANG = {"anggota dan golongannya": {"pohon", "bunga"}}

# ---------------- penarikan kesimpulan ----------------
# Himpunan bersarang: A ⊂ B (A selalu termasuk B). C = golongan lain yang tidak beririsan dengan B.
KATEGORI = [
    ("peserta tahap wawancara", "pelamar yang lulus tes tertulis", "pelamar yang gugur di seleksi berkas"),
    ("anggota tim audit", "karyawan bersertifikat", "karyawan magang"),
    ("pegawai divisi keuangan", "pegawai yang mengikuti pelatihan anti-korupsi", "tamu kantor"),
    ("mahasiswa penerima beasiswa", "mahasiswa dengan IPK di atas 3,5", "mahasiswa yang cuti akademik"),
    ("mesin di gedung A", "mesin yang diperiksa setiap bulan", "mesin yang sudah dihapus dari inventaris", ["Mesin M-07", "Mesin M-12"]),
    ("produk ekspor", "produk yang lolos uji mutu", "produk cacat", ["Produk K-21", "Produk K-35"]),
    ("pengemudi bus kota", "pemegang SIM B", "penumpang"),
    ("atlet tim nasional", "atlet yang lolos tes kebugaran", "atlet yang cedera berat"),
    ("dokumen rahasia", "dokumen yang disimpan di brankas", "dokumen yang dipajang di papan pengumuman", ["Dokumen D-4", "Dokumen D-9"]),
    ("staf gudang", "karyawan yang wajib memakai helm", "karyawan yang bekerja dari rumah"),
    ("kendaraan dinas", "kendaraan yang diasuransikan", "kendaraan pribadi tamu", ["Mobil B 1234 XY", "Mobil B 5678 AB"]),
    ("peserta lomba", "siswa kelas 12", "alumni"),
]
NAMA = ["Budi", "Sari", "Rina", "Andi", "Dewi", "Tono", "Lina", "Fajar", "Maya", "Yusuf", "Nia", "Hendra"]
# Rantai sebab-akibat: (P, tidak P), (Q, tidak Q), (R, tidak R)
SYARAT = [
    (("hari ini hujan", "hari ini tidak hujan"), ("rapat diadakan secara daring", "rapat tidak diadakan secara daring"),
     ("karyawan bekerja dari rumah", "karyawan tidak bekerja dari rumah")),
    (("target penjualan tercapai", "target penjualan tidak tercapai"), ("karyawan mendapat bonus", "karyawan tidak mendapat bonus"),
     ("semangat kerja meningkat", "semangat kerja tidak meningkat")),
    (("listrik padam", "listrik tidak padam"), ("generator dinyalakan", "generator tidak dinyalakan"),
     ("produksi tetap berjalan", "produksi terhenti")),
    (("Andi belajar dengan tekun", "Andi tidak belajar dengan tekun"), ("Andi lulus ujian", "Andi tidak lulus ujian"),
     ("Andi diterima bekerja", "Andi tidak diterima bekerja")),
    (("jalan tol macet", "jalan tol tidak macet"), ("bus terlambat tiba", "bus tidak terlambat tiba"),
     ("acara dimulai terlambat", "acara tidak dimulai terlambat")),
    (("harga bahan baku naik", "harga bahan baku tidak naik"), ("biaya produksi naik", "biaya produksi tidak naik"),
     ("harga jual dinaikkan", "harga jual tidak dinaikkan")),
    (("server diperbarui", "server tidak diperbarui"), ("aplikasi berhenti sementara", "aplikasi tidak berhenti sementara"),
     ("pengguna menerima pemberitahuan", "pengguna tidak menerima pemberitahuan")),
    (("Sari berolahraga rutin", "Sari tidak berolahraga rutin"), ("tubuh Sari bugar", "tubuh Sari tidak bugar"),
     ("Sari jarang sakit", "Sari tidak jarang sakit")),
    (("stok barang habis", "stok barang tidak habis"), ("pesanan ditunda", "pesanan tidak ditunda"),
     ("pelanggan diberi kompensasi", "pelanggan tidak diberi kompensasi")),
    (("cuaca cerah", "cuaca tidak cerah"), ("upacara diadakan di lapangan", "upacara tidak diadakan di lapangan"),
     ("peserta memakai topi", "peserta tidak memakai topi")),
]
TIDAK_PASTI = "Tidak dapat ditarik kesimpulan yang pasti"


def cap(t):
    return t[0].upper() + t[1:]


def kesimpulan_soal(rng):
    """Menghasilkan semua kemungkinan soal logika: (premis, jawaban, pengecoh, penjelasan)."""
    out = []
    for a, b, c, *benda in KATEGORI:
        def nama():
            # orang untuk golongan manusia; kode barang untuk golongan benda
            return rng.choice(benda[0]) if benda else rng.choice(NAMA)
        out.append((f"Semua {a} adalah {b}. Tidak ada {b} yang termasuk {c}.",
                    f"Tidak ada {a} yang termasuk {c}.",
                    [f"Sebagian {a} termasuk {c}.", f"Semua {c} adalah {a}.", TIDAK_PASTI],
                    f"{cap(a)} pasti termasuk {b}, dan tidak ada {b} yang termasuk {c}. Jadi tidak ada {a} yang termasuk {c}."))
        n = nama()
        out.append((f"Semua {a} adalah {b}. {n} adalah salah satu {a}.",
                    f"{n} adalah {b}.",
                    [f"{n} bukan {b}.", f"Semua {b} adalah {n}.", TIDAK_PASTI],
                    f"{n} termasuk {a}, dan semua {a} adalah {b}. Jadi {n} pasti {b}."))
        n = nama()
        out.append((f"Semua {a} adalah {b}. {n} bukan {b}.",
                    f"{n} bukan {a}.",
                    [f"{n} adalah {a}.", f"{n} adalah {c}.", TIDAK_PASTI],
                    f"Setiap {a} pasti {b}. Karena {n} bukan {b}, {n} pasti bukan {a}. "
                    f"Apakah {n} termasuk {c} tidak bisa dipastikan."))
        n = nama()
        out.append((f"Semua {a} adalah {b}. {n} adalah {b}.",
                    TIDAK_PASTI,
                    [f"{n} adalah {a}.", f"{n} bukan {a}.", f"{n} adalah {c}."],
                    f"Semua {a} adalah {b}, tetapi tidak semua {b} pasti {a}. Jadi status {n} sebagai {a} tidak bisa dipastikan."))
        out.append((f"Semua {a} adalah {b}. Semua {b} wajib hadir pada apel pagi.",
                    f"Semua {a} wajib hadir pada apel pagi.",
                    [f"Sebagian {a} tidak wajib hadir pada apel pagi.",
                     f"Semua yang wajib hadir pada apel pagi adalah {a}.", TIDAK_PASTI],
                    f"{cap(a)} termasuk {b}, dan semua {b} wajib hadir. Jadi semua {a} juga wajib hadir."))
    for (p, np), (q, nq), (r, nr) in SYARAT:
        out.append((f"Jika {p}, maka {q}. Ternyata {p}.",
                    f"{cap(q)}.", [f"{cap(nq)}.", f"{cap(np)}.", TIDAK_PASTI],
                    f"Syaratnya ({p}) terpenuhi, maka akibatnya pasti terjadi: {q} (modus ponens)."))
        out.append((f"Jika {p}, maka {q}. Ternyata {nq}.",
                    f"{cap(np)}.", [f"{cap(p)}.", f"{cap(q)}.", TIDAK_PASTI],
                    f"Akibatnya tidak terjadi ({nq}), maka syaratnya pasti tidak terjadi: {np} (modus tollens)."))
        out.append((f"Jika {p}, maka {q}. Jika {q}, maka {r}.",
                    f"Jika {p}, maka {r}.", [f"Jika {r}, maka {p}.", f"Jika {np}, maka {nr}.", f"Jika {q}, maka {p}."],
                    f"Rantai jika-maka: {p} → {q} → {r}. Jadi jika {p}, maka {r} (silogisme hipotetis)."))
        out.append((f"Jika {p}, maka {q}. Ternyata {np}.",
                    TIDAK_PASTI, [f"{cap(nq)}.", f"{cap(q)}.", f"{cap(p)}."],
                    f"Pernyataan hanya menjamin akibat bila syarat terpenuhi. Bila {np}, {q} bisa terjadi atau tidak, jadi tidak ada kesimpulan pasti."))
        out.append((f"Jika {p}, maka {q}. Ternyata {q}.",
                    TIDAK_PASTI, [f"{cap(p)}.", f"{cap(np)}.", f"{cap(nr)}."],
                    f"{cap(q)} bisa terjadi karena sebab lain, jadi tidak bisa dipastikan bahwa {p}."))
    for a, b, c, *benda in KATEGORI:
        x = "yang tercatat di daftar hari ini"
        out.append((f"Semua {a} adalah {b}. Sebagian {x} adalah {a}.",
                    f"Sebagian {x} adalah {b}.",
                    [f"Semua {x} adalah {b}.", f"Sebagian {x} bukan {b}.", TIDAK_PASTI],
                    f"Ada sebagian {x} yang termasuk {a}, dan semua {a} adalah {b}. "
                    f"Jadi sebagian {x} pasti {b}. Sisanya tidak diketahui."))
    for subjek, p, q in ATAU:
        n = rng.choice(NAMA)
        out.append((f"Setiap {subjek} wajib memiliki {p} atau {q}. {n} adalah {subjek} yang tidak memiliki {p}.",
                    f"{n} memiliki {q}.",
                    [f"{n} tidak memiliki {q}.", f"{n} bukan {subjek}.", TIDAK_PASTI],
                    f"Syaratnya salah satu dari dua. Karena {n} tidak memiliki {p}, {n} pasti memiliki {q}."))
    out += soal_urutan(rng, 60)
    return out


ATAU = [
    ("teknisi lapangan", "sertifikat K3", "surat izin kerja khusus"),
    ("tamu gedung", "kartu akses", "surat undangan"),
    ("pelamar posisi analis", "ijazah statistika", "sertifikat analisis data"),
    ("pengemudi operasional", "SIM B1", "SIM B2"),
    ("peserta pelatihan", "laptop pribadi", "laptop pinjaman kantor"),
    ("anggota tim audit", "sertifikat auditor", "pengalaman audit tiga tahun"),
    ("petugas gudang", "rompi reflektor", "seragam lapangan"),
    ("karyawan yang dinas luar kota", "surat tugas", "izin atasan langsung"),
    ("operator mesin cetak", "sertifikat operator", "surat rekomendasi supervisor"),
    ("pegawai baru", "NPWP", "surat keterangan pengurusan NPWP"),
    ("pembicara seminar", "materi presentasi", "makalah tertulis"),
    ("petugas keamanan", "radio panggil", "telepon dinas"),
]

URUTAN = [  # (lebih, kurang, tanya tertinggi, tanya terendah, tanya kedua)
    ("nilainya lebih tinggi daripada", "nilainya lebih rendah daripada",
     "Siapa yang nilainya paling tinggi?", "Siapa yang nilainya paling rendah?", "Siapa yang nilainya tertinggi kedua?"),
    ("datang lebih awal daripada", "datang lebih lambat daripada",
     "Siapa yang datang paling awal?", "Siapa yang datang paling akhir?", "Siapa yang datang kedua?"),
    ("lebih tinggi daripada", "lebih pendek daripada",
     "Siapa yang paling tinggi?", "Siapa yang paling pendek?", "Siapa yang tertinggi kedua?"),
    ("masa kerjanya lebih lama daripada", "masa kerjanya lebih singkat daripada",
     "Siapa yang masa kerjanya paling lama?", "Siapa yang masa kerjanya paling singkat?",
     "Siapa yang masa kerjanya terlama kedua?"),
    ("menyelesaikan laporan lebih cepat daripada", "menyelesaikan laporan lebih lambat daripada",
     "Siapa yang menyelesaikan laporan paling cepat?", "Siapa yang menyelesaikan laporan paling lambat?",
     "Siapa yang menyelesaikan laporan tercepat kedua?"),
]


def soal_urutan(rng, n):
    out, seen = [], set()
    while len(out) < n:
        lebih, kurang, q_top, q_bot, q_dua = rng.choice(URUTAN)
        k = rng.choice([4, 4, 5])
        orang = rng.sample(NAMA, k)              # orang[0] tertinggi ... orang[-1] terendah
        klausa = []
        for i in range(k - 1):
            x, y = orang[i], orang[i + 1]
            klausa.append(f"{x} {lebih} {y}." if rng.random() < 0.5 else f"{y} {kurang} {x}.")
        rng.shuffle(klausa)
        jenis = rng.choice(["top", "bot", "dua"])
        tanya, ans = {"top": (q_top, orang[0]), "bot": (q_bot, orang[-1]), "dua": (q_dua, orang[1])}[jenis]
        key = (tuple(orang), jenis)
        if key in seen:
            continue
        seen.add(key)
        lain = [o for o in orang if o != ans]
        rng.shuffle(lain)
        out.append((" ".join(klausa) + "\n" + tanya, ans, lain[:3],
                    "Urutan dari yang paling atas: " + " > ".join(orang) + f". Jadi jawabannya {ans}."))
    return out


def pilih_pengecoh(rng, word, answer, pool, grup, n=3, trap=None):
    blok = set()
    for g in grup:
        if word in g:
            blok |= g
    kandidat = [ans for w, ans in pool if w != word and w not in blok and ans != answer]
    rng.shuffle(kandidat)
    out = ([trap] if trap else []) + kandidat
    out = list(dict.fromkeys(x for x in out if x != answer))
    return out[:n]


def susun(rng, key, answer, wrong):
    opts = wrong[:3]
    rng.shuffle(opts)
    opts.insert("ABCD".index(key), answer)
    assert len(set(opts)) == 4
    return [{"key": k, "text": t} for k, t in zip("ABCD", opts)]


def build_verbal(no, rng, draw=30):
    items = []
    for w, ans in SINONIM:
        items.append(("sinonim", f"{w.upper()} == …", ans,
                      pilih_pengecoh(rng, w, ans, SINONIM, GRUP_SINONIM),
                      f"{cap(w)} berarti {ans}."))
    for w, ans in ANTONIM:
        items.append(("antonim", f"{w.upper()} >< …", ans,
                      pilih_pengecoh(rng, w, ans, ANTONIM, GRUP_ANTONIM, trap=JEBAKAN_ANTONIM.get(w)),
                      f"Lawan kata {w} adalah {ans}."
                      + (f" Hati-hati: {JEBAKAN_ANTONIM[w]} justru persamaan katanya." if w in JEBAKAN_ANTONIM else "")))
    # Analogi format PDF: "A : B = … : …", pilihan berupa pasangan kata.
    rel_names = list(ANALOGI)
    for rel in rel_names:
        pairs = ANALOGI[rel]
        combos = [(x, y) for x in pairs for y in pairs if x != y]
        rng.shuffle(combos)
        for (a, b), (c, d) in combos[:8]:
            lain = [p for r in rel_names if r != rel for p in ANALOGI[r]
                    if not set(p) & {a, b, c, d} and p[1] not in TERLARANG.get(rel, ())]
            pasang = lambda x, y: f"{cap(x)} : {cap(y)}"
            # pengecoh: dua pasangan dengan hubungan lain + pasangan yang benar tapi urutannya terbalik
            wrong = [pasang(*p) for p in rng.sample(lain, 2)] + [pasang(d, c)]
            items.append(("analogi", f"{a.upper()} : {b.upper()} = … : …", pasang(c, d), wrong,
                          f"Hubungannya: {rel}. {cap(a)} → {b}, sama seperti {c} → {d}. "
                          f"Perhatikan urutannya: {cap(d)} : {cap(c)} terbalik, jadi salah."))
    for prem, ans, wrong, expl in kesimpulan_soal(rng):
        text = prem.replace("\n", "\n\n") if "\n" in prem else f"{prem}\n\nKesimpulan yang paling tepat adalah …"
        items.append(("logika", text, ans, wrong, expl))

    keys = (list("ABCD") * (len(items) // 4 + 1))[:len(items)]
    rng.shuffle(keys)
    qs = []
    for i, ((jenis, text, ans, wrong, expl), key) in enumerate(zip(items, keys), 1):
        assert len(wrong) >= 3 and ans not in wrong[:3], (text, wrong)
        q = {"no": i, "text": text, "options": susun(rng, key, ans, wrong), "answer": key,
             "explain": expl, "kind": jenis}
        if jenis in ("sinonim", "antonim", "analogi"):
            q["big"] = True          # soal singkat ditampilkan besar di tengah
        qs.append(q)
    assert draw == 30, "sesuaikan mix bila draw diubah"
    return {
        "no": no,
        "title": "Penalaran Verbal",
        "subtitle": "Sinonim, Antonim, Analogi & Penarikan Kesimpulan",
        "minutes": 10,
        "draw": draw,
        # komposisi per tes; jumlahnya harus sama dengan draw
        "mix": {"sinonim": 8, "antonim": 8, "analogi": 7, "logika": 7},
        "instruction": ("Soal terdiri atas sinonim, antonim, analogi, dan penarikan kesimpulan. Tanda == berarti cari SINONIM (persamaan kata), contoh: AKURAT == tepat. Tanda >< berarti cari ANTONIM (lawan kata), contoh: ABADI >< fana. Analogi ditulis A : B = C : …, cari kata yang hubungannya sama. "
                        "Untuk soal kesimpulan, anggap semua pernyataan benar dan jawab hanya "
                        "berdasarkan pernyataan tersebut, bukan berdasarkan pengetahuan umum."),
        "questions": qs,
    }
