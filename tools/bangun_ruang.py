"""Subtes Bangun Ruang untuk Paket 3 (dipakai oleh buat_paket3.py).

Tiga jenis soal, semuanya bergambar SVG:
- hitung   : menghitung jumlah kubus pada susunan (gambar isometrik)
- lengkapi : berapa kubus lagi agar susunan menjadi balok utuh
- jaring   : memilih jaring-jaring yang bisa / tidak bisa dilipat menjadi kubus

Susunan kubus dibuat sebagai "peta tinggi" yang makin rendah ke arah depan, jadi permukaan atas
setiap tumpukan selalu terlihat dan tidak ada kubus yang tersembunyi tanpa penyangga.
Keabsahan jaring-jaring diperiksa dengan simulasi menggelindingkan kubus.
"""
import math
from itertools import product

S = 30                      # sisi kubus (px)
CX, CY = math.cos(math.pi / 6) * S, math.sin(math.pi / 6) * S


def iso(x, y, z):
    return ((x - y) * CX, (x + y) * CY - z * S)


def poly(pts, fill):
    d = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    return f'<polygon points="{d}" fill="{fill}" stroke="#0f2a4a" stroke-width="1.4" stroke-linejoin="round"/>'


def svg_tumpukan(h):
    """h[y][x] = tinggi tumpukan. x ke kanan-depan, y ke kiri-depan."""
    D, W = len(h), len(h[0])
    cubes = [(x, y, z) for y in range(D) for x in range(W) for z in range(h[y][x])]
    cubes.sort(key=lambda c: (c[0] + c[1], c[2]))
    body = []
    for x, y, z in cubes:
        top = [iso(x, y, z + 1), iso(x + 1, y, z + 1), iso(x + 1, y + 1, z + 1), iso(x, y + 1, z + 1)]
        left = [iso(x, y + 1, z + 1), iso(x + 1, y + 1, z + 1), iso(x + 1, y + 1, z), iso(x, y + 1, z)]
        right = [iso(x + 1, y, z + 1), iso(x + 1, y + 1, z + 1), iso(x + 1, y + 1, z), iso(x + 1, y, z)]
        body += [poly(left, "#9fb6cf"), poly(right, "#6f8db0"), poly(top, "#e4edf6")]
    xs = [p for c in cubes for p in (iso(c[0], c[1] + 1, 0)[0], iso(c[0] + 1, c[1], 0)[0])]
    ys = [iso(c[0], c[1], c[2] + 1)[1] for c in cubes] + [iso(c[0] + 1, c[1] + 1, 0)[1] for c in cubes]
    pad = 16
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    w, hh = x1 - x0, y1 - y0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {hh:.0f}" '
            f'width="{max(w, 300):.0f}" height="{hh:.0f}">{"".join(body)}</svg>')


def tumpukan_acak(rng, W, D, hmax):
    """Peta tinggi yang tidak naik ke arah depan (x atau y bertambah)."""
    while True:
        h = [[0] * W for _ in range(D)]
        for y in range(D):
            for x in range(W):
                batas = hmax
                if x > 0:
                    batas = min(batas, h[y][x - 1])
                if y > 0:
                    batas = min(batas, h[y - 1][x])
                lo = 1 if (x == 0 and y == 0) else 0
                h[y][x] = rng.randint(lo, batas) if batas >= lo else 0
        n = sum(map(sum, h))
        if h[0][0] == hmax and n >= W * D // 2 + 2 and all(any(r) for r in h) and any(r[-1] for r in h):
            return h


# ---------------- jaring-jaring ----------------
def norm(cells):
    mx, my = min(c[0] for c in cells), min(c[1] for c in cells)
    return tuple(sorted((x - mx, y - my) for x, y in cells))


def varian(cells):
    out = set()
    for flip in (False, True):
        cs = [(-x, y) if flip else (x, y) for x, y in cells]
        for _ in range(4):
            cs = [(y, -x) for x, y in cs]
            out.add(norm(cs))
    return out


