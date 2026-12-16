"""Subtes Hitung Pecahan untuk Paket 3 (dipakai oleh buat_paket3.py).

Tulisan "a/b" di teks soal dan pilihan ditampilkan sebagai pecahan bersusun oleh website
(field "math": true). Setiap soal diperiksa: tepat satu pilihan bernilai sama dengan jawaban.
"""
from fractions import Fraction as Fr
from math import gcd


def s(f):
    f = Fr(f)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def raw(n, d):
    """Pecahan apa adanya, tanpa disederhanakan (untuk pengecoh seperti 21/18)."""
    return str(n) if d == 1 else f"{n}/{d}"


def proper(rng, lo=2, hi=9):
    while True:
        b = rng.randint(lo, hi)
        a = rng.randint(1, b - 1)
        if gcd(a, b) == 1:
            return a, b


def any_frac(rng, lo=2, hi=9):
    while True:
        a, b = rng.randint(1, hi), rng.randint(lo, hi)
        if gcd(a, b) == 1 and a != b:
            return a, b


def int_distractors(rng, x, extra):
    pool = [v for v in extra if isinstance(v, int) and v > 0 and v != x]
    pool += [x + d for d in (-3, -2, -1, 1, 2, 3) if x + d > 0]
    out = list(dict.fromkeys(pool))
    head = out[:2]                      # dua pengecoh dari salah langkah yang umum
    rest = out[2:]
    rng.shuffle(rest)
    return [str(v) for v in head + rest[:1]]


def t_missing_mul(rng):
    while True:
        a, b = proper(rng)
        k = rng.randint(1, 4)
        c = a * k
        x = c * b // a
        if x <= 40 and c <= 12:
            break
    wrong = [c * a // b if (c * a) % b == 0 else None, c + b, x + a]
    opts = int_distractors(rng, x, wrong)
    return (f"… × {a}/{b} = {c}", str(x), opts,
            f"… = {c} : {a}/{b} = {c} × {b}/{a} = {x}. Cek: {x} × {a}/{b} = {c}.")


def t_missing_div(rng):
    while True:
        a, b = proper(rng)
        k = rng.randint(1, 5)
        c = b * k
        x = c * a // b
        if c <= 24:
            break
    wrong = [c * b // a if (c * b) % a == 0 else None, c - a, x * 2]
    opts = int_distractors(rng, x, wrong)
    return (f"… : {a}/{b} = {c}", str(x), opts,
            f"… = {c} × {a}/{b} = {x}. Cek: {x} : {a}/{b} = {x} × {b}/{a} = {c}.")


def t_div(rng):
    while True:
        a, b = proper(rng)
        c, d = any_frac(rng)
        n, m = a * d, b * c
        if gcd(n, m) == 1 and n != m and a * c != b * d:
            break
    ans = raw(n, m)
    opts = [raw(a * c, b * d), raw(b * d, a * c), raw(m, n)]
    return (f"{a}/{b} : {c}/{d} = …", ans, opts,
            f"Membagi dengan pecahan = mengalikan dengan kebalikannya: {a}/{b} × {d}/{c} = {a * d}/{b * c}.")


def t_mul(rng):
    while True:
        a, b = proper(rng)
        c, d = any_frac(rng)
        p = Fr(a * c, b * d)
        if p != 1 and Fr(a * d, b * c) != p and Fr(a + c, b + d) != p:
            break
    ans = s(p)
    opts = [s(Fr(a * d, b * c)), s(Fr(a + c, b + d)), s(Fr(a * c + 1, b * d))]
    note = "" if p.numerator == a * c else f" = {ans}"
    return (f"{a}/{b} × {c}/{d} = …", ans, opts,
            f"Kalikan pembilang dengan pembilang, penyebut dengan penyebut: {a * c}/{b * d}{note}.")


def t_add(rng, minus=False):
    while True:
        a, b = proper(rng)
        c, d = proper(rng)
        if b == d:
            continue
        r = Fr(a, b) - Fr(c, d) if minus else Fr(a, b) + Fr(c, d)
        if r > 0 and r.denominator <= 72:
            break
    op = "−" if minus else "+"
    ans = s(r)
    # salah umum: pembilang dijumlah/dikurang, penyebut dijumlah
    naive = Fr(abs(a - c) or 1, b + d) if minus else Fr(a + c, b + d)
    opts = [s(naive), s(r + Fr(1, r.denominator)), s(r - Fr(1, r.denominator)) if r > Fr(1, r.denominator) else s(r + Fr(2, r.denominator))]
    L = b * d // gcd(b, d)
    return (f"{a}/{b} {op} {c}/{d} = …", ans, opts,
            f"Samakan penyebut menjadi {L}: {a * L // b}/{L} {op} {c * L // d}/{L} = "
            f"{(a * L // b) - (c * L // d) if minus else (a * L // b) + (c * L // d)}/{L}"
            + ("" if Fr((a * L // b) - (c * L // d) if minus else (a * L // b) + (c * L // d), L).denominator == L else f" = {ans}") + ".")


def value(t):
    return Fr(t)


def build_pecahan(no, rng, n=200, draw=20):
    makers = ([t_missing_mul] * 4 + [t_missing_div] * 4 + [t_div] * 4 + [t_mul] * 4 +
              [t_add] * 2 + [lambda r: t_add(r, True)] * 2) * (n // 20)
    rng.shuffle(makers)
    keys = list("ABCD") * (n // 4)
    rng.shuffle(keys)
    qs, seen = [], set()
    for i, (mk, key) in enumerate(zip(makers, keys), 1):
        while True:
            text, ans, wrong, explain = mk(rng)
            if text in seen:
                continue
            wrong = list(dict.fromkeys(w for w in wrong if w != ans))
            vals = [value(w) for w in wrong]
            if len(wrong) == 3 and value(ans) not in vals and len(set(vals)) == 3:
                seen.add(text)
                break
        opts = wrong[:]
        opts.insert("ABCD".index(key), ans)
        assert sum(value(o) == value(ans) for o in opts) == 1
        qs.append({
            "no": i,
            "text": text,
            "math": True,
            "options": [{"key": k, "text": o} for k, o in zip("ABCD", opts)],
            "answer": key,
            "explain": explain,
        })
    return {
        "no": no,
        "title": "Hitung Pecahan",
        "subtitle": "Tes Kecepatan Berhitung (Pecahan)",
        "minutes": 5,
        "draw": draw,
        "instruction": ("Hitung dengan cepat dan teliti. Titik-titik (…) adalah bilangan yang dicari. "
                        "Ingat: membagi dengan pecahan sama dengan mengalikan dengan kebalikannya "
                        "(a/b : c/d = a/b × d/c)."),
        "questions": qs,
    }
