"""Bloodridge stage 2 v3: everything that moves (s26 layers, s27 life, s29 floor gags) over the planned floor of
s31 (st2/stage2_px_v3.png; Jacob, 19 Nov 2026: "if youre going to make something good do a good job", then "go").
The far loops are s25's; the two near crown loops are remade on the new floor (st2/anim_v3). The near corner mask is
the old stage's (the palms and tamarisk were put back pixel for pixel), saved by s31 build as st2/near_mask.npy,
because s26 finds it by comparing with the old clean plate, which the new floor no longer matches.
python s32_st2_v3.py anim     -> st2/anim_v3/nearL, nearR (after their frames are in st2/anim_v3/out/)
python s32_st2_v3.py render   -> st2/live4/ (frames, stage2-loop.gif, floor-2x.gif, fox-3x.gif, audit)
python s32_st2_v3.py export   -> st2/layers/ (all layers, manifest.json, more.json, gags.json)"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L
import s27_st2_more as M27
import s29_st2_gags as G

ST2 = HERE / "st2"
L.PXS = ST2 / "stage2_px_v3.png"
L.ANIM = ST2 / "anim_v3"
G.OUT = ST2 / "live4"
_setup = L.setup


def setup_v3():
    st = _setup()
    st["near"] = np.load(ST2 / "near_mask.npy")
    st["near_under"] = st["S"].copy()          # the plants are still and the same; the back plate keeps them
    return st


L.setup = setup_v3


def anim():
    import s25_st2_anim as S25
    S25.A.OUT, S25.A.V7 = L.ANIM, L.PXS
    S25.A.build(["nearL", "nearR"])


if __name__ == "__main__":
    {"anim": anim, "render": G.render, "export": G.export}[sys.argv[1]]()
