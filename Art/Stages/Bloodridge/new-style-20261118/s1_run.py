"""Runs s1_motion with two changes found from numbers on 18 Nov:
- No sky re-colouring: each tile's sky sits within 2 of the others against the GPT take (t00 -8.6, t01 -9.1, t02 -8.0
  mean offset at y 60..120), so the step seen at 2x is local to the seam, and moving 28 colours on 118k px gained
  nothing (13.0 before, 13.7 after).
- Boats: the hulls are dark browns (41,26,33), (30,18,23) that the blue test called sky, so a boat is now everything
  that is not clearly blue sky (B > R + 20 and LUM > 50) in its box, joined by 1 px, keeping the biggest piece and
  pieces of 30 px or more inside its bounds (pink clouds elsewhere in the box stay put).
python s1_run.py boats | check | render"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_motion as M
import s1_pixel as P

W, H = M.W, M.H


def still_as_is():
    s = np.asarray(Image.open(P.PX / "stage1_px.png").convert("RGB")).astype(np.int32)
    return s, ["sky step: left as it is (tiles agree within 2 against the GPT take; the step is local to the seam)"]


M.fixed_still = still_as_is
_boat_apply = M.Boats.apply


def blue_sky():
    # the sky and its purple and magenta clouds all have B at least 16 over G; the boats' browns, bronze, gold and red
    # sails at most 10 (colour counts, 18 Nov), so this keeps the clouds out of the boats' masks
    return M.B > M.G + 14


class BoatsV2(M.Pieces):
    def __init__(self, Q):
        sky = blue_sky()
        masks = []
        for (x0, y0, x1, y1) in Q.BOATS:
            b = M.box(x0, y0, x1, y1)
            cs = M.components(M.dilate(b & ~sky, 1) & b, 1)
            cs.sort(key=lambda c: -len(c[0]))
            big = cs[0]
            by0, by1, bx0, bx1 = big[0].min(), big[0].max(), big[1].min(), big[1].max()
            keep = np.zeros((H, W), bool)
            keep[big] = True
            for ys, xs in cs[1:]:
                if len(ys) >= 30 and xs.min() >= bx0 and xs.max() <= bx1 and ys.min() >= by0 and ys.max() <= by1:
                    keep[ys, xs] = True
            masks.append(keep)
        M.Pieces.__init__(self, masks, sky & (M.YY < 200))
        self.amp, self.ph = Q.BOAT_AMP, Q.BOAT_PH

    apply = _boat_apply


M.Boats = BoatsV2


def boats():
    M.load_still()
    import s1_params as Q
    b = BoatsV2(Q)
    for m, bx in zip(b.masks, Q.BOATS):
        ys, xs = np.nonzero(m)
        print("boat box %s: mask x %d..%d y %d..%d, %d px" % (bx, xs.min(), xs.max(), ys.min(), ys.max(), len(ys)))
        x0, y0, x1, y1 = bx
        for y in range(y0, y1, 3):
            print("%3d " % y + "".join("B" if m[y, x] else "." for x in range(x0, x1, 3)))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "boats":
        boats()
    else:
        {"check": M.check, "render": M.render}[cmd]()