def semua_heksomino():
    shapes = {norm([(0, 0)])}
    for _ in range(5):
        nxt = set()
        for sh in shapes:
            for x, y in sh:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    c = (x + dx, y + dy)
                    if c not in sh:
                        nxt.add(min(varian(list(sh) + [c])))
        shapes = nxt
    return sorted(shapes)


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


ROLL = {  # rotasi dunia saat kubus digelindingkan ke arah sel tetangga
    (1, 0): ((0, 0, 1), (0, 1, 0), (-1, 0, 0)),
    (-1, 0): ((0, 0, -1), (0, 1, 0), (1, 0, 0)),
    (0, 1): ((1, 0, 0), (0, 0, -1), (0, 1, 0)),
    (0, -1): ((1, 0, 0), (0, 0, 1), (0, -1, 0)),
}


def bisa_jadi_kubus(cells):
    cells = set(cells)
    start = min(cells)
    eye = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    seen, stack, faces = {start}, [(start, eye)], set()
    while stack:
        c, R = stack.pop()
        # sisi kubus yang sedang menempel di lantai = R^T * (0,0,-1)
        faces.add(tuple(-R[2][i] for i in range(3)))
        for d, M in ROLL.items():
            nb = (c[0] + d[0], c[1] + d[1])
            if nb in cells and nb not in seen:
                seen.add(nb)
                stack.append((nb, mat_mul(M, R)))
    return len(faces) == 6


def svg_jaring_pilihan(shapes):
    s, gap, panel = 22, 24, 150
    body = []
    for i, sh in enumerate(shapes):
        W = max(x for x, _ in sh) + 1
        H = max(y for _, y in sh) + 1
        ox = i * (panel + gap) + (panel - W * s) / 2
        oy = 12 + (150 - H * s) / 2
        body.append(f'<rect x="{i * (panel + gap)}" y="4" width="{panel}" height="160" rx="10" fill="#fff" stroke="#c9d3df" stroke-width="2"/>')
        for x, y in sh:
            body.append(f'<rect x="{ox + x * s:.1f}" y="{oy + y * s:.1f}" width="{s}" height="{s}" fill="#e4edf6" stroke="#0f2a4a" stroke-width="1.6"/>')
        body.append(f'<text x="{i * (panel + gap) + panel / 2}" y="190" text-anchor="middle" font-family="Arial, sans-serif" '
                    f'font-size="18" font-weight="700" fill="#334">{"ABCD"[i]}</text>')
    w = 4 * panel + 3 * gap
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 200" width="{w}" height="200">{"".join(body)}</svg>'


def acak_orientasi(rng, sh):
    return rng.choice(sorted(varian(sh)))



# ---------------- kubus dari jaring-jaring ----------------
def lipat(cells):
    """Peta sel -> normal sisi kubus (kerangka kubus, tangan kanan). Dunia: X kanan, Y atas layar, Z atas."""
    cells = set(cells)
    start = min(cells)
    eye = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    seen, stack, out = {start}, [(start, eye)], {}
    while stack:
        c, R = stack.pop()
        out[c] = tuple(-R[2][i] for i in range(3))
        for d, M in ROLL.items():
            nb = (c[0] + d[0], c[1] + d[1])
            if nb in cells and nb not in seen:
                seen.add(nb)
                stack.append((nb, mat_mul(M, R)))
    return out


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def tampak_sah(top, left, right):
    """Tampak isometrik (atas, kiri, kanan) mungkin terjadi bila kiri × kanan = atas."""
    return cross(left, right) == top


SIMBOL = ["lingkaran hitam", "lingkaran kosong", "tanda tambah", "kotak hitam", "lingkaran bertitik", "empat titik"]
# Catatan: tanda silang (×) sengaja tidak dipakai; di sisi atas kubus yang miring 45° ia mirip tanda tambah.


