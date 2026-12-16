"""Paket 3: Rotasi Huruf F dan R (format pasangan) Hitung Pecahan (pecahan.py),
serta Selisih Angka dan Selisih Huruf (selisih.py).

Membuat gambar SVG di website/img/p3/ dan website/soal3.js.
Jalankan: python tools/buat_paket3.py

Setiap huruf digambar sebagai poligon di kotak 100x100. Huruf F dan R tidak
punya simetri cermin, jadi hasil cermin tidak pernah sama dengan hasil putar.
Skrip memeriksa hal itu secara numerik sebelum menulis file.
"""
import json
import math
import random
from pathlib import Path

from pecahan import build_pecahan
from selisih import build_selisih_angka, build_selisih_huruf
from verbal import build_verbal
from deret import build_deret
from bangun_ruang import build_bangun_ruang

ROOT = Path(__file__).resolve().parent.parent / "website"
IMG = ROOT / "img" / "p3"
IMG.mkdir(parents=True, exist_ok=True)

# ---------- bentuk huruf ----------
LETTERS = {
    "F": [[(22, 10), (78, 10), (78, 26), (38, 26), (38, 44), (68, 44), (68, 58),
           (38, 58), (38, 90), (22, 90)]],
    "R": [[(20, 10), (62, 10), (76, 24), (76, 42), (62, 56), (56, 56), (80, 90),
           (61, 90), (39, 57), (36, 57), (36, 90), (20, 90)],
          [(36, 24), (57, 24), (61, 28), (61, 39), (57, 43), (36, 43)]],
}


def path_d(letter):
    return " ".join("M" + " L".join(f"{x},{y}" for x, y in ring) + " Z" for ring in LETTERS[letter])


def transform_pts(letter, angle, mirror):
    """Titik-titik huruf setelah dicerminkan (opsional) lalu diputar searah jarum jam."""
    out = []
    t = math.radians(angle)
    for ring in LETTERS[letter]:
        for x, y in ring:
            x, y = x - 50, y - 50
            if mirror:
                x = -x
            # sumbu y SVG mengarah ke bawah, jadi rumus ini = putar searah jarum jam
            out.append((round(x * math.cos(t) - y * math.sin(t), 6), round(x * math.sin(t) + y * math.cos(t), 6)))
    return sorted(out)


def check_chirality():
    for L in LETTERS:
        mirrored = [transform_pts(L, a, True) for a in range(0, 360, 45)]
        for a in range(0, 360, 45):
            assert transform_pts(L, a, False) not in mirrored, f"{L} simetris cermin pada {a}°"
        rots = [transform_pts(L, a, False) for a in range(0, 360, 45)]
        assert len({tuple(r) for r in rots}) == 8, f"{L} punya simetri putar"


def glyph(letter, angle, mirror, cx, cy, size=80, color="#0f2a4a"):
    s = size / 100
    mir = "scale(-1,1) " if mirror else ""
    return (f'<g transform="translate({cx},{cy}) rotate({angle}) {mir}scale({s}) translate(-50,-50)">'
            f'<path d="{path_d(letter)}" fill="{color}" fill-rule="evenodd"/></g>')


def box(x, y, w, h, fill="#fff"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="#c9d3df" stroke-width="2"/>'


def label(x, y, t, bold=True, size=18):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial, sans-serif" '
            f'font-size="{size}" font-weight="{"700" if bold else "400"}" fill="#334">{t}</text>')


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'


def svg_pairs(letter, pairs):
    """Tiga kolom, tiap kolom berisi sepasang huruf (atas dan bawah), bernomor 1-3."""
    colw, gap = 190, 30
    body = []
    for i, ((a1, m1), (a2, m2)) in enumerate(pairs):
        x = 10 + i * (colw + gap)
        cx = x + colw / 2
        body += [box(x, 10, colw, 196),
                 f'<line x1="{x + 16}" y1="108" x2="{x + colw - 16}" y2="108" stroke="#e1e7ef" stroke-width="2"/>',
                 glyph(letter, a1, m1, cx, 59, 76), glyph(letter, a2, m2, cx, 157, 76),
                 label(cx, 230, f"Pasangan {i + 1}", size=16)]
    return svg(20 + 3 * colw + 2 * gap, 244, "".join(body))


def arah(a):
    if a == 0:
        return "tegak"
    if a == 180:
        return "diputar 180°"
    return f"diputar {a}° searah jarum jam" if a <= 180 else f"diputar {360 - a}° berlawanan arah jarum jam"


ANGLES = [0, 90, 180, 270]


