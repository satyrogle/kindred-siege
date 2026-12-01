"""Bloodridge stage 2, the fight floor quietened. Jacob, 20 Nov 2026, on the stage 1 recolours: "pick either but still the
stage base is making loose control over the combat bro", then "go" to: on recolour A, inside the walk area only, the
road turns into a faint worn path (slabs near the sand's own value, no dark joints, ruts faded), the palm shadows fade
out before the first fight lane, and the drifts drop to half their contrast; the far band, the edges and the corners
keep their detail. Measured first: A's road had a brightness spread of 21.5 (stage 1's 16.5, A's sand 10.2), and v43
stands its whole front line of 24 pawns on it.
How: the sand's own broad light (a 20 px normalised blur of sand pixels only, so road and shadows take the sand round
them) is kept, and each pixel's difference from it is scaled down: sand x 0.5, road x 0.3, palm shadows x 0.25.
Everything is feathered in over 40 px at the walk area's edges, so the frame keeps its detail.
python s42_st2_quiet.py   -> st2/quiet/quiet_A.png, sheet.png (v5, A, A quiet with the v43 men), report"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L
import s34_st2_v5 as V5
import s38_st2_join as J
import s39_join_audit as AU

ST2 = HERE / "st2"
OUT = ST2 / "quiet"
OUT.mkdir(parents=True, exist_ok=True)
SRC = ST2 / "recolour" / "take_1.png"
W, H = 1376, 768
YY, XX = np.mgrid[0:H, 0:W]
LUMW = np.array([0.30, 0.59, 0.11])
ZONE = (60, 395, 1316, 760)          # the walk area below the far band (sim floor x 60..1316, y 370..750)
FEATHER = 40
K_SAND, K_ROAD, K_SHADOW = 0.5, 0.3, 0.25


def ramp(v, a, b):
    return np.clip((v - a) / float(b - a), 0, 1)


def nblur(img, m, r):
    """Blur of img over the pixels in m only (normalised), radius r; where m has too little within reach (the middle
    of the wide road near the bottom went black at radius 20 alone), radius 3r, then 8r, fills in."""
    out = np.zeros_like(img)
    done = np.zeros(m.shape, bool)
    for rr in (r, 3 * r, 8 * r):
        mm = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rr))
        den = np.asarray(mm).astype(float) / 255.0
        ok = (den > 0.25) & ~done
        if rr == 8 * r:
            ok = ~done
        for c in range(3):
            ch = Image.fromarray((img[..., c] * m).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rr))
            v = np.asarray(ch).astype(float) / np.maximum(den, 1e-3)
            out[..., c][ok] = v[ok]
        done |= ok
    return out


def walk_stats(a, y0=400):
    Lm = a @ LUMW
    w = Lm[y0:740, 300:1076]
    h, wd = (w.shape[0] // 12) * 12, (w.shape[1] // 12) * 12
    b = w[:h, :wd].reshape(h // 12, 12, wd // 12, 12).std(axis=(1, 3)).mean()
    yy, xx = np.mgrid[y0:740, 300:1076]
    d = np.clip((yy - 364) / 404, 0, 1)
    road = np.abs(xx - (690 + 24 * d)) < 30 + 124 * d + 20
    return w.std(), b, w[road].std(), w[~road].std()


def main():
    a = np.asarray(Image.open(SRC).convert("RGB")).astype(float)
    near = L.dil(np.load(ST2 / "near_mask.npy"), 3)
    d = np.clip((YY - 364) / (H - 364), 0, 1)
    road = (YY >= 364) & (np.abs(XX - (690 + 24 * d)) < 30 + 124 * d + 10)
    shadow = np.zeros((H, W), bool)
    for x0 in (40, 270, 520, 860, 1050, 1290):
        shadow |= L.dil(V5.shadow_poly(x0), 6)
    shadow &= ~road
    x0, y0, x1, y1 = ZONE
    f = ramp(XX, x0, x0 + FEATHER) * (1 - ramp(XX, x1 - FEATHER, x1)) * ramp(YY, y0, y0 + FEATHER) \
        * (1 - ramp(YY, y1 - 10, y1 + 30))
    f[near] = 0
    sand = (YY >= 380) & ~road & ~shadow & ~near
    base = nblur(a, sand, 20)
    k = np.full((H, W), K_SAND)
    k[road] = K_ROAD
    k[shadow] = K_SHADOW
    kf = 1 - f * (1 - k)
    out = base + kf[..., None] * (a - base)
    out[f == 0] = a[f == 0]
    o8 = out.clip(0, 255).astype(np.uint8)
    Image.fromarray(o8).save(OUT / "quiet_A.png")
    rep = []
    for name, p in (("stage 1", HERE / "pixel" / "stage1_px_v8.png"), ("v5", ST2 / "stage2_px_v5.png"),
                    ("A", SRC), ("A quiet", OUT / "quiet_A.png")):
        im = np.asarray(Image.open(p).convert("RGB")).astype(float)
        s, b, r, sd = walk_stats(im, 360 if name == "stage 1" else 400)
        rep.append("%-8s walk area spread %.1f, busyness in 12 px blocks %.1f, road %.1f, sand %.1f" % (name, s, b, r, sd))
    rep.append(AU.audit("A", SRC, 300, 380, 364))
    rep.append(AU.audit("A quiet", OUT / "quiet_A.png", 300, 380, 364))
    # the sheet: v5, A, A quiet, each with the v43 men at 1.5x
    font = ImageFont.truetype("arialbd.ttf", 30)
    tw, th = 1032, 576
    tiles = [("V5", ST2 / "stage2_px_v5.png"), ("A", SRC), ("A QUIET", OUT / "quiet_A.png")]
    sh = Image.new("RGB", (tw, len(tiles) * (th + 8)), (255, 255, 255))
    dr = ImageDraw.Draw(sh)
    for kk, (lab, p) in enumerate(tiles):
        im = J.men_preview(p, OUT / ("men_%d.png" % kk))
        y = kk * (th + 8)
        sh.paste(Image.fromarray(im).resize((tw, th), Image.LANCZOS), (0, y))
        dr.rectangle((0, y, 24 + dr.textlength(lab, font=font), y + 42), fill=(0, 0, 0))
        dr.text((12, y + 4), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    # full size close up of the fight's middle, A against A quiet, with the men
    m1 = np.asarray(Image.open(OUT / "men_1.png"))
    m2 = np.asarray(Image.open(OUT / "men_2.png"))
    box = (560, 380, 1500, 1100)
    c = np.concatenate([m1[box[1]:box[3], box[0]:box[2]], np.full((box[3] - box[1], 8, 3), 255, np.uint8),
                        m2[box[1]:box[3], box[0]:box[2]]], 1)
    Image.fromarray(c).save(OUT / "fight_middle_A_vs_quiet.png")
    (OUT / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