def simbol_svg(k):
    """Simbol di kotak satuan [0,1]². Semua simetris putar 90° dan simetris cermin."""
    c = "#0f2a4a"
    ns = 'vector-effect="non-scaling-stroke"'
    return [
        f'<circle cx=".5" cy=".5" r=".26" fill="{c}"/>',
        f'<circle cx=".5" cy=".5" r=".26" fill="none" stroke="{c}" stroke-width="3" {ns}/>',
        f'<rect x=".42" y=".2" width=".16" height=".6" fill="{c}"/><rect x=".2" y=".42" width=".6" height=".16" fill="{c}"/>',
        f'<rect x=".27" y=".27" width=".46" height=".46" fill="{c}"/>',
        f'<circle cx=".5" cy=".5" r=".28" fill="none" stroke="{c}" stroke-width="2.5" {ns}/><circle cx=".5" cy=".5" r=".1" fill="{c}"/>',
        "".join(f'<circle cx="{x}" cy="{y}" r=".09" fill="{c}"/>' for x in (.28, .72) for y in (.28, .72)),
    ][k]


def muka(P, u, v, fill, k):
    m = f"matrix({u[0]:.2f} {u[1]:.2f} {v[0]:.2f} {v[1]:.2f} {P[0]:.2f} {P[1]:.2f})"
    return (f'<g transform="{m}"><path d="M0,0 L1,0 L1,1 L0,1 Z" fill="{fill}" stroke="#0f2a4a" stroke-width="1.6" '
            f'vector-effect="non-scaling-stroke"/>{simbol_svg(k)}</g>')


def kubus_svg(ox, oy, sym_top, sym_left, sym_right, size=52):
    cx, cy = math.cos(math.pi / 6) * size, math.sin(math.pi / 6) * size
    pt = lambda x, y, z: (ox + (x - y) * cx, oy + (x + y) * cy - z * size)
    sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
    top_P = pt(0, 0, 1)
    right_P, left_P = pt(1, 0, 1), pt(0, 1, 1)
    return "".join([
        muka(top_P, sub(pt(1, 0, 1), top_P), sub(pt(0, 1, 1), top_P), "#ffffff", sym_top),
        muka(right_P, sub(pt(1, 1, 1), right_P), sub(pt(1, 0, 0), right_P), "#dbe6f1", sym_right),
        muka(left_P, sub(pt(1, 1, 1), left_P), sub(pt(0, 1, 0), left_P), "#eef3f8", sym_left),
    ])


def svg_kubus_jaring(cells, sym, triples):
    s = 40
    W = max(x for x, _ in cells) + 1
    H = max(y for _, y in cells) + 1
    width = 660
    ox = (width - W * s) / 2
    body = [f'<rect x="{ox - 14}" y="6" width="{W * s + 28}" height="{H * s + 28}" rx="10" fill="#eef6f5" stroke="#c9d3df" stroke-width="2"/>']
    for (x, y) in cells:
        body.append(f'<g transform="matrix({s} 0 0 {s} {ox + x * s} {20 + y * s})"><path d="M0,0 L1,0 L1,1 L0,1 Z" fill="#fff" '
                    f'stroke="#0f2a4a" stroke-width="1.6" vector-effect="non-scaling-stroke"/>{simbol_svg(sym[(x, y)])}</g>')
    y0 = H * s + 60
    panel, gap = 150, 20
    for i, (t, l, r) in enumerate(triples):
        px = i * (panel + gap)
        body.append(f'<rect x="{px}" y="{y0}" width="{panel}" height="170" rx="10" fill="#fff" stroke="#c9d3df" stroke-width="2"/>')
        body.append(kubus_svg(px + panel / 2, y0 + 58, t, l, r))
        body.append(f'<text x="{px + panel / 2}" y="{y0 + 196}" text-anchor="middle" font-family="Arial, sans-serif" '
                    f'font-size="18" font-weight="700" fill="#334">{"ABCD"[i]}</text>')
    h = y0 + 206
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {width + 8} {h}" width="{width + 8}" height="{h}">'
            f'{"".join(body)}</svg>')


