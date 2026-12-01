"""Bloodridge stage 2 v6 brought to life: the s26 layers, s27 life and s29 floor gags rebuilt on v6 (stage 1's colours,
pale lavender ground; Jacob, 20 Nov 2026: "go" to the loops and the moving layers in the new colours). Changed from the
v5 build (s35), because v6 changed colour everywhere:
  - a new clean plate: GPT takes the clouds, the four hooded watchers and the near corner palms and bushes out of v6
    (s24's prompt in v6's own words), two takes, the one that keeps v6's shapes best is used
  - all six PixMiniMax loops redone on v6 (two far palm crowns, two skull and bandage hangs, two near palm crowns)
  - clouds: v6's clouds are lavender on an indigo sky, so a cloud pixel is one LIGHTER than the clear sky behind it
    (s26 looked for red over blue, the old stage's red clouds on violet)
  - petals take the bushes' own red (s27 looked for pink); the near corners come from the new clean plate (s26's own
    way) instead of v5's saved mask
  - the fox's burrow rim in the floor's colours at the burrow (s35's recolour)
python s47_st2_v6live.py clean    -> st2/clean6/take_1.png, take_2.png, pick.txt (GPT, two takes)
python s47_st2_v6live.py crops    -> st2/anim_v6/in/*.png, crops.png (to check the boxes before spending)
python s47_st2_v6live.py anim     -> st2/anim_v6/<loop>/loop.npz (after the frames are in st2/anim_v6/out/<loop>/)
python s47_st2_v6live.py masks    -> st2/live6/masks.png
python s47_st2_v6live.py render   -> st2/live6/ (frames, gifs, audit)
python s47_st2_v6live.py export   -> st2/layers_v6/"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L

ST2 = HERE / "st2"
PX6 = ST2 / "stage2_px_v6.png"
CLEAN6 = ST2 / "clean6"
CLEAN6.mkdir(parents=True, exist_ok=True)

# s26 as written, with its paths pointed at v6 and its cloud rule for lavender clouds on an indigo sky
_src = open(L.__file__, encoding="utf-8").read()
_old = "    raw = region & skyish & (S[..., 0] > S[..., 2] + 10) & ((dL > 14) | (dC > 60))\n"
_new = "    raw = region & skyish & ((S @ LUMW) > (C @ LUMW) + 8) & ((dL > 14) | (dC > 60))\n"
assert _src.count(_old) == 1
_src = _src.replace(_old, _new)
# the watchers: with the code plate (s48) the plate differs only at their black faces, by less than 80 against the dark
# cloak fill (3 of 4 were not found), so any difference over 30 inside a watcher box is the face
_old_w = "        d = dC[y0:y1, x0:x1] > 80\n"
assert _src.count(_old_w) == 1
_src = _src.replace(_old_w, "        d = dC[y0:y1, x0:x1] > 30\n")
exec(compile(_src, L.__file__, "exec"), L.__dict__)
L.PXS, L.ANIM, L.LAY = PX6, ST2 / "anim_v6", ST2 / "layers_v6"
L.LIVE = ST2 / "live6"
# v6's watchers are their faces only (s48: the brown cloaks don't come apart from the red bushes), so they blink but
# never duck (a face sinking alone would read wrong)
L.DUCKS = {}
if (CLEAN6 / "pick.txt").exists():
    L.CLEAN = CLEAN6 / ("take_%s.png" % (CLEAN6 / "pick.txt").read_text().strip())

import s27_st2_more as M27
import s29_st2_gags as G

G.OUT = ST2 / "live6"
L.PXS = PX6          # s29 sets L.PXS to stage2_px_v2 when it is imported; v6 again (the first v6 render ran on v2)
_Particles = M27.Particles


class Particles6(_Particles):
    """s27's petals and embers; the petals take the bushes' own red (v6 has no pink bushes)."""

    def __init__(self, S, near, seed=719):
        tc = M27.top_colours

        def reds(S_, box, test, n):
            out = tc(S_, box, test, n)
            if len(out):
                return out
            return tc(S_, box, lambda p: (p[:, 0] > 120) & (p[:, 0] > p[:, 1] + 50), n)
        M27.top_colours = reds
        try:
            _Particles.__init__(self, S, near, seed)
        finally:
            M27.top_colours = tc


M27.Particles = Particles6
_burrow = G.burrow


def burrow_v6(base):
    """s29's burrow, its rim and thrown up sand recoloured by brightness rank into the floor round it (s35)."""
    keep = base.copy()
    b = _burrow(base)
    if b is None:
        return None
    a = np.asarray(Image.open(sorted(G.FOX.glob("pick_*.png"))[0]).convert("RGBA")).astype(np.int64)
    cols = np.nonzero((G.fox_head(a)[..., 3] > 127).any(0))[0]
    x0 = G.BURROW[0] - (cols.min() + cols.max()) // 2
    y0 = G.BURROW[1] + 1 - G.FOX_CUT
    lum = b[..., :3] @ L.LUMW
    rim = (b[..., 3] > 127) & (lum >= 50)
    fx0, fy0 = max(0, G.BURROW[0] - 60), max(0, G.BURROW[1] - 14)
    floor = keep[fy0:G.BURROW[1] + 30, fx0:G.BURROW[0] + 60].reshape(-1, 3)
    order = np.argsort(floor @ L.LUMW)
    rl = lum[rim]
    q = (np.argsort(np.argsort(rl)) + 0.5) / max(1, len(rl))
    b2 = b.copy()
    b2[rim, :3] = floor[order[np.clip((q * len(order)).astype(int), 0, len(order) - 1)]]
    by, bx = np.nonzero(b[..., 3] > 127)
    gy, gx = by + y0, bx + x0
    ok = (gy >= 0) & (gy < base.shape[0]) & (gx >= 0) & (gx < base.shape[1])
    base[gy[ok], gx[ok]] = keep[gy[ok], gx[ok]]
    G.paste(base, b2, x0, y0)
    return b2