def build_subtest(no, letter, rng, n=20):
    qs = []
    counts = [0, 1, 2, 3] * (n // 4)
    rng.shuffle(counts)
    seen = set()
    for qn, c in enumerate(counts, 1):
        while True:
            same = set(rng.sample(range(3), c))
            pairs, notes = [], []
            for j in range(3):
                a1, a2 = rng.sample(ANGLES, 2)          # sudut atas dan bawah selalu berbeda
                if j in same:
                    m = rng.random() < 0.3                # kadang keduanya sama-sama terbalik
                    pairs.append(((a1, m), (a2, m)))
                    notes.append(f"pasangan {j + 1} SAMA (bawah = atas yang diputar {(a2 - a1) % 360}° searah jarum jam)")
                else:
                    mb = rng.random() < 0.5
                    pairs.append(((a1, not mb), (a2, mb)))
                    notes.append(f"pasangan {j + 1} BERBEDA (huruf {'bawah' if mb else 'atas'} dicerminkan)")
            if tuple(pairs) not in seen:            # tidak ada gambar kembar di bank
                seen.add(tuple(pairs))
                break
        real = sum(1 for (p, q) in pairs if transform_pts(letter, p[0], p[1]) in
                   [transform_pts(letter, a, q[1]) for a in ANGLES] and p[1] == q[1])
        assert real == c
        name = f"{letter.lower()}{qn:03d}.svg"
        (IMG / name).write_text(svg_pairs(letter, pairs), encoding="utf-8")
        qs.append({
            "no": qn,
            "text": f"Ada berapa pasangan huruf {letter} yang SAMA, yaitu huruf bawah hanya hasil putaran huruf atas (tidak terbalik)?",
            "image": f"img/p3/{name}",
            "labels": True,
            "options": [{"key": k, "text": str(v)} for k, v in zip("ABCD", range(4))],
            "answer": "ABCD"[c],
            "explain": (lambda t: t[0].upper() + t[1:])("; ".join(notes)) + f". Jadi ada {c} pasangan yang sama.",
        })
    return {
        "no": no,
        "title": f"Rotasi Huruf {letter}",
        "subtitle": "Tes Orientasi Ruang (Mental Rotation)",
        "minutes": 4,
        "instruction": (f"Setiap soal berisi 3 pasangan huruf {letter}. Pada tiap pasangan, bandingkan huruf atas dan "
                        f"bawah: putar huruf bawah di kepala Anda sampai posisinya sama dengan huruf atas. Jika cocok, "
                        f"pasangan itu SAMA. Jika salah satunya terbalik (dicerminkan), pasangan itu BERBEDA dan tidak "
                        f"akan pernah cocok walaupun diputar ke arah mana pun. Hitung jumlah pasangan yang sama (0–3)."),
        "questions": qs,
    }


def build_rotasi(no, rng, n_per=120, draw=40):
    """Gabungan rotasi huruf F dan R dalam satu bank soal."""
    f, r = build_subtest(no, "F", rng, n_per), build_subtest(no, "R", rng, n_per)
    return {
        "no": no,
        "title": "Rotasi Huruf F & R",
        "subtitle": "Tes Orientasi Ruang (Mental Rotation)",
        "minutes": 8,
        "draw": draw,
        "instruction": f["instruction"].replace("huruf F", "huruf F atau R"),
        "questions": f["questions"] + r["questions"],
    }


def main():
    check_chirality()
    rng = random.Random(3)
    for f in IMG.glob("*.svg"):
        f.unlink()
    bank = [build_rotasi(1, rng),
            build_pecahan(2, random.Random(7), n=200, draw=20),
            build_selisih_angka(3, random.Random(11), n=210, draw=30),
            build_selisih_huruf(4, random.Random(13), n=210, draw=30),
            build_verbal(5, random.Random(17), draw=30),
            build_deret(6, random.Random(19), n=220, draw=20),
            build_bangun_ruang(7, random.Random(23), IMG, draw=20)]

    # Nomor soal harus unik di seluruh paket (jawaban disimpan per nomor soal).
    k = 0
    for s in bank:
        for q in s["questions"]:
            k += 1
            q["no"] = k
        texts = [json.dumps([q["text"], q.get("image"), q.get("show"), [o["text"] for o in q["options"]]]) for q in s["questions"]]
        assert len(set(texts)) == len(texts), f"ada soal kembar di {s['title']}"
        assert len(s["questions"]) >= 200, s["title"]

    # Periksa kunci: tipe 1 tepat satu putar, tipe 2 tepat satu cermin (dijamin oleh konstruksi),
    # dan setiap soal punya kunci yang ada di pilihan.
    for s in bank:
        for q in s["questions"]:
            assert q["answer"] in [o["key"] for o in q["options"]]
    dist = {}
    for s in bank:
        for q in s["questions"]:
            dist[q["answer"]] = dist.get(q["answer"], 0) + 1

    js = "// Paket 3: rotasi huruf, hitung pecahan, selisih angka & huruf, dibuat oleh tools/buat_paket3.py\nwindow.BANK3 = " + \
         json.dumps(bank, ensure_ascii=False, indent=1) + ";\n"
    (ROOT / "soal3.js").write_text(js, encoding="utf-8")
    for s in bank:
        print(f'{s["no"]}. {s["title"]}: bank {len(s["questions"])}, diambil {s["draw"]} acak, {s["minutes"]} menit')
    print("total bank:", sum(len(s["questions"]) for s in bank), "kunci:", dict(sorted(dist.items())))


if __name__ == "__main__":
    main()