def soal_kubus_jaring(rng, valid_nets):
    """Satu soal: jaring bersimbol + 1 tampak kubus sah + 3 tampak tidak sah."""
    cells = acak_orientasi(rng, rng.choice(valid_nets))
    normal = lipat(cells)
    syms = list(range(6))
    rng.shuffle(syms)
    sym = {c: syms[i] for i, c in enumerate(sorted(cells))}
    by_n = {normal[c]: sym[c] for c in cells}
    ns = list(by_n)
    adj = lambda a, b: a != b and a != tuple(-v for v in b)
    sah, cermin, berhadap = [], [], []
    for t in ns:
        for l in ns:
            for r in ns:
                if len({t, l, r}) < 3:
                    continue
                trip = (by_n[t], by_n[l], by_n[r])
                if adj(t, l) and adj(t, r) and adj(l, r):
                    (sah if tampak_sah(t, l, r) else cermin).append(trip)
                else:
                    berhadap.append(trip)
    benar = rng.choice(sah)
    salah = rng.sample(cermin, 2) + [rng.choice(berhadap)]
    lawan = {}
    for n, k in by_n.items():
        lawan[k] = by_n[tuple(-v for v in n)]
    pasangan = sorted({tuple(sorted((k, lawan[k]))) for k in lawan})
    expl = ("Sisi yang berhadapan pada jaring-jaring: " + "; ".join(f"{SIMBOL[a]} – {SIMBOL[b]}" for a, b in pasangan) +
            ". Dua sisi yang berhadapan tidak mungkin terlihat bersamaan. Pada pilihan yang benar, urutan ketiga sisi "
            "di sekitar sudut kubus sama dengan jaring-jaringnya; pilihan lain menampilkan sisi yang berhadapan atau "
            "urutannya terbalik seperti bayangan cermin.")
    return cells, sym, benar, salah, expl


# ---------------- soal hitungan (dadu, kubus dicat, luas) ----------------
def soal_dadu(rng, n):
    out, seen = [], set()
    while len(out) < n:
        t, f, r = rng.sample(range(1, 7), 3)
        if 7 in (t + f, t + r, f + r):
            continue
        jenis = rng.choice(["tersembunyi", "bawah_belakang", "guling_kanan", "guling_depan"])
        if (t, f, r, jenis) in seen:
            continue
        seen.add((t, f, r, jenis))
        awal = (f"Pada dadu standar, jumlah titik pada dua sisi yang berhadapan selalu 7. Sebuah dadu diletakkan "
                f"dengan sisi atas {t}, sisi depan {f}, dan sisi kanan {r}. ")
        if jenis == "tersembunyi":
            ans = 21 - (t + f + r)
            q = "Berapa jumlah titik pada sisi bawah, belakang, dan kiri?"
            ex = f"Bawah = 7 − {t} = {7 - t}, belakang = 7 − {f} = {7 - f}, kiri = 7 − {r} = {7 - r}. Jumlahnya {ans}."
            extra = [t + f + r, 21 - ans + 1]
        elif jenis == "bawah_belakang":
            ans = 14 - t - f
            q = "Berapa jumlah titik pada sisi bawah dan sisi belakang?"
            ex = f"Bawah = 7 − {t} = {7 - t}, belakang = 7 − {f} = {7 - f}. Jumlahnya {ans}."
            extra = [t + f, 14 - t - r]
        elif jenis == "guling_kanan":
            ans = 7 - r
            q = "Dadu digulingkan satu kali ke arah kanan. Berapa titik pada sisi atas sekarang?"
            ex = f"Saat digulingkan ke kanan, sisi kiri naik ke atas. Sisi kiri = 7 − {r} = {ans}."
            extra = [r, 7 - t, f]
        else:
            ans = 7 - f
            q = "Dadu digulingkan satu kali ke arah depan. Berapa titik pada sisi atas sekarang?"
            ex = f"Saat digulingkan ke depan, sisi belakang naik ke atas. Sisi belakang = 7 − {f} = {ans}."
            extra = [f, 7 - t, r]
        out.append((awal + q, ans, extra, ex, "titik"))
    return out


