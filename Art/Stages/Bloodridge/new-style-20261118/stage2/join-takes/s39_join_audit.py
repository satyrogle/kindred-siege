"""Checks on the s38 takes against v5 and stage 1 (Jacob, 20 Nov 2026: "units are lost in the background", "layer 2
and layer 1 are literally pasted"):
  line      where the darkest row under the trees falls, per column (v5: 361 to 362 nearly everywhere = a ruler line)
  depth     colour strength (HSV saturation) of the forest's foot band against the floor (stage 1: 0.45 against 0.59)
  men       the v43 men at 5 s pasted on each picture at 1.5x: each man's contrast with the ground right round him and
            how busy that ground is (the same men and places on every picture)
python s39_join_audit.py  -> st2/join/audit.txt"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_motion as MO
import s26_st2_live as L
import s38_st2_join as J

ST2 = HERE / "st2"
OUT = ST2 / "join"
LUMW = np.array([0.30, 0.59, 0.11])


def sat(a):
    a = a.reshape(-1, 3) / 255.0
    mx, mn = a.max(1), a.min(1)
    return float(np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean())


def audit(name, p, foot_y0, foot_y1, floor_y0):
    a = np.asarray(Image.open(p).convert("RGB")).astype(float)
    lum = a @ LUMW
    near, _ = J.keep_masks()
    cols = [x for x in range(0, 1376) if not near[foot_y1 - 1, x] and not (600 < x < 780)]
    rows = np.argmin(lum[foot_y0:foot_y1, cols], 0) + foot_y0
    line = np.percentile(rows, [10, 50, 90])
    depth = (sat(a[foot_y0 - 40:foot_y0 + 10]), sat(a[floor_y0 + 40:700, 300:1076]))
    rgb, m = J.men_layer(5.0)
    s = Image.open(p).convert("RGB")
    bg = np.asarray(s.resize((1376 * 3, 768 * 3), Image.NEAREST).resize((2064, 1152), Image.BOX)).astype(float)
    Lb, Lf = bg @ LUMW, rgb.astype(float) @ LUMW
    res = []
    for ys, xs in MO.components(m, 150):
        fm = np.zeros(m.shape, bool)
        fm[ys, xs] = True
        ring = L.dil(fm, 10) & ~L.dil(fm, 2)
        res.append((abs(Lf[fm].mean() - Lb[ring].mean()), Lb[ring].std(), ys.max()))
    r = np.array(res)
    back = r[r[:, 2] < 640]
    return ("%-8s line rows p10/50/90 %s | foot band sat %.2f, floor sat %.2f | men %d: contrast %.0f (under 20: %d), "
            "busy %.1f; back lane contrast %.0f busy %.1f"
            % (name, line.astype(int).tolist(), depth[0], depth[1], len(r), r[:, 0].mean(), (r[:, 0] < 20).sum(),
               r[:, 1].mean(), back[:, 0].mean() if len(back) else 0, back[:, 1].mean() if len(back) else 0))


def main():
    rep = [audit("v5", ST2 / "stage2_px_v5.png", 330, 372, 364),
           audit("block", OUT / "block.png", 300, 380, 364)]
    for n in (1, 2):
        p = OUT / ("take_%d.png" % n)
        if p.exists():
            rep.append(audit("take %d" % n, p, 300, 380, 364))
    (OUT / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
