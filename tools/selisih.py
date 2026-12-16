"""Subtes Selisih Angka dan Selisih Huruf untuk Paket 3 (dipakai oleh buat_paket3.py).

Aturan (sesuai contoh referensi):
- Ada tiga angka/huruf. Urutkan dulu, lalu cari mana dari dua angka/huruf di pinggir
  yang selisihnya paling dekat dengan angka/huruf yang di tengah.
- Selisih angka: tiga angka berlabel A, B, C; jawabannya label angka tersebut.
- Selisih huruf: tiga huruf ditampilkan urut (huruf tengah selalu di tengah);
  pilihannya dua huruf di pinggir.
Setiap soal dijamin tidak seri (dua selisih tidak pernah sama).
"""
import string

ABC = string.ascii_uppercase


def balanced(keys, n, rng):
    out = (list(keys) * (n // len(keys) + 1))[:n]
    rng.shuffle(out)
    return out


def angka_range(i, n):
    third = n // 3
    if i < third:
        return 1, 60, 12
    if i < 2 * third:
        return 20, 250, 30
    return 100, 999, 60


def build_selisih_angka(no, rng, n=210, draw=30):
    targets = balanced("ABC", n, rng)
    qs, seen = [], set()
    for i, tgt in enumerate(targets):
        lo, hi, spread = angka_range(i, n)
        while True:
            m = rng.randint(lo + spread, hi - spread)
            d1, d2 = rng.randint(1, spread), rng.randint(1, spread)
            # makin ke belakang, kedua selisih makin mirip (lebih sulit)
            if d1 != d2 and abs(d1 - d2) <= max(2, spread // (1 + i // 10)) and (m, d1, d2) not in seen:
                seen.add((m, d1, d2))
                break
        low, high = m - d1, m + d2
        near, far = (low, high) if d1 < d2 else (high, low)
        others = [m, far]
        rng.shuffle(others)
        labels = [k for k in "ABC" if k != tgt]
        place = {tgt: near, labels[0]: others[0], labels[1]: others[1]}
        lab = {v: k for k, v in place.items()}
        assert lab[near] == tgt
        qs.append({
            "no": i + 1,
            "text": "Angka mana yang selisihnya paling dekat dengan angka tengah (setelah diurutkan)?",
            "show": {"dir": "col", "items": [{"k": k, "v": str(place[k])} for k in "ABC"]},
            "tiles": True,
            "options": [{"key": k, "text": k} for k in "ABC"],
            "answer": tgt,
            "explain": f"Urutkan: {low}, {m}, {high}. Angka tengahnya {m} ({lab[m]}). "
                       f"{m} − {low} = {d1} dan {high} − {m} = {d2}. Selisih terkecil {min(d1, d2)}, "
                       f"jadi jawabannya {tgt} ({near}).",
        })
    return {
        "no": no,
        "title": "Selisih Angka",
        "subtitle": "Tes Kecepatan & Ketelitian Numerik",
        "minutes": 4,
        "draw": draw,
        "instruction": ("Setiap soal berisi tiga angka berlabel A, B, dan C. Urutkan angka-angka itu dari yang terkecil, "
                        "lalu tentukan angka mana yang memiliki selisih paling dekat dengan angka yang di tengah. "
                        "Contoh: 5 (A), 9 (B), 14 (C). Angka tengahnya 9; 9 − 5 = 4 dan 14 − 9 = 5, jadi jawabannya A."),
        "questions": qs,
    }


def between(a, b):
    lo, hi = sorted((a, b))
    mid = ABC[lo + 1:hi]
    return ", ".join(mid) if mid else "tidak ada"


def build_selisih_huruf(no, rng, n=210, draw=30):
    targets = balanced("AB", n, rng)
    qs, seen = [], set()
    for i, tgt in enumerate(targets):
        while True:
            maxgap = 7 if i < n // 2 else 11
            while True:
                m = rng.randint(1, 24)
                d1, d2 = rng.randint(1, maxgap), rng.randint(1, maxgap)
                if d1 != d2 and m - d1 >= 0 and m + d2 <= 25 and abs(d1 - d2) <= (3 if i < n // 2 else 2):
                    break
            low, high = m - d1, m + d2
            near = low if d1 < d2 else high
            # pilihan A = huruf pinggir kiri (terkecil), B = huruf pinggir kanan (terbesar);
            # target menentukan sisi mana yang benar, jadi tukar posisi bila perlu.
            if (tgt == "A") != (near == low):
                # cerminkan soal agar huruf terdekat berada di sisi target
                low, high = m - d2, m + d1
                if low < 0 or high > 25:
                    shift = -low if low < 0 else 25 - high
                    low, m, high = low + shift, m + shift, high + shift
                d1, d2 = m - low, high - m
                near = low if d1 < d2 else high
            if (low, m, high) not in seen:
                seen.add((low, m, high))
                break
        assert (near == low) == (tgt == "A")
        shown = [low, m, high]          # huruf tengah selalu ditampilkan di tengah
        qs.append({
            "no": i + 1,
            "text": "Huruf pinggir mana yang jaraknya paling dekat dengan huruf tengah?",
            "show": {"dir": "row", "items": [{"v": ABC[x]} for x in shown]},
            "tiles": True,
            "options": [{"key": "A", "text": ABC[low]}, {"key": "B", "text": ABC[high]}],
            "answer": tgt,
            "explain": f"Huruf tengahnya {ABC[m]}. "
                       f"Dari {ABC[low]} ke {ABC[m]} berjarak {d1} (di antaranya: {between(low, m)}); "
                       f"dari {ABC[m]} ke {ABC[high]} berjarak {d2} (di antaranya: {between(m, high)}). "
                       f"Jadi yang paling dekat adalah {ABC[near]}.",
        })
    return {
        "no": no,
        "title": "Selisih Huruf",
        "subtitle": "Tes Kecepatan & Ketelitian Abjad",
        "minutes": 4,
        "draw": draw,
        "instruction": ("Setiap soal berisi tiga huruf yang sudah urut sesuai abjad. Tentukan huruf pinggir mana yang "
                        "jaraknya paling dekat dengan huruf yang di tengah. Contoh: G, I, L. Huruf tengahnya I; dari G "
                        "ke I hanya dilewati H, sedangkan dari I ke L dilewati J dan K. Jadi jawabannya G."),
        "questions": qs,
    }