def soal_cat(rng, n):
    out, seen = [], set()
    nama = {3: "tepat tiga sisi", 2: "tepat dua sisi", 1: "tepat satu sisi", 0: "tidak ada sisi"}
    while len(out) < n:
        if rng.random() < 0.45:
            k = rng.randint(3, 6)
            a = b = c = k
            benda = f"Sebuah kubus kayu berukuran {k} × {k} × {k}"
        else:
            a, b, c = sorted(rng.sample(range(2, 8), 3), reverse=True)
            benda = f"Sebuah balok kayu berukuran {a} × {b} × {c}"
        x, y, z = a - 2, b - 2, c - 2
        hasil = {3: 8, 2: 4 * (x + y + z), 1: 2 * (x * y + y * z + x * z), 0: x * y * z}
        assert sum(hasil.values()) == a * b * c
        jenis = rng.choice([2, 1, 0, 2, 1, 3] if min(a, b, c) > 2 else [3, 2, 1])
        if (a, b, c, jenis) in seen:
            continue
        seen.add((a, b, c, jenis))
        ans = hasil[jenis]
        text = (f"{benda} dicat seluruh permukaan luarnya, lalu dipotong menjadi kubus-kubus kecil berukuran 1 × 1 × 1. "
                f"Berapa banyak kubus kecil yang {'tidak terkena cat sama sekali' if jenis == 0 else 'terkena cat pada ' + nama[jenis]}?")
        ex = (f"Kubus di sudut terkena 3 sisi: 8. Di rusuk (tanpa sudut) terkena 2 sisi: 4 × ({x} + {y} + {z}) = {hasil[2]}. "
              f"Di tengah permukaan terkena 1 sisi: 2 × ({x}×{y} + {y}×{z} + {x}×{z}) = {hasil[1]}. "
              f"Di bagian dalam tidak terkena cat: {x} × {y} × {z} = {hasil[0]}. Jawabannya {ans}.")
        extra = [v for kk, v in hasil.items() if kk != jenis]
        out.append((text, ans, extra, ex, "kubus"))
    return out