G.burrow = burrow_v6

CLEAN_PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You edit finished battle stage backgrounds.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the stage as it is now; the black bands at the top and bottom are not part of it, leave them plain black. Keep EVERYTHING in image 1 exactly as it is, the same places, shapes, sizes, colours and pixel style: the black eclipse and its red corona, the citadel and the fire on its top, the lavender canyon cliffs, the cave mouth, the bone pale thorn trees with their ram skulls and bandages, the palms and the deep red bushes along the forest edge, the sand between the trees, and the whole pale lavender ground with the old stone road and the long palm shadows. Change only these three things:

1. Remove every cloud from the sky. Where a cloud was there is now the clear deep indigo evening sky that would be behind it, the same smooth bands as the open sky around it, with the eclipse's red glow around the eclipse. No cloud, wisp or streak is left anywhere.

2. Remove the four small hooded figures crouching at the foot of the trees along the forest edge. Where each one was, the bushes, trunks, sand and shade behind it continue, so no trace of them is left.

3. Remove the palm trees and the red bushes at the near left and near right corners. The pale lavender ground continues out to the left and right edges of the picture, the same as the ground beside them.

Nothing else changes.

Do not write code, run commands, or create or edit any files. When the image is made, reply with only its full file path."""


def clean():
    import s1_takes as T
    import s22_stage2e as S22
    T.OUT = S22.OUT = CLEAN6
    S22.band(PX6).save(CLEAN6 / "guide.png")
    S22.band(PX6).save(CLEAN6 / "style_camp.png")
    T.IDEAS = {1: ("CLEAN A", ""), 2: ("CLEAN B", "")}
    for n in T.IDEAS:
        (CLEAN6 / ("prompt_%d.txt" % n)).write_text(CLEAN_PROMPT, encoding="utf-8")
    T.paint()
    best = None
    S = np.asarray(Image.open(PX6).convert("L").filter(ImageFilter.FIND_EDGES)) > 40
    keep = np.ones(S.shape, bool)
    keep[:170] = False                                   # the sky's clouds are meant to go
    keep[:, :160] = keep[:, -160:] = False               # so are the near corners
    for n in T.IDEAS:
        if not (CLEAN6 / ("paint_%d.png" % n)).exists():
            continue
        S22.crop(n)
        c = np.asarray(Image.open(CLEAN6 / ("take_%d.png" % n)).convert("L").filter(ImageFilter.FIND_EDGES)) > 40
        m = (S & keep & L.dil(c, 2)).sum() / max(1, (S & keep).sum())
        print("clean take %d: v6's edges kept outside the sky and corners %.2f" % (n, m))
        if best is None or m > best[0]:
            best = (m, n)
    if best:
        (CLEAN6 / "pick.txt").write_text(str(best[1]), encoding="utf-8")
        print("picked take %d" % best[1])


def crops():
    import s25_st2_anim as S25
    S25.A.OUT, S25.A.V7 = L.ANIM, PX6
    (L.ANIM / "in").mkdir(parents=True, exist_ok=True)
    (L.ANIM / "out").mkdir(parents=True, exist_ok=True)
    S25.A.ENT = S25.ENT
    S25.A.crops([])
    v6 = Image.open(PX6).convert("RGB")
    sh = v6.copy()
    from PIL import ImageDraw
    d = ImageDraw.Draw(sh)
    for k, e in S25.ENT.items():
        d.rectangle(tuple(e["box"]), outline=(0, 255, 120), width=2)
        d.text((e["box"][0] + 3, e["box"][1] + 3), k, fill=(0, 255, 120))
    sh.save(L.ANIM / "crops.png")


def anim():
    import s25_st2_anim as S25
    S25.A.OUT, S25.A.V7 = L.ANIM, PX6
    S25.A.ENT = S25.ENT
    S25.A.build(list(S25.ENT))


if __name__ == "__main__":
    {"clean": clean, "crops": crops, "anim": anim, "masks": L.masks, "render": G.render,
     "export": G.export}[sys.argv[1]]()
