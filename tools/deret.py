"""Subtes Deret Angka untuk Paket 3 (dipakai oleh buat_paket3.py).

Setiap pola membuat deret lengkap, lalu satu suku disembunyikan: biasanya suku berikutnya,
kadang suku di tengah. Pengecoh dibuat dari salah pola yang umum (mis. memakai selisih terakhir
untuk deret bertingkat) dan angka di dekat jawaban. Kunci dihitung dari rumus, bukan diketik.
"""


def p_aritmetika(rng):
    a, d = rng.randint(2, 60), rng.choice([-9, -7, -6, -4, -3, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 15])
    if d < 0:
        a += 80
    s = [a + i * d for i in range(7)]
    return s, f"Setiap suku {'ditambah' if d > 0 else 'dikurangi'} {abs(d)}.", [s[-1] + d + 1, s[-1] - d]


def p_geometri(rng):
    a, r = rng.randint(1, 6), rng.choice([2, 2, 3])
    s = [a * r ** i for i in range(6 if r == 2 else 5)]
    return s, f"Setiap suku dikali {r}.", [s[-1] + s[-1] // 2, s[-1] * r + r]


def p_bertingkat(rng):
    a, d0, dd = rng.randint(1, 20), rng.randint(1, 6), rng.randint(1, 4)
    s = [a]
    for i in range(6):
        s.append(s[-1] + d0 + i * dd)
    last_d = s[-1] - s[-2]
    return s, (f"Selisihnya bertambah {dd}: " + ", ".join(f"+{s[i + 1] - s[i]}" for i in range(len(s) - 1)) + "."), \
        [s[-1] + last_d - dd, s[-1] + last_d + 2 * dd]


def p_selang_seling(rng):
    a, b = rng.randint(1, 30), rng.randint(1, 30)
    d1, d2 = rng.choice([2, 3, 4, 5, 6]), rng.choice([-3, -2, 2, 3, 4, 5, 7])
    if d2 < 0:
        b += 40
    s = []
    for i in range(8):
        s.append(a + (i // 2) * d1 if i % 2 == 0 else b + (i // 2) * d2)
    return s, (f"Ada dua deret yang berselang-seling: suku ganjil ({a}, {a + d1}, …) {'+' if d1 > 0 else '−'}{abs(d1)}, "
               f"suku genap ({b}, {b + d2}, …) {'+' if d2 > 0 else '−'}{abs(d2)}."), \
        [s[-2] + d2, s[-1] + d1]


def p_dua_operasi(rng):
    a, k = rng.randint(1, 6), rng.randint(1, 5)
    m = rng.choice([2, 3])
    s = [a]
    for i in range(6):
        s.append(s[-1] * m if i % 2 == 0 else s[-1] + k)
    return s, f"Operasi bergantian: ×{m}, lalu +{k}, dan seterusnya.", [s[-1] + k, s[-1] * m + k]


def p_tambah_kurang(rng):
    a, x, y = rng.randint(10, 40), rng.randint(5, 12), rng.randint(2, 6)
    if x == y:
        x += 1
    s = [a]
    for i in range(7):
        s.append(s[-1] + x if i % 2 == 0 else s[-1] - y)
    return s, f"Operasi bergantian: +{x}, lalu −{y}.", [s[-1] - y, s[-1] + x - y]


def p_kuadrat(rng):
    n0, c = rng.randint(1, 6), rng.choice([0, 0, 1, -1, 2, 3])
    s = [(n0 + i) ** 2 + c for i in range(6)]
    tail = "" if c == 0 else f" {'ditambah' if c > 0 else 'dikurangi'} {abs(c)}"
    return s, f"Bilangan kuadrat berurutan{tail}: {n0}², {n0 + 1}², {n0 + 2}², …", [s[-1] + (s[-1] - s[-2]), s[-1] + 2 * (n0 + 5)]


def p_kubik(rng):
    n0 = rng.randint(1, 4)
    s = [(n0 + i) ** 3 for i in range(5)]
    return s, f"Bilangan pangkat tiga berurutan: {n0}³, {n0 + 1}³, {n0 + 2}³, …", [s[-1] + (s[-1] - s[-2]), (n0 + 5) ** 2]


def p_fibonacci(rng):
    a, b = rng.randint(1, 9), rng.randint(1, 9)
    s = [a, b]
    for _ in range(5):
        s.append(s[-1] + s[-2])
    return s, "Setiap suku adalah jumlah dua suku sebelumnya.", [s[-1] + s[-3], 2 * s[-1]]


def p_selisih_kali(rng):
    a, d0, r = rng.randint(1, 15), rng.randint(1, 3), 2
    s, d = [a], d0
    for _ in range(6):
        s.append(s[-1] + d)
        d *= r
    return s, f"Selisihnya selalu dikali 2: " + ", ".join(f"+{s[i + 1] - s[i]}" for i in range(len(s) - 1)) + ".", \
        [s[-1] + (s[-1] - s[-2]), s[-1] + 3 * (s[-1] - s[-2])]


def p_kali_naik(rng):
    a = rng.randint(1, 4)
    s = [a]
    for i in range(1, 6):
        s.append(s[-1] * (i + 1))
    return s, "Pengali bertambah 1: ×2, ×3, ×4, ×5, …", [s[-1] * 5, s[-1] * 6 + 1]


POLA = [(p_aritmetika, 3), (p_geometri, 2), (p_bertingkat, 3), (p_selang_seling, 3), (p_dua_operasi, 2),
        (p_tambah_kurang, 2), (p_kuadrat, 2), (p_kubik, 1), (p_fibonacci, 2), (p_selisih_kali, 2), (p_kali_naik, 1)]


def build_deret(no, rng, n=220, draw=20):
    makers = [f for f, w in POLA for _ in range(w)]
    keys = (list("ABCD") * (n // 4 + 1))[:n]
    rng.shuffle(keys)
    qs, seen = [], set()
    for i in range(n):
        while True:
            f = rng.choice(makers)
            seq, why, traps = f(rng)
            if min(seq) < 0 or max(seq) > 5000:
                continue
            tengah = rng.random() < 0.25 and len(seq) >= 6
            if tengah:
                hide = rng.randint(2, len(seq) - 2)
                ans = seq[hide]
                shown = [str(v) if j != hide else "…" for j, v in enumerate(seq)]
                text = ", ".join(shown)
                tanya = "angka yang hilang"
                traps = [(seq[hide - 1] + seq[hide + 1]) // 2 + 1]   # tebakan "rata-rata tetangga" yang meleset
            else:
                ans = seq[-1]
                text = ", ".join(str(v) for v in seq[:-1]) + ", …"
                tanya = "angka berikutnya"
            if text in seen:
                continue
            step = max(1, abs(ans) // 20)
            near = [ans + step * k for k in (-3, -2, -1, 1, 2, 3)]
            rng.shuffle(near)
            wrong = list(dict.fromkeys(t for t in traps + near if t != ans and t >= 0))[:3]
            if len(wrong) < 3:
                continue
            seen.add(text)
            break
        key = keys[i]
        opts = wrong[:]
        rng.shuffle(opts)
        opts.insert("ABCD".index(key), ans)
        qs.append({
            "no": i + 1,
            "text": text,
            "big": True,
            "options": [{"key": k, "text": str(v)} for k, v in zip("ABCD", opts)],
            "answer": key,
            "explain": f"{why} Jadi {tanya} adalah {ans}.",
        })
    return {
        "no": no,
        "title": "Deret Angka",
        "subtitle": "Tes Penalaran Numerik (Number Series)",
        "minutes": 8,
        "draw": draw,
        "instruction": ("Temukan pola pada deret angka, lalu tentukan angka yang menggantikan tanda titik-titik (…). "
                        "Titik-titik bisa berada di akhir deret (angka berikutnya) atau di tengah (angka yang hilang). "
                        "Pola bisa berupa penjumlahan, perkalian, selisih yang bertingkat, bilangan kuadrat, "
                        "atau dua deret yang berselang-seling."),
        "questions": qs,
    }
