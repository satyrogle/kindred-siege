"""Bloodridge stage 2, more life over s26's layers (Jacob, 19 Nov 2026: "its aight but very bare minimum", then "go"
to Claude's six):
  1 wind     pink tamarisk petals and ember motes drift right across the forest and the floor; sand streaks run along
             the floor (stage 1's Sand)
  2 light    low red shafts from the eclipse fan down through the forest wall and breathe in held steps
  3 animals  stage 1's vulture perches on the right thorn tree's top branch and flaps now and then; carrion flies
             buzz round both ram skulls; two bronze flying scarabs cross (31 Oct plan: carrion flies and flying scarabs)
  4 the cave two ember eyes blink in the cave mouth; then they are gone and a burst of ember bats flies out and
             scatters (the hint of stage 3, the cave through the canyon)
  5 the sky  stage 1's sun boats cross far off, only where the sky shows (behind the branches)
  6 ambush   watcher 0 creeps right from trunk to trunk in held shuffling steps, waits, and creeps back
Every piece moves as a whole shape in whole pixels; the floor gets only the thin drifting streaks and petals.
python s27_st2_more.py bats        -> st2/bats/cands.png (the bat candidates, numbered)
python s27_st2_more.py render      -> st2/live2/ (frames, stage2-loop.gif, forest-2x.gif, cave-3x.gif, look, audit)
python s27_st2_more.py export      -> st2/layers/ (s26's layers plus more.json for Codex)"""
import json
import math
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_motion as MO
import s11_compose as CO
import s26_st2_live as L

ST2 = HERE / "st2"
OUT = ST2 / "live2"
BATS = ST2 / "bats"
PIECES = HERE / "gags" / "pieces"
W, H, N, FPS, NP = L.W, L.H, L.N, L.FPS, L.NP
YY, XX = L.YY, L.XX
FLOOR_Y = 366
FLY_DARK, FLY_WING = np.array([24, 16, 18]), np.array([170, 160, 165])
SKULLS = [(232, 186), (1118, 208)]
PERCH = (1174, 66)                      # the right thorn tree's top branch: the vulture's feet
CAVE = (690, 300)                       # where the bats come out
CAVE_EYES = [(679, 291), (707, 281)]    # left eye of each pair; the right eye is 4 px to its right
EYES_OFF, BAT_T = 112, 118              # the eyes go at 112; the burst starts at 118
CREEP = dict(k=0, out=(96, 150), back=(222, 276), dx=54)
VULT_FLAP = 150
BOATS = [("boat3", 960, 4, 0.15), ("boat2", 420, 30, 0.2)]     # clear of the eclipse and the vulture


