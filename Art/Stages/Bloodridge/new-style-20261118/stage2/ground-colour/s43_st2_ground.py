"""Bloodridge stage 2, the ground moved off the men's colour. Jacob, 20 Nov 2026, on quiet A: "but bro the colours of tribe
and ground are eating each other", then "go" to three mocks from stage 1's own palette. Measured first: the men run hue
6 to 31 degrees, the ground 12 to 16, both at colour strength about 0.57; the ground's brightness (94 to 124) sits in
the middle of the men's (15 to 165), so their mid tones melt into it.
  1 COOL SHADE      stage 1's violet brown shadow tones (its gate and wall shadows): other hue, about the same light
  2 PALE BLEACHED   stage 1's lightest sand and bone: same warm family, lighter than nearly all of the men
  3 LAVENDER DUST   stage 1's lavender mesa and cloud tones: other hue and lighter, tied to the cliffs and sky
All the ground (sand, the faint road, the shade under the trees) takes the family's colour at the same brightness rank,
so quiet A's light and shade stay; trees, bushes, figures, corners and everything above stay quiet A's.
python s43_st2_ground.py  -> st2/ground/opt_1..3.png, sheet.png, middle.png, report.txt"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L
import s38_st2_join as J
import s40_st2_colour as C

ST2 = HERE / "st2"
OUT = ST2 / "ground"
OUT.mkdir(parents=True, exist_ok=True)
SRC = ST2 / "quiet" / "quiet_A.png"
S1 = HERE / "pixel" / "stage1_px_v8.png"
W, H = 1376, 768
YY, XX = np.mgrid[0:H, 0:W]
LUMW = np.array([0.30, 0.59, 0.11])


def hue(px):
    a = px / 255.0
    mx, mn = a.max(1), a.min(1)
    d = mx - mn + 1e-6
    r, g, b = a.T
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return h, mx - mn


def ramps():
    s1 = np.asarray(Image.open(S1).convert("RGB")).astype(float)
    lum = s1 @ LUMW
    r, g, b = s1[..., 0], s1[..., 1], s1[..., 2]
    fams = {
        1: ("COOL SHADE", (b > g + 5) & (lum > 45) & (lum < 130) & (YY >= 250) & (r > b * 0.9)),
        # (first run: the floor's top 30 percent plus the lights came out at 107..136, still inside the men's range;
        #  only stage 1's light warm pixels now, lum over 150: bone, drapes, canvas, sunlit sand tops, about 6,000 px)
        2: ("PALE BLEACHED", (lum > 150) & (r > b) & (YY >= 150)),
        3: ("LAVENDER DUST", (b > g + 18) & (b >= r * 0.75) & (lum > 80) & (lum < 165) & (YY < 220)),
    }
    out = {}
    for k, (name, m) in fams.items():
        px = s1[m]
        out[k] = (name, px[np.argsort(px @ LUMW)], int(m.sum()))
    return out


def ground_mask(a):
    sand = C.sand_mask(a)
    near = L.dil(np.load(ST2 / "near_mask.npy"), 2)
    d = np.clip((YY - 364) / (H - 364), 0, 1)
    road = (YY >= 330) & (np.abs(XX - (690 + 24 * d)) < 30 + 124 * d + 6) & ~near
    return sand | road


def recolour(a, m, ramp):
    """Each ground pixel takes the ramp colour at its brightness rank, inside a slice of the ramp no wider than quiet
    A's own spread (first run mapped onto the whole ramp and stretched the quiet floor's stripes back to loud): the
    slice is centred on the ramp's middle, its width the ground's brightness spread over the ramp's."""
    out = a.copy()
    lum = a[m] @ LUMW
    q = (np.argsort(np.argsort(lum)) + 0.5) / len(lum)
    rl = ramp @ LUMW
    s = min(1.0, lum.std() / max(1e-6, rl.std()))
    qq = 0.5 + (q - 0.5) * s
    out[m] = ramp[np.clip((qq * len(ramp)).astype(int), 0, len(ramp) - 1)]
    return out


def measure(p):
    rgb, m = J.men_layer(5.0)
    q = Image.open(p).convert("RGB")
    bg = np.asarray(q.resize((W * 3, H * 3), Image.NEAREST).resize((2064, 1152), Image.BOX)).astype(float)
    men = rgb[m].astype(float)
    ring = L.dil(m, 10) & ~L.dil(m, 2)
    gr = bg[ring]
    hm, sm = hue(men)
    hg, sg = hue(gr)
    dh = np.abs(((np.median(hm[sm > 0.08]) - np.median(hg[sg > 0.08])) + 180) % 360 - 180)
    lm, lg = men @ LUMW, gr @ LUMW
    g10, g90 = np.percentile(lg, [10, 90])
    # men's pixels that are lost: inside the ground's brightness range AND within 25 degrees of its hue
    hmed = np.median(hg[sg > 0.08])
    near_h = (np.abs(((hm - hmed) + 180) % 360 - 180) < 25) | (sm <= 0.08)
    lost = ((lm >= g10) & (lm <= g90) & near_h).mean()
    return dh, lg.mean(), g10, g90, lost


def main():
    a = np.asarray(Image.open(SRC).convert("RGB")).astype(float)
    m = ground_mask(a)
    rep = []
    dh, lmean, g10, g90, lost = measure(SRC)
    rep.append("quiet A        hue gap %3.0f deg, ground light %.0f (%.0f..%.0f), men px lost in it %.0f%%"
               % (dh, lmean, g10, g90, 100 * lost))
    font = ImageFont.truetype("arialbd.ttf", 30)
    tw, th = 1032, 576
    sh = Image.new("RGB", (tw, 3 * (th + 8)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    mids = []
    for k, (name, ramp, n) in ramps().items():
        o = recolour(a, m, ramp).clip(0, 255).astype(np.uint8)
        p = OUT / ("opt_%d.png" % k)
        Image.fromarray(o).save(p)
        dh, lmean, g10, g90, lost = measure(p)
        rep.append("%d %-12s hue gap %3.0f deg, ground light %.0f (%.0f..%.0f), men px lost in it %.0f%% (%d stage 1 px)"
                   % (k, name, dh, lmean, g10, g90, 100 * lost, n))
        im = J.men_preview(p, OUT / ("men_%d.png" % k))
        y = (k - 1) * (th + 8)
        sh.paste(Image.fromarray(im).resize((tw, th), Image.LANCZOS), (0, y))
        t = "%d  %s" % (k, name)
        d.rectangle((0, y, 24 + d.textlength(t, font=font), y + 42), fill=(0, 0, 0))
        d.text((12, y + 4), t, fill=(255, 230, 120), font=font)
        mids.append(im[380:1100, 560:1500])
    sh.save(OUT / "sheet.png")
    gap = np.full((720, 8, 3), 255, np.uint8)
    Image.fromarray(np.concatenate([mids[0], gap, mids[1], gap, mids[2]], 1)).save(OUT / "middle.png")
    (OUT / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
