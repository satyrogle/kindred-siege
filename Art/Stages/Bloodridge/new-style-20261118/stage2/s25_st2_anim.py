"""Bloodridge stage 2, the drawn loops (Jacob, 19 Nov 2026: "go" to the layers and motion plan): two far palm crowns
and the two near corner palm crowns sway, the ram skulls and bandage strips on the thorn trees swing. Each piece is
cropped from the pixel stage at 1x and animated in place by PixelLab's PixMiniMax (first and last frame pinned to the
crop, so the loop joins, 1 generation each), then snapped back to the crop's own colours: s11_anim.py's crops and
build, pointed at stage 2.
python s25_st2_anim.py crops   -> st2/anim/in/<name>.png, st2/anim/boxes.json
python s25_st2_anim.py build   -> st2/anim/<name>/loop.npz, sheet.png, st2/anim/report.txt"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s11_anim as A

OUT = HERE / "st2" / "anim"
(OUT / "in").mkdir(parents=True, exist_ok=True)
(OUT / "out").mkdir(parents=True, exist_ok=True)
WIND = "in a slow evening wind from the left"
PALM = "the palm fronds sway gently %s, the trunk and everything else stays perfectly still" % WIND
HANG = ("the ram skull swings slightly on its cord and the cloth bandage strips sway gently %s, the thorn branches stay "
        "perfectly still" % WIND)
ENT = {
    "palmL": dict(box=[196, 186, 384, 304], desc=PALM, subject="the fan leaved crown of a doum palm tree"),
    "palmR": dict(box=[776, 206, 964, 308], desc=PALM, subject="the fan leaved crown of a doum palm tree"),
    "hangL": dict(box=[126, 92, 290, 222], desc=HANG,
                  subject="a ram skull and strips of old cloth bandage hanging from bare thorn branches"),
    "hangR": dict(box=[986, 172, 1166, 246], desc=HANG,
                  subject="a ram skull and strips of old cloth bandage hanging from bare thorn branches"),
    "nearL": dict(box=[0, 392, 92, 556], desc=PALM, subject="the crown of a palm tree at the edge of the picture"),
    "nearR": dict(box=[1264, 398, 1376, 562], desc=PALM, subject="the crown of a palm tree at the edge of the picture"),
}
for e in ENT.values():
    e.setdefault("direction", "south")
    e.setdefault("view", "side")
    e.setdefault("hold", 2)
    e.setdefault("mode", "loop")
    e.setdefault("frames", 8)

A.OUT, A.V7, A.ENT = OUT, HERE / "st2" / "stage2_px.png", ENT

if __name__ == "__main__":
    if sys.argv[1] == "crops":
        A.crops(sys.argv[2:])
    elif sys.argv[1] == "build":
        A.build(sys.argv[2:])
