"""Bloodridge stage 2, layer 1 gags (Jacob, 19 Nov 2026: "now do layer 1", then "go" to Claude's four). Over the
floor of s28 (st2/stage2_px_v2.png) and everything s26 and s27 move:
  2 the doum fruit  a fruit drops from the near left palm, falls behind the tamarisk, bounces out onto the sand twice
                    and rolls to a stop (in the game: a heavy hit near the palm shakes one loose)
  3 the scarab      stage 1's scarab walks out of the tamarisk and rolls the fruit along like dung; an ambush arrow
                    thunks into the sand right ahead of it; it plays dead, legs twitching; then it gets up and sneaks
                    back into the bush pushing the fruit, fast
  4 the fennec      a desert fox pops out of a burrow near the far edge, ears twitching, and watches the fight; it
                    ducks when the arrow lands, peeks back up eyes first, and goes down again before the loop ends
python s29_st2_gags.py foxes        -> st2/fox/cands.png (the fox candidates, numbered)
python s29_st2_gags.py render       -> st2/live3/ (frames, stage2-loop.gif, floor-2x.gif, look, zoom, audit)
python s29_st2_gags.py export       -> st2/layers/ (s27's export plus gags.json and the gag sprites)"""
import json
import math
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s26_st2_live as L
import s27_st2_more as M27

ST2 = HERE / "st2"
L.PXS = ST2 / "stage2_px_v2.png"
OUT = ST2 / "live3"
FOX = ST2 / "fox"
PIECES = HERE / "gags" / "pieces"
W, H, N, FPS, NP = L.W, L.H, L.N, L.FPS, L.NP
YY, XX = L.YY, L.XX
GY = 742                              # the gag ground row (feet and the fruit's bottom), bottom left of the floor
OCC = (YY > 600) & (XX < 270)         # the near left tamarisk is drawn back over the gags here
FRUIT_FROM = (60, 545)                # under the near left palm's crown
BURROW = (330, 388)                   # the fox's burrow (centre of the hole)
# the fruit's path: fall, two bounces, a roll (frame, x of its centre)
T_DROP, T_LAND1, T_LAND2, T_LAND3, T_REST = 24, 40, 52, 60, 78
X_LAND1, X_LAND2, X_LAND3, X_REST = 60, 120, 160, 238
# the scarab: walk out, push, the arrow, dead, up again, sneak home
T_WALK, T_PUSH, T_ARROW, T_UP, T_SNEAK, T_GONE = 90, 130, 178, 232, 250, 288
BX_START = 140
X_PUSHED = 262
ARROW_FROM, ARROW_FLY = (1000, 120), 8
# the fox
FOX_SEQ = [(10, 18, "up"), (178, 182, "down"), (214, 222, "half"), (230, 238, "up"), (276, 284, "down")]