def soal_luas(rng, n):
    out, seen = [], set()
    while len(out) < n:
        p, l, t = rng.randint(3, 12), rng.randint(2, 10), rng.randint(2, 9)
        jenis = rng.choice(["luas_jaring", "luas", "volume", "kubus"])
        if (p, l, t, jenis) in seen or len({p, l, t}) < 3:
            continue
        seen.add((p, l, t, jenis))
        L = 2 * (p * l + p * t + l * t)
        if jenis == "luas_jaring":
            text = (f"Sebuah jaring-jaring balok memiliki sisi alas berukuran {p} cm × {l} cm, sisi depan {p} cm × {t} cm, "
                    f"dan sisi samping {l} cm × {t} cm. Berapa luas seluruh jaring-jaring tersebut?")
            ans, extra, unit = L, [L // 2, p * l * t, L + 2 * p * l], "cm²"
            ex = f"Luas = 2 × ({p}×{l} + {p}×{t} + {l}×{t}) = 2 × {p * l + p * t + l * t} = {L} cm²."
        elif jenis == "luas":
            text = f"Berapa luas permukaan balok berukuran panjang {p} cm, lebar {l} cm, dan tinggi {t} cm?"
            ans, extra, unit = L, [L // 2, p * l * t, L - 2 * l * t], "cm²"
            ex = f"Luas permukaan = 2 × (p×l + p×t + l×t) = 2 × ({p * l} + {p * t} + {l * t}) = {L} cm²."
        elif jenis == "volume":
            text = f"Berapa volume balok berukuran panjang {p} cm, lebar {l} cm, dan tinggi {t} cm?"
            ans, extra, unit = p * l * t, [L, p * l + p * t + l * t, p * l * t + p * l], "cm³"
            ex = f"Volume = p × l × t = {p} × {l} × {t} = {p * l * t} cm³."
        else:
            k = p
            text = f"Sebuah kubus memiliki panjang rusuk {k} cm. Berapa luas permukaannya?"
            if ("kubus", k) in seen:
                continue
            seen.add(("kubus", k))
            ans, extra, unit = 6 * k * k, [k ** 3, 4 * k * k, 6 * k], "cm²"
            ex = f"Luas permukaan kubus = 6 × s² = 6 × {k}² = {6 * k * k} cm²."
        out.append((text, ans, extra, ex, unit))
    return out

# ---------------- pembangun subtes ----------------
def angka_pengecoh(rng, ans, extra=()):
    pool = [v for v in extra if v != ans and v > 0]
    near = [ans + d for d in (-3, -2, -1, 1, 2, 3) if ans + d > 0]
    rng.shuffle(near)
    return list(dict.fromkeys(pool + near))[:3]


def build_bangun_ruang(no, rng, img_dir, n_hitung=60, n_lengkapi=30, n_jaring=40, n_kubus=60,
                       n_dadu=30, n_cat=40, n_luas=30, draw=20):
    items = []
    seen = set()

    def tumpukan_unik():
        while True:
            W, D = rng.choice([(2, 2), (3, 2), (2, 3), (3, 3), (4, 2), (3, 4), (4, 3)])
            hmax = rng.choice([2, 3, 3, 4]) if W * D >= 9 else rng.choice([2, 3, 4])
            h = tumpukan_acak(rng, W, D, hmax)
            key = tuple(map(tuple, h))
            if key not in seen:
                seen.add(key)
                return h, W, D, hmax

    for _ in range(n_hitung):
        h, W, D, hmax = tumpukan_unik()
        n = sum(map(sum, h))
        terlihat_atas = sum(1 for r in h for v in r if v)       # salah umum: hanya menghitung sisi atas
        items.append(("hitung", h, "Berapa jumlah kubus pada susunan berikut?", n,
                      angka_pengecoh(rng, n, [terlihat_atas]),
                      "Hitung per tumpukan (dari belakang ke depan): "
                      + " + ".join(str(v) for r in h for v in r if v) + f" = {n} kubus."))
    for _ in range(n_lengkapi):
        h, W, D, hmax = tumpukan_unik()
        n = sum(map(sum, h))
        full = W * D * hmax
        ans = full - n
        items.append(("lengkapi", h,
                      f"Berapa kubus lagi yang diperlukan agar susunan ini menjadi balok utuh berukuran {W} × {D} × {hmax}?",
                      ans, angka_pengecoh(rng, ans, [n, full]),
                      f"Balok utuh {W} × {D} × {hmax} = {full} kubus. Susunan sekarang berisi {n} kubus. "
                      f"Kekurangannya {full} − {n} = {ans} kubus."))

    semua = semua_heksomino()
    valid = [s for s in semua if bisa_jadi_kubus(s)]
    invalid = [s for s in semua if not bisa_jadi_kubus(s)]
    assert len(semua) == 35 and len(valid) == 11, (len(semua), len(valid))
    seen_j = set()
    for i in range(n_jaring):
        cari_bisa = i % 2 == 0
        while True:
            if cari_bisa:
                benar, salah = rng.choice(valid), rng.sample(invalid, 3)
            else:
                benar, salah = rng.choice(invalid), rng.sample(valid, 3)
            key = (cari_bisa, benar, tuple(sorted(salah)))
            if key not in seen_j:
                seen_j.add(key)
                break
        items.append(("jaring", (benar, salah),
                      "Manakah jaring-jaring yang DAPAT dilipat menjadi kubus?" if cari_bisa
                      else "Manakah jaring-jaring yang TIDAK DAPAT dilipat menjadi kubus?", None, None,
                      "Hanya satu pilihan yang dapat dilipat menjadi kubus tanpa ada sisi yang bertumpuk; pada pilihan lain "
                      "ada dua sisi yang akan menempati posisi yang sama." if cari_bisa else
                      "Pilihan ini tidak dapat dilipat menjadi kubus karena ada dua sisi yang akan bertumpuk (dan satu sisi "
                      "kubus tetap terbuka). Tiga pilihan lain adalah jaring-jaring kubus yang sah."))

    seen_k = set()
    while sum(1 for it in items if it[0] == "kubus") < n_kubus:
        cells, sym, benar, salah, expl = soal_kubus_jaring(rng, valid)
        key = (cells, tuple(sorted(sym.items())))
        if key in seen_k:
            continue
        seen_k.add(key)
        items.append(("kubus", (cells, sym, benar, salah),
                      "Manakah kubus yang dapat dibentuk dari jaring-jaring berikut?", None, None, expl))
    for jenis, gen, m in (("dadu", soal_dadu, n_dadu), ("cat", soal_cat, n_cat), ("luas", soal_luas, n_luas)):
        for text, ans, extra, expl, unit in gen(rng, m):
            items.append((jenis, unit, text, ans, angka_pengecoh(rng, ans, extra), expl))

    keys = (list("ABCD") * (len(items) // 4 + 1))[:len(items)]
    rng.shuffle(keys)
    qs = []
    for i, ((jenis, data, text, ans, wrong, expl), key) in enumerate(zip(items, keys), 1):
        name = f"b{i:03d}.svg"
        pos = "ABCD".index(key)
        if jenis == "jaring":
            benar, salah = data
            shapes = [acak_orientasi(rng, s) for s in salah]
            shapes.insert(pos, acak_orientasi(rng, benar))
            # periksa ulang kunci dari gambar akhir
            ok = [bisa_jadi_kubus(s) for s in shapes]
            assert ok.count(True if "DAPAT dilipat" in text and "TIDAK" not in text else False) == 1
            (img_dir / name).write_text(svg_jaring_pilihan(shapes), encoding="utf-8")
            options = [{"key": k, "text": ""} for k in "ABCD"]
        elif jenis == "kubus":
            cells, sym, benar, salah = data
            trips = salah[:]
            rng.shuffle(trips)
            trips.insert(pos, benar)
            norm_of = {sym[c]: n for c, n in lipat(cells).items()}
            sah = [len({t, l, r}) == 3 and all(norm_of[a] != tuple(-v for v in norm_of[b]) for a, b in ((t, l), (t, r), (l, r)))
                   and tampak_sah(norm_of[t], norm_of[l], norm_of[r]) for t, l, r in trips]
            assert sah.count(True) == 1 and sah[pos]
            (img_dir / name).write_text(svg_kubus_jaring(cells, sym, trips), encoding="utf-8")
            options = [{"key": k, "text": ""} for k in "ABCD"]
        elif jenis in ("dadu", "cat", "luas"):
            assert len(wrong) == 3 and ans not in wrong
            opts = wrong[:]
            rng.shuffle(opts)
            opts.insert(pos, ans)
            options = [{"key": k, "text": f"{v} {data}"} for k, v in zip("ABCD", opts)]
            qs.append({"no": i, "text": text, "options": options, "answer": key, "explain": expl, "kind": jenis})
            continue
        else:
            (img_dir / name).write_text(svg_tumpukan(data), encoding="utf-8")
            assert len(wrong) == 3 and ans not in wrong
            opts = wrong[:]
            rng.shuffle(opts)
            opts.insert(pos, ans)
            options = [{"key": k, "text": f"{v} kubus"} for k, v in zip("ABCD", opts)]
        q = {"no": i, "text": text, "image": f"img/p3/{name}", "options": options, "answer": key,
             "explain": (f"Pilihan {key}. " if jenis in ("jaring", "kubus") else "") + expl, "kind": jenis}
        if jenis not in ("jaring", "kubus"):
            q["labels"] = True
        qs.append(q)
    return {
        "no": no,
        "title": "Bangun Ruang",
        "subtitle": "Konstruksi Spasial & Jaring-Jaring Kubus",
        "minutes": 10,
        "draw": draw,
        "mix": {"kubus": 6, "hitung": 4, "lengkapi": 2, "jaring": 2, "dadu": 2, "cat": 2, "luas": 2},
        "instruction": ("Soal terdiri atas: memilih kubus yang dapat dibentuk dari jaring-jaring, memilih jaring-jaring "
                        "kubus, menghitung kubus pada susunan, melengkapi balok, dadu, kubus yang dicat lalu dipotong, serta "
                        "luas dan volume. Dua sisi kubus yang berhadapan tidak pernah terlihat bersamaan. Pada gambar susunan, "
                        "setiap kubus selalu ditopang kubus di bawahnya (tidak ada kubus melayang), jadi kubus yang "
                        "tidak terlihat di bawah tumpukan tetap dihitung."),
        "questions": qs,
    }
