"""Bloodridge stage 2 v5 live: everything that moves (s26 layers, s27 life, s29 floor gags) over s34's floor, the one
cleared to hold the unit combat study's fight (Jacob, 20 Nov 2026: "make the necessary changes so the layer will be
coherent and can hold the sim", "go"). As s32 did for v3, with:
  - the near corner crown loops remade on v5 (their v3 frames carried the wagon, the shields and the banner)
  - the far loops (two palm crowns, two skull and bandage hangs) reused from st2/anim_v3, they sit above the floor
  - the fox's burrow rim recoloured into the floor's own colours at the burrow (it was the fox sprite's yellow sand)
python s35_st2_v5live.py crops    -> st2/anim_v5/in/nearL.png, nearR.png (upload these to PixelLab)
python s35_st2_v5live.py anim     -> st2/anim_v5/ (after the frames are in st2/anim_v5/out/nearL, nearR)
python s35_st2_v5live.py render   -> st2/live5/ (frames, stage2-loop.gif, floor-2x.gif, fox-3x.gif, audit)
python s35_st2_v5live.py export   -> st2/layers_v5/ (all layers, manifest.json, more.json, gags.json)"""
import shutil
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L
import s27_st2_more as M27
import s29_st2_gags as G

ST2 = HERE / "st2"
L.PXS = ST2 / "stage2_px_v5.png"
L.ANIM = ST2 / "anim_v5"
L.LAY = ST2 / "layers_v5"
G.OUT = ST2 / "live5"
_setup = L.setup
_burrow = G.burrow


def setup_v5():
    st = _setup()
    st["near"] = np.load(ST2 / "near_mask.npy")
    st["near_under"] = st["S"].copy()          # the plants are still and the same; the back plate keeps them
    return st


def burrow_v5(base):
    """The fox pick's burrow as before, its rim and thrown up sand recoloured by brightness rank into the colours of
    the floor round the burrow, so it sits in the sand instead of on it; the dark hole keeps its colours."""
    keep = base.copy()
    b = _burrow(base)
    if b is None:
        return None
    # where s29's burrow() pasted it: centred on the fox head's columns in pick 0
    from PIL import Image
    a = np.asarray(Image.open(sorted(G.FOX.glob("pick_*.png"))[0]).convert("RGBA")).astype(np.int64)
    cols = np.nonzero((G.fox_head(a)[..., 3] > 127).any(0))[0]
    x0 = G.BURROW[0] - (cols.min() + cols.max()) // 2
    y0 = G.BURROW[1] + 1 - G.FOX_CUT
    lum = b[..., :3] @ L.LUMW
    rim = (b[..., 3] > 127) & (lum >= 50)
    # the floor's colours round the burrow, before the burrow went in
    fx0, fy0 = max(0, G.BURROW[0] - 60), max(0, G.BURROW[1] - 14)
    floor = keep[fy0:G.BURROW[1] + 30, fx0:G.BURROW[0] + 60].reshape(-1, 3)
    fl = floor @ L.LUMW
    order = np.argsort(fl)
    rl = lum[rim]
    q = (np.argsort(np.argsort(rl)) + 0.5) / max(1, len(rl))
    pick = floor[order[np.clip((q * len(order)).astype(int), 0, len(order) - 1)]]
    b2 = b.copy()
    b2[rim, :3] = pick
    # paste back: undo the first paste where the burrow's opaque pixels went, then paste the recoloured one
    by, bx = np.nonzero(b[..., 3] > 127)
    gy, gx = by + y0, bx + x0
    ok = (gy >= 0) & (gy < base.shape[0]) & (gx >= 0) & (gx < base.shape[1])
    base[gy[ok], gx[ok]] = keep[gy[ok], gx[ok]]
    G.paste(base, b2, x0, y0)
    return b2


L.setup = setup_v5
G.burrow = burrow_v5


def crops():
    import s25_st2_anim as S25
    S25.A.OUT, S25.A.V7 = L.ANIM, L.PXS
    (L.ANIM / "in").mkdir(parents=True, exist_ok=True)
    (L.ANIM / "out").mkdir(parents=True, exist_ok=True)
    S25.A.ENT = {k: v for k, v in S25.ENT.items() if k in ("nearL", "nearR")}
    S25.A.crops([])


def anim():
    import s25_st2_anim as S25
    for k in ("palmL", "palmR", "hangL", "hangR"):
        if not (L.ANIM / k).exists():
            shutil.copytree(ST2 / "anim_v3" / k, L.ANIM / k)
    S25.A.OUT, S25.A.V7 = L.ANIM, L.PXS
    S25.A.ENT = S25.ENT
    S25.A.build(["nearL", "nearR"])


if __name__ == "__main__":
    {"crops": crops, "anim": anim, "render": G.render, "export": G.export}[sys.argv[1]]()
