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


# ---------------- pembangun subtes ----------------
def angka_pengecoh(rng, ans, extra=()):
    pool = [v for v in extra if v != ans and v > 0]
    near = [ans + d for d in (-3, -2, -1, 1, 2, 3) if ans + d > 0]
    rng.shuffle(near)
    return list(dict.fromkeys(pool + near))[:3]


def build_bangun_ruang(no, rng, img_dir, n_hitung=100, n_lengkapi=60, n_jaring=60, draw=20):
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
        else:
            (img_dir / name).write_text(svg_tumpukan(data), encoding="utf-8")
            assert len(wrong) == 3 and ans not in wrong
            opts = wrong[:]
            rng.shuffle(opts)
            opts.insert(pos, ans)
            options = [{"key": k, "text": f"{v} kubus"} for k, v in zip("ABCD", opts)]
        q = {"no": i, "text": text, "image": f"img/p3/{name}", "options": options, "answer": key,
             "explain": (f"Pilihan {key}. " if jenis == "jaring" else "") + expl, "kind": jenis}
        if jenis != "jaring":
            q["labels"] = True
        qs.append(q)
    return {
        "no": no,
        "title": "Bangun Ruang",
        "subtitle": "Tes Kemampuan Spasial 3D",
        "minutes": 10,
        "draw": draw,
        "mix": {"hitung": 8, "lengkapi": 6, "jaring": 6},
        "instruction": ("Soal terdiri atas tiga jenis: menghitung jumlah kubus pada susunan, menghitung kubus yang "
                        "kurang agar susunan menjadi balok utuh, dan memilih jaring-jaring kubus. Pada gambar susunan, "
                        "setiap kubus selalu ditopang kubus di bawahnya (tidak ada kubus melayang), jadi kubus yang "
                        "tidak terlihat di bawah tumpukan tetap dihitung."),
        "questions": qs,
    }