def strip(p, fw):
    a = np.asarray(Image.open(p).convert("RGBA")).astype(np.int64)
    return [a[:, k * fw:(k + 1) * fw] for k in range(a.shape[1] // fw)]


def paste(img, fr, x0, y0, mask=None, flip=False):
    if flip:
        fr = fr[:, ::-1]
    ys, xs = np.nonzero(fr[..., 3] > 127)
    ty, tx = ys + int(y0), xs + int(x0)
    ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
    ys, xs, ty, tx = ys[ok], xs[ok], ty[ok], tx[ok]
    if mask is not None:
        k = mask[ty, tx]
        ys, xs, ty, tx = ys[k], xs[k], ty[k], tx[k]
    img[ty, tx] = fr[ys, xs, :3]


def top_colours(S, box, test, n):
    x0, y0, x1, y1 = box
    p = S[y0:y1, x0:x1].reshape(-1, 3)
    p = p[test(p)]
    u, c = np.unique(p, axis=0, return_counts=True)
    return u[np.argsort(-c)[:n]]


def bat_frames():
    fs = sorted((BATS / "anim").glob("f*.png"), key=lambda p: int(p.stem[1:]))
    if len(fs) < 3:
        return None
    return [np.asarray(Image.open(p).convert("RGBA")).astype(np.int64) for p in fs[1:]]


class Particles:
    """Petals tumble and drift right with a slow bob; embers rise a little and flicker in held steps."""

    def __init__(self, S, near, seed=719):
        rng = np.random.default_rng(seed)
        pinks = top_colours(S, (120, 240, 640, 360),
                            lambda p: (p[:, 0] > 170) & (p[:, 0] > p[:, 1] + 60) & (p[:, 2] > p[:, 1]), 6)
        lum = pinks @ L.LUMW
        # a light face and a dark rose edge, so a petal reads on the sand as well as on the bushes
        self.pl = np.minimum(255, pinks[np.argmax(lum)] + 40)
        self.pd = pinks[np.argmin(lum)]
        self.eb, self.ed = np.array([255, 196, 96]), np.array([214, 84, 40])
        self.near = near
        self.p = []
        for _ in range(70):                                  # petals: along the forest and over the floor
            y = rng.uniform(170, 360) if rng.random() < 0.6 else rng.uniform(380, 700)
            self.p.append(("petal", rng.uniform(-40, W), y, rng.uniform(0.6, 1.5), rng.uniform(2, 7),
                           int(rng.choice([24, 32, 48])), rng.uniform(0, 6.3), rng.uniform(0.05, 0.2)))
        for _ in range(32):                                  # embers: forest and lower sky
            self.p.append(("ember", rng.uniform(-40, W), rng.uniform(120, 350), rng.uniform(0.3, 0.9),
                           rng.uniform(1, 4), int(rng.choice([36, 48])), rng.uniform(0, 6.3), -rng.uniform(0.05, 0.15)))

    def apply(self, img, f):
        for i, (kind, x0, y0, vx, a, per, ph, vy) in enumerate(self.p):
            x = int(round((x0 + vx * f) % (W + 40) - 20))
            y = int(round(y0 + vy * f + a * math.sin(2 * math.pi * f / per + ph)))
            if kind == "petal":
                if y >= FLOOR_Y + 2 and y < H - 1 and self.near[y, max(0, min(W - 1, x))]:
                    continue
                if (f // 4 + i) % 2 == 0:                    # tumbling: a 3 x 3 face, then a long edge on
                    pts = [((0, 0), self.pl), ((1, 0), self.pl), ((0, 1), self.pl), ((1, 1), self.pd),
                           ((2, 1), self.pd), ((1, 2), self.pd)]
                else:
                    pts = [((0, 0), self.pl), ((1, 0), self.pl), ((2, 1), self.pd), ((3, 1), self.pd)]
            else:
                hot = ((f // 3 + i) % 4) != 0
                pts = [((0, 0), self.eb if hot else self.ed)] + ([((1, 0), self.ed)] if hot and i % 2 else [])
            for (dx, dy), c in pts:
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H:
                    img[yy, xx] = c


class Shafts:
    """Rays from the eclipse fanning down through the forest wall; each ray steps between three held levels of a
    blend toward warm red, its own beat, never on the sky or the fight floor."""
    SEQ = [1, 2, 2, 1, 0, 0, 1, 1]
    HOLD = 6

    def __init__(self, S, ecl):
        ex, ey, er = ecl
        ang = np.degrees(np.arctan2(YY - ey, XX - ex))
        band = (YY > 150) & (YY < FLOOR_Y - 2)
        self.warm = np.array([255, 120, 84], float)
        self.r = []
        for k, (a0, w) in enumerate([(152, 2.2), (138, 1.6), (121, 1.4), (58, 1.4), (41, 1.8), (27, 2.2)]):
            m = band & (np.abs(ang - a0) < w)
            ys, xs = np.nonzero(m)
            self.r.append((ys, xs, k * 7))

    def apply(self, img, f):
        for ys, xs, o in self.r:
            lv = self.SEQ[(((f % N) + o) // self.HOLD) % len(self.SEQ)]
            if lv == 0:
                continue
            c = img[ys, xs].astype(float)
            img[ys, xs] = np.round(c + (self.warm - c) * (0.08 * lv)).astype(np.int64)


def setup():
    st = L.setup()
    S = st["S"]
    notes = list(st["notes"])
    w0 = [w for w in st["watchers"] if w["k"] == CREEP["k"]]
    st["watchers"] = [w for w in st["watchers"] if w["k"] != CREEP["k"]]
    st["creeper"] = w0[0] if w0 else None
    floor = (YY >= FLOOR_Y + 2) & ~L.dil(st["near"], 1)
    CO.Y0 = FLOOR_Y
    st["sand"] = CO.Sand(S, floor, 22, 717)
    st["parts"] = Particles(S, st["near"])
    st["shafts"] = Shafts(S, st["ecl"])
    st["vidle"] = strip(PIECES / "vulture_idle.png", 48)
    st["vflap"] = strip(PIECES / "vulture_flap.png", 48)
    v0 = st["vidle"][0]
    rows = np.nonzero((v0[..., 3] > 127).any(1))[0]
    cols = np.nonzero((v0[..., 3] > 127).any(0))[0]
    st["vxy"] = (PERCH[0] - (cols.min() + cols.max()) // 2, PERCH[1] - rows.max())
    st["flyer"] = strip(PIECES / "flyer_fly.png", 24)
    st["boats"] = []
    for name, x, y, v in BOATS:
        z = np.load(HERE / "anim" / name / "loop.npz")
        st["boats"].append((z["frames"].astype(np.int64), x, y, v, int(z["hold"])))
    st["bats"] = bat_frames()
    eye = top_colours(S, (60, 280, 460, 366), lambda p: (p[:, 0] > 200) & (p[:, 1] < 140) & (p[:, 2] < 90), 2)
    st["eye"] = eye[0] if len(eye) else np.array([255, 96, 40])
    rng = np.random.default_rng(23)
    st["batpaths"] = [(BAT_T + k + (k % 3), math.radians(rng.uniform(-160, -20)), rng.uniform(5.0, 7.5),
                       rng.uniform(-0.01, 0.01), rng.uniform(0, 6.3)) for k in range(9)]   # 19 Nov: a turn of
    # up to 0.035 a frame curled two bats down over the fight floor; at 0.01 they all leave up and out
    notes.append("more: petals and embers %d, sand streaks 22, shafts 6, vulture at %s, flies 8, scarabs 2, boats %d, "
                 "bats %s" % (len(st["parts"].p), st["vxy"], len(st["boats"]),
                              "%d frames" % len(st["bats"]) if st["bats"] else "not made yet"))
    st["notes"] = notes
    return st


def creep_dx(f):
    a, b = CREEP["out"]
    c, d = CREEP["back"]
    if f < a:
        return 0, 0
    if f < b:
        s = min(CREEP["dx"], 3 * ((f - a) // 3 + 1))
        return s, (f // 3) % 2
    if f < c:
        return CREEP["dx"], 0
    if f < d:
        s = max(0, CREEP["dx"] - 3 * ((f - c) // 3 + 1))
        return s, (f // 3) % 2
    return 0, 0


def frame(st, f):
    img = L.frame(st, f)
    S = st["S"]
    for fr, x, y, v, hold in st["boats"]:
        k = (f // hold) % len(fr)
        paste(img, fr[k], x + int(v * f), y + (1 if (f // 24) % 2 else 0), mask=st["skyok"])
    st["shafts"].apply(img, f)
    # the cave eyes, gone just before the bats come out
    if f < EYES_OFF or f >= BAT_T + 90:
        for j, (x, y) in enumerate(CAVE_EYES):
            if (f + 17 * j) % 64 in (5, 6):
                continue
            for dx in (0, 4):
                img[y, x + dx:x + dx + 2] = st["eye"]
    # the creeping watcher
    w = st["creeper"]
    if w is not None:
        dx, bob = creep_dx(f)
        cols = w["cols"].copy()
        if (f % N) in (L.BLINK[w["k"]], L.BLINK[w["k"]] + 1):
            cols[w["eye"]] = w["shut"]
        ty, tx = w["ys"] - bob, w["xs"] + dx
        ok = (tx >= 0) & (tx < W)
        img[ty[ok], tx[ok]] = cols[ok]
    # carrion flies round the skulls
    for i in range(8):
        cx, cy = SKULLS[i % 2]
        rx, ry, per = 9 + 2 * (i % 4), 4 + (i % 3), [24, 32, 36, 48][i % 4]
        a = 2 * math.pi * f / per + i * 1.7
        px = int(round(cx + rx * math.cos(a)))
        py = int(round(cy + ry * math.sin(a) + 1.5 * math.sin(2 * math.pi * f / 12 + i)))
        img[py, px] = FLY_DARK
        if (f + i) % 2 == 0:
            img[py - 1, px] = FLY_WING
    # the vulture: idle, one flap every 8 s
    t = (f % N) - (VULT_FLAP % N)
    if 0 <= t < 2 * len(st["vflap"]):
        vf = st["vflap"][t // 2]
    else:
        vf = st["vidle"][(f // 3) % len(st["vidle"])]
    paste(img, vf, *st["vxy"])
    # two bronze scarabs fly past: one right to left over the forest, one left to right lower down
    for (t0, y0, v, flip) in ((20, 236, -7, False), (160, 196, 6, True)):
        t = f - t0
        x = (W + 10 + v * t) if v < 0 else (-30 + v * t)
        if -30 < x < W + 10 and t >= 0:
            paste(img, st["flyer"][(f // 1) % len(st["flyer"])], x, y0 + int(round(6 * math.sin(t / 7.0))),
                  flip=flip)
    st["parts"].apply(img, f)
    st["sand"].apply(img, f)
    # the bats
    if st["bats"]:
        for k, (t0, ang, sp, turn, ph) in enumerate(st["batpaths"]):
            t = f - t0
            if t < 0:
                continue
            a = ang + turn * t
            x = CAVE[0] + sp * t * math.cos(a) + 3 * math.sin(t / 2.0 + ph)
            y = CAVE[1] + sp * t * math.sin(a) + 2 * math.sin(t / 1.5 + ph)
            if not (-30 < x < W + 6 and -30 < y < H):
                continue
            bf = st["bats"][(f + k) % len(st["bats"])]
            paste(img, bf, x - 12, y - 12, flip=math.cos(a) < 0)
    return img


def bats():
    """Numbered sheet of the bat candidates from the create_image_pro job (st2/bats/cand/<k>.png)."""
    fs = sorted((BATS / "cand").glob("*.png"), key=lambda p: int(p.stem))
    font = ImageFont.truetype("arialbd.ttf", 14)
    cols, s = 8, 4
    sh = Image.new("RGB", (cols * (24 * s + 8), ((len(fs) + cols - 1) // cols) * (24 * s + 22)), (60, 40, 54))
    d = ImageDraw.Draw(sh)
    for i, p in enumerate(fs):
        x, y = (i % cols) * (24 * s + 8), (i // cols) * (24 * s + 22)
        sh.paste(Image.open(p).convert("RGBA").resize((24 * s, 24 * s), Image.NEAREST), (x, y + 18),
                 Image.open(p).convert("RGBA").resize((24 * s, 24 * s), Image.NEAREST))
        d.text((x + 2, y + 2), p.stem, fill=(255, 230, 120), font=font)
    sh.save(BATS / "cands.png")
    print("sheet", BATS / "cands.png", len(fs))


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
        if f in (0, 60, 124, 132, 150, 160, 190):
            keep[f] = a
        prev = a
    moving = count > 0
    rep = st["notes"] + ["pixels that move: %.1f%% of the stage (s26: 8.3%%)" % (100 * moving.mean())]
    for name, (x0, y0, x1, y1) in (("sky y<160", (0, 0, W, 160)), ("forest y 160..366", (0, 160, W, 366)),
                                   ("floor y>=366", (0, 366, W, H))):
        rep.append("  %s: %.1f%%" % (name, 100 * moving[y0:y1, x0:x1].mean()))
    L.gif(str(fd / "f%03d.png"), OUT / "stage2-loop.gif", 1)
    L.gif(str(fd / "f%03d.png"), OUT / "forest-2x.gif", 2, crop=(688, 230, 344, 140))
    L.gif(str(fd / "f%03d.png"), OUT / "right-2x.gif", 2, crop=(688, 230, 688, 20))
    for p in sorted(OUT.glob("*.gif")):
        rep.append("gif: %s (%d KB)" % (p.name, p.stat().st_size // 1024))
    look = Image.new("RGB", (W, 2 * (H // 2) + 6), (255, 255, 255))
    for j, fk in enumerate((0, 124, 132, 160)):
        look.paste(Image.fromarray(keep[fk]).resize((W // 2, H // 2), Image.NEAREST), ((j % 2) * (W // 2 + 6) - (j % 2) * 6,
                                                                                         (j // 2) * (H // 2 + 6)))
    look.save(OUT / "look.png")
    z = Image.new("RGB", (4 * 344, 2 * 230 + 6), (255, 255, 255))
    for j, fk in enumerate((60, 124, 132, 150)):
        z.paste(Image.fromarray(keep[fk]).crop((518, 180, 862, 360)).resize((344, 180), Image.NEAREST), (j * 344, 0))
        z.paste(Image.fromarray(keep[fk]).crop((1060, 10, 1290, 125)).resize((344, 172), Image.NEAREST),
                (j * 344, 236))
    z.save(OUT / "zoom.png")
    (OUT / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


def export():
    L.export()
    st = setup()
    lay = L.LAY
    (lay / "more").mkdir(exist_ok=True)
    if st["bats"]:
        Image.fromarray(np.concatenate([b.astype(np.uint8) for b in st["bats"]], 1)).save(lay / "more" / "bat_flap.png")
    for n in ("vulture_idle.png", "vulture_flap.png", "flyer_fly.png"):
        shutil.copy(PIECES / n, lay / "more" / n)
    more = dict(
        note="Bloodridge stage 2, more life (s27). Numbers are Claude's starting values, Jacob's to change.",
        watcher_creep=dict(watcher=CREEP["k"], step_px=3, step_frames=3, distance_px=CREEP["dx"],
                           bob_px=1, preview_out=CREEP["out"], preview_back=CREEP["back"],
                           note="slide right in 3 px steps, 1 px bob every other step, wait, slide back; in the game "
                           "every 15 to 25 s"),
        vulture=dict(idle="more/vulture_idle.png", flap="more/vulture_flap.png", frame=[48, 48],
                     top_left=list(map(int, st["vxy"])), idle_hold=3, flap_hold=2, flap_every_frames=N),
        flies=dict(skulls=SKULLS, count=8, dark=FLY_DARK.tolist(), wing=FLY_WING.tolist(),
                   note="as s16: orbits rx 9..15, ry 4..6, periods 24/32/36/48, a 1.5 px buzz; the wing pixel on "
                   "every other frame"),
        scarabs=dict(file="more/flyer_fly.png", frame=[24, 24],
                     passes=[dict(start=20, y=236, px_per_frame=-7), dict(start=160, y=196, px_per_frame=6,
                                                                           flipped=True)],
                     bob="6 px sine, t / 7"),
        boats=[dict(loop=n, top_left=[x, y], px_per_frame=v, draw_only_on="clouds_show_mask.png") for n, x, y, v in
               BOATS],
        cave=dict(eyes=CAVE_EYES, eye_colour=np.asarray(st["eye"]).tolist(), eyes_off=EYES_OFF, bats_from=CAVE,
                  bat_burst_frame=BAT_T, bats=9, bat_file="more/bat_flap.png" if st["bats"] else None,
                  note="eyes blink (2 frames shut every 64), go dark, then 9 bats leave the cave mouth on fanned "
                  "paths up and out at 5 to 7.5 px a frame with a flutter; in the game every 20 to 40 s"),
        shafts=dict(from_eclipse=True, angles_deg=[152, 138, 121, 58, 41, 27], widths_deg=[2.2, 1.6, 1.4, 1.4, 1.8,
                    2.2], rows=[151, FLOOR_Y - 2], warm=[255, 120, 84], blend_per_level=0.08, levels=Shafts.SEQ,
                    hold=Shafts.HOLD),
        wind=dict(petals=26, embers=16, sand_streaks=22, note="see Particles and s11_compose.Sand"))
    (lay / "more.json").write_text(json.dumps(more, indent=1, default=lambda o: np.asarray(o).tolist()),
                                   encoding="utf-8")
    print("exported more.json")


if __name__ == "__main__":
    {"bats": bats, "render": render, "export": export}[sys.argv[1]]()