def strip(p, fw):
    a = np.asarray(Image.open(p).convert("RGBA")).astype(np.int64)
    return [a[:, k * fw:(k + 1) * fw] for k in range(a.shape[1] // fw)]


def low_row(fr):
    return int(np.nonzero((fr[..., 3] > 127).any(1))[0].max())


def paste(img, fr, x0, y0, flip=False, clip_y=None, mask=None):
    if flip:
        fr = fr[:, ::-1]
    ys, xs = np.nonzero(fr[..., 3] > 127)
    ty, tx = ys + int(round(y0)), xs + int(round(x0))
    ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
    if clip_y is not None:
        ok &= ty <= clip_y
    ys, xs, ty, tx = ys[ok], xs[ok], ty[ok], tx[ok]
    if mask is not None:
        k = ~mask[ty, tx]
        ys, xs, ty, tx = ys[k], xs[k], ty[k], tx[k]
    img[ty, tx] = fr[ys, xs, :3]


def fruit_sprite():
    """A doum fruit, 7 x 8: an egg of glossy orange brown with a dark outline, a lit side and a stalk stub."""
    out_c, dark, mid, lit = (52, 30, 24), (120, 62, 34), (172, 96, 46), (226, 150, 82)
    rows = ["..ooo..",
            ".oLLMo.",
            "oLLMMDo",
            "oLMMMDo",
            "oMMMDDo",
            "oMMDDDo",
            ".oDDDo.",
            "..ooo.."]
    cmap = {"o": out_c, "L": lit, "M": mid, "D": dark}
    a = np.zeros((8, 7, 4), np.int64)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in cmap:
                a[y, x, :3] = cmap[ch]
                a[y, x, 3] = 255
    return a


FOX_CUT = 22          # fox pick 0: rows from 22 down are its burrow (hole, paws on the rim, thrown up sand)


def fox_head(fr):
    """Only the fox: rows above the burrow, and in rows 18 to 21 only the middle (the sides there are the mound)."""
    h = fr.copy()
    h[FOX_CUT:] = 0
    h[18:FOX_CUT, :9] = 0
    h[18:FOX_CUT, 24:] = 0
    return h


def fox_frames():
    """The ear twitch loop (st2/fox/anim, frame 0 is PixelLab's copy of the input and is skipped), head only."""
    fs = sorted((FOX / "anim").glob("f*.png"), key=lambda p: int(p.stem[1:]))
    if len(fs) >= 3:
        fr = [np.asarray(Image.open(p).convert("RGBA")).astype(np.int64) for p in fs[1:]]
    else:
        pk = sorted(FOX.glob("pick_*.png"))
        if not pk:
            return None
        fr = [np.asarray(Image.open(pk[0]).convert("RGBA")).astype(np.int64)]
    return [fox_head(f) for f in fr]


def burrow(base):
    """The fox pick's own burrow, empty: its hole, rim and thrown up sand, with the fox and its paws taken out and
    the hole closed over them in the hole's darkest colour; baked into the floor at the burrow."""
    pk = sorted(FOX.glob("pick_*.png"))
    if not pk:
        return None
    a = np.asarray(Image.open(pk[0]).convert("RGBA")).astype(np.int64)
    head = fox_head(a)
    cols = np.nonzero((head[..., 3] > 127).any(0))[0]
    x0 = BURROW[0] - (cols.min() + cols.max()) // 2
    y0 = BURROW[1] + 1 - FOX_CUT
    b = a.copy()
    b[head[..., 3] > 127] = 0
    lum = b[..., :3] @ L.LUMW
    inner = (b[..., 3] > 127) & (lum < 50)
    dark = b[inner][np.argmin(lum[inner]), :3] if inner.any() else np.array([30, 18, 20])
    ys, xs = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    hole = (np.hypot((xs - 16.0) / 8.5, (ys - 22.5) / 3.2) <= 1.0)
    b[hole, :3] = dark
    b[hole, 3] = 255
    paste(base, b, x0, y0)
    return b


def setup():
    st = M27.setup()
    st["hole"] = burrow(st["base"])
    st["walk"] = strip(PIECES / "scarab_walk.png", 32)
    st["dead"] = strip(PIECES / "scarab_dead.png", 32)
    st["fruit"] = fruit_sprite()
    st["rots"] = [np.rot90(st["fruit"], k).copy() for k in range(4)]
    st["fox"] = fox_frames()
    st["sy"] = GY - low_row(st["walk"][0])
    st["occ"] = OCC & st["near"]
    st["notes"].append("gags: fruit, scarab (%d walk, %d dead frames), arrow, fox %s"
                       % (len(st["walk"]), len(st["dead"]), "%d frames" % len(st["fox"]) if st["fox"] else "missing"))
    return st


def fruit_at(f):
    """The fruit's centre (x, y) and rotation, or None when it is not on the floor or falling."""
    fh = 8
    if f < T_DROP:
        return None
    if f < T_LAND1:
        t = (f - T_DROP) / float(T_LAND1 - T_DROP)
        return X_LAND1, FRUIT_FROM[1] + (GY - fh // 2 - FRUIT_FROM[1]) * t * t, 0
    for (t0, t1, x0, x1, hgt) in ((T_LAND1, T_LAND2, X_LAND1, X_LAND2, 18), (T_LAND2, T_LAND3, X_LAND2, X_LAND3, 6)):
        if f < t1:
            u = (f - t0) / float(t1 - t0)
            return x0 + (x1 - x0) * u, GY - fh // 2 - hgt * 4 * u * (1 - u), (f // 2) % 4
    if f < T_REST:
        u = (f - T_LAND3) / float(T_REST - T_LAND3)
        return X_LAND3 + (X_REST - X_LAND3) * (1 - (1 - u) ** 2), GY - fh // 2, (f // 3) % 4
    return None                     # from here the scarab owns the fruit


def draw_scarab(st, img, f):
    walk, dead, rots = st["walk"], st["dead"], st["rots"]
    sy = st["sy"]
    fy = GY - 8                      # fruit top row when on the ground

    def with_fruit(bx, fx, frame, flip, rot):
        paste(img, frame, bx, sy, flip=flip, mask=st["occ"])
        paste(img, rots[rot], fx - 3, fy, mask=st["occ"])
    if T_REST <= f < T_WALK:
        paste(img, rots[0], X_REST - 3, fy, mask=st["occ"])
        return
    if T_WALK <= f < T_PUSH:
        u = (f - T_WALK) / float(T_PUSH - T_WALK)
        bx = BX_START + (X_REST - 19.5 - 4 - BX_START) * u
        paste(img, walk[(f // 2) % len(walk)], bx, sy, mask=st["occ"])
        paste(img, rots[0], X_REST - 3, fy, mask=st["occ"])
        return
    if T_PUSH <= f < T_ARROW:
        u = (f - T_PUSH) / float(T_ARROW - T_PUSH)
        fx = X_REST + (X_PUSHED - X_REST) * u
        with_fruit(fx - 19.5 - 4, fx, walk[(f // 2) % len(walk)], False, (f // 4) % 4)
        return
    if T_ARROW <= f < T_SNEAK:
        fx = X_PUSHED
        bx = fx - 19.5 - 4
        t = f - T_ARROW
        n = len(dead)
        if f < T_UP:
            k = min(n - 1, t // 2) if t < 2 * n else (n - 2 + ((t - 2 * n) // 3) % 2)
        else:
            k = max(0, n - 1 - (f - T_UP) // 2)
        paste(img, dead[k], bx, sy, mask=st["occ"])
        paste(img, rots[0], fx - 3, fy, mask=st["occ"])
        return
    if T_SNEAK <= f < T_GONE:
        fx = X_PUSHED - 3.2 * (f - T_SNEAK)
        bx = fx + 4 - (32 - 19.5) + 4      # mirrored: the beetle on the right, pushing left
        with_fruit(bx, fx, walk[f % len(walk)], True, (3 - (f // 2) % 4))


def arrow_pts(f):
    """The arrow's pixels (x, y, colour) at frame f: flying in from the right thorn trees, then stuck and quivering."""
    hit = (X_PUSHED + 22, GY)
    if f < T_ARROW - ARROW_FLY:
        return []
    d = np.array([hit[0] - ARROW_FROM[0], hit[1] - ARROW_FROM[1]], float)
    u = d / np.linalg.norm(d)
    if f < T_ARROW:
        s = (f - (T_ARROW - ARROW_FLY) + 1) / float(ARROW_FLY)
        head = np.array(ARROW_FROM, float) + d * s
        buried = 0
    else:
        head = np.array(hit, float)
        buried = 4
    q = 0
    if T_ARROW <= f < T_ARROW + 8:
        q = [1, -1, 1, 0, -1, 0, 1, 0][f - T_ARROW]
    nrm = np.array([-u[1], u[0]])
    pts = []
    for k in range(buried, 20):
        p = head - u * k + nrm * q * (k / 20.0)
        x, y = int(round(p[0])), int(round(p[1]))
        if k < buried + 2 and buried == 0:
            c = (70, 60, 56)
        elif k >= 15:
            c = (150, 34, 34)
            pts.append((x + int(round(nrm[0])), y + int(round(nrm[1])), (110, 24, 26)))
        else:
            c = (164, 124, 80)
        pts.append((x, y, c))
    return pts


def fox_dy(f, hgt):
    """How far the fox sits below its full height (hgt = fully hidden)."""
    state, last = hgt, 0
    for t0, t1, kind in FOX_SEQ:
        target = {"up": 0, "down": hgt, "half": hgt // 2}[kind]
        if f < t0:
            break
        if f < t1:
            u = (f - t0 + 1) / float(t1 - t0)
            return int(round(state + (target - state) * u))
        state = target
    return state


def frame(st, f):
    img = M27.frame(st, f)
    # the fox, clipped at the hole so it rises out of it
    if st["fox"]:
        fr = st["fox"][(f // 3) % len(st["fox"])]
        hgt = low_row(fr) + 1
        dy = fox_dy(f, hgt)
        if dy < hgt:
            cols = np.nonzero((fr[..., 3] > 127).any(0))[0]
            x0 = BURROW[0] - (cols.min() + cols.max()) // 2
            paste(img, fr, x0, BURROW[1] + 1 - hgt + dy, clip_y=BURROW[1] + 1)
    fa = fruit_at(f)
    if fa is not None:
        x, y, r = fa
        paste(img, st["rots"][r], x - 3, y - 4, mask=st["occ"])
    draw_scarab(st, img, f)
    for x, y, c in arrow_pts(f):
        if 0 <= x < W and 0 <= y < H:
            img[y, x] = c
    return img


def foxes():
    fs = sorted((FOX / "cand").glob("*.png"), key=lambda p: int(p.stem))
    font = ImageFont.truetype("arialbd.ttf", 14)
    cols, s, z = 8, 4, 32
    sh = Image.new("RGB", (cols * (z * s + 8), ((len(fs) + cols - 1) // cols) * (z * s + 22)), (200, 158, 96))
    d = ImageDraw.Draw(sh)
    for i, p in enumerate(fs):
        x, y = (i % cols) * (z * s + 8), (i // cols) * (z * s + 22)
        im = Image.open(p).convert("RGBA").resize((z * s, z * s), Image.NEAREST)
        sh.paste(im, (x, y + 18), im)
        d.text((x + 2, y + 2), p.stem, fill=(40, 20, 20), font=font)
    sh.save(FOX / "cands.png")
    print("sheet", FOX / "cands.png", len(fs))


def render():
    st = setup()
    fd = OUT / "frames"
    if fd.exists():
        shutil.rmtree(fd)
    fd.mkdir(parents=True)
    count = np.zeros((H, W), np.int32)
    prev, keep = None, {}
    for f in range(NP):
        a = frame(st, f).clip(0, 255).astype(np.uint8)
        Image.fromarray(a).save(fd / ("f%03d.png" % f))
        if prev is not None:
            count += (a != prev).any(2)
        if f in (30, 46, 70, 110, 150, 176, 179, 200, 220, 260):
            keep[f] = a
        prev = a
    moving = count > 0
    rep = st["notes"] + ["pixels that move: %.1f%% of the stage" % (100 * moving.mean())]
    for name, (x0, y0, x1, y1) in (("sky y<160", (0, 0, W, 160)), ("forest y 160..366", (0, 160, W, 366)),
                                   ("floor y>=366", (0, 366, W, H))):
        rep.append("  %s: %.1f%%" % (name, 100 * moving[y0:y1, x0:x1].mean()))
    L.gif(str(fd / "f%03d.png"), OUT / "stage2-loop.gif", 1)
    L.gif(str(fd / "f%03d.png"), OUT / "floor-2x.gif", 2, crop=(688, 230, 0, 538))
    L.gif(str(fd / "f%03d.png"), OUT / "fox-3x.gif", 3, crop=(160, 80, 250, 330))
    for p in sorted(OUT.glob("*.gif")):
        rep.append("gif: %s (%d KB)" % (p.name, p.stem and p.stat().st_size // 1024))
    ks = sorted(keep)
    z = Image.new("RGB", (5 * 300, 2 * (3 * 80) + 2 * (2 * 60) + 18), (255, 255, 255))
    for j, fk in enumerate(ks):
        im = Image.fromarray(keep[fk])
        z.paste(im.crop((20, 680, 320, 760)).resize((300 * 1, 80 * 3), Image.NEAREST) if False else
                im.crop((20, 680, 320, 760)).resize((300, 80 * 3 // 3 * 1), Image.NEAREST), ((j % 5) * 300, 0))
    zz = Image.new("RGB", (5 * 300, 4 * 200 + 18), (255, 255, 255))
    for j, fk in enumerate(ks):
        im = Image.fromarray(keep[fk])
        zz.paste(im.crop((70, 650, 370, 750)).resize((300, 100)).resize((300, 100), Image.NEAREST),
                 ((j % 5) * 300, (j // 5) * 206))
        zz.paste(im.crop((280, 340, 380, 400)).resize((300, 180), Image.NEAREST), ((j % 5) * 300, 412 + (j // 5) * 206))
    zz.save(OUT / "zoom.png")
    Image.fromarray(keep[176]).save(OUT / "f176.png")
    (OUT / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


def export():
    M27.export()
    st = setup()
    lay = L.LAY
    (lay / "gags").mkdir(exist_ok=True)
    Image.fromarray(st["fruit"].astype(np.uint8)).save(lay / "gags" / "doum_fruit.png")
    for n in ("scarab_walk.png", "scarab_dead.png"):
        shutil.copy(PIECES / n, lay / "gags" / n)
    if st["fox"]:
        Image.fromarray(np.concatenate([f.astype(np.uint8) for f in st["fox"]], 1)).save(lay / "gags" / "fox.png")
    Image.fromarray(st["base"].clip(0, 255).astype(np.uint8)).save(lay / "back_still_with_burrow.png")
    g = dict(
        note="Bloodridge stage 2 floor gags (s29). Numbers are Claude's starting values, Jacob's to change.",
        ground_y=GY, near_left_bush_redrawn_over="near_corners.png where y > 600 and x < 270",
        fruit=dict(file="gags/doum_fruit.png", drop_from=FRUIT_FROM, frames=[T_DROP, T_LAND1, T_LAND2, T_LAND3,
                   T_REST], xs=[X_LAND1, X_LAND2, X_LAND3, X_REST], bounces_px=[18, 6],
                   in_game_trigger="a heavy hit within 120 px of the near left palm, or every 30 to 60 s"),
        scarab=dict(walk="gags/scarab_walk.png", dead="gags/scarab_dead.png", frame=[32, 24],
                    frames=dict(walk_out=T_WALK, push=T_PUSH, arrow=T_ARROW, get_up=T_UP, sneak=T_SNEAK,
                                gone=T_GONE), start_x=BX_START, pushed_to_x=X_PUSHED,
                    note="the fruit sits where stage 1's dung ball was (sprite x 19.5, y 16.5); plays dead as s16, "
                    "legs twitching (frames 7 and 8 every 3 frames); sneaks home mirrored at 3.2 px a frame",
                    in_game_trigger="also plays dead when a blow lands within 40 px"),
        arrow=dict(from_xy=ARROW_FROM, lands=[X_PUSHED + 22, GY], flight_frames=ARROW_FLY, length_px=20,
                   buried_px=4, quiver=[1, -1, 1, 0, -1, 0, 1, 0],
                   colours=dict(shaft=[164, 124, 80], head=[70, 60, 56], feathers=[150, 34, 34])),
        fox=dict(file="gags/fox.png" if st["fox"] else None, burrow=BURROW, hold=3, sequence=FOX_SEQ,
                 note="rises out of the hole (clipped at the hole's row); ducks when a hit or an arrow lands within "
                 "150 px; peeks back eyes first"))
    (lay / "gags.json").write_text(json.dumps(g, indent=1), encoding="utf-8")
    print("exported gags.json")


if __name__ == "__main__":
    {"foxes": foxes, "render": render, "export": export}[sys.argv[1]]()
