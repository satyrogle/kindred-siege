"""Bloodridge stage 2 brought to life, in layers (Jacob, 19 Nov 2026: "go" to the plan: the stage painted twice so it
comes apart into layers, each layer moving as a whole shape, never pixel by pixel).
Back to front:
  sky        the clouds are where the stage and the clean plate (s24, GPT with the clouds taken out) differ in the sky;
             they drift right over the clear sky, higher pieces faster
  glows      Living Worlds colour cycling: the eclipse corona pulses outward, the citadel's fire flickers upward
  watchers   the four hooded watchers are their own sprites over the clean plate (bushes behind them): their ember eyes
             blink at different times, and now and then one ducks down out of sight, waits, and comes back up
  loops      PixMiniMax loops (s25): two far palm crowns, the skulls and bandages on both thorn trees, the two near
             corner palm crowns; only the pixels that really move are taken, so the thorn branches behind stay still
  near       the near corner palms and tamarisk, their own layer over the floor (the clean plate shows the floor under)
The floor is the fight layer and stays still. Everything repeats every 96 frames (8 s) but the clouds and the ducks;
the preview runs 288 frames (24 s) at 12 fps.
python s26_st2_live.py masks    -> st2/live/masks.png (every layer's mask over the stage, for checking)
python s26_st2_live.py render   -> st2/live/frames, stage2-loop.gif, forest-2x.gif, look.png, audit.txt
python s26_st2_live.py export   -> st2/layers/ (every layer as its own file, manifest.json for Codex)"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_motion as MO
import s11_sky as SK

ST2 = HERE / "st2"
PXS, CLEAN, ANIM = ST2 / "stage2_px.png", ST2 / "clean" / "take_1.png", ST2 / "anim"
LIVE, LAY = ST2 / "live", ST2 / "layers"
W, H, N, FPS, NP = 1376, 768, 96, 12, 288
YY, XX = np.mgrid[0:H, 0:W]
LUMW = np.array([0.30, 0.59, 0.11])
SKY_Y = 160                                   # clouds live above this row
WATCH = [(70, 290, 160, 366), (365, 300, 455, 366), (980, 300, 1070, 366), (1225, 300, 1315, 366)]
NEAR = [(0, 368, 250, H), (1120, 368, W, H)]
LOOPS = ["palmL", "palmR", "hangL", "hangR", "nearL", "nearR"]
DUCKS = {1: 40, 2: 196}                       # watcher index: frame its duck starts (once in the 24 s preview)
BLINK = [11, 40, 69, 27]                      # each watcher's blink frame in the 8 s loop (2 frames shut)
CLOUD_V, CLOUD_SPLIT = (1 / 6.0, 1 / 12.0), 60
HOLD = 3                                      # loop frames held 3 (4 changes a second, a slow evening wind)


def dil(m, n=1):
    for _ in range(n):
        m = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)
    return m


def ero(m, n=1):
    for _ in range(n):
        m = m & np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)
    return m


def fill_holes(m):
    """Fill what the outside cannot reach (4 connected flood from the border of the mask's own box)."""
    out = ~m
    seen = np.zeros_like(m)
    h, w = m.shape
    stack = [(y, x) for y in range(h) for x in (0, w - 1) if out[y, x]] + \
            [(y, x) for x in range(w) for y in (0, h - 1) if out[y, x]]
    for y, x in stack:
        seen[y, x] = True
    while stack:
        y, x = stack.pop()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < h and 0 <= nx < w and out[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                stack.append((ny, nx))
    return m | (out & ~seen)


def row_fill(src, hole):
    out = src.copy()
    w = src.shape[1]
    idx = np.arange(w)
    for y in np.unique(np.nonzero(hole)[0]):
        ok = ~hole[y]
        if not ok.any():
            continue
        lft = np.maximum.accumulate(np.where(ok, idx, -1))
        rgt = np.minimum.accumulate(np.where(ok, idx, w)[::-1])[::-1]
        use_l = (lft >= 0) & ((idx - lft <= rgt - idx) | (rgt >= w))
        near = np.where(use_l, lft, np.clip(rgt, 0, w - 1))
        out[y, hole[y]] = src[y, near[hole[y]]]
    return out


def onto_stage(C, S):
    """The clean plate in the stage's own colours: each clean colour becomes the stage colour it most often sits on
    where the two agree closely; the rest go to the nearest stage colour (s11_sky's table)."""
    good = np.abs(C - S).sum(2) < 40
    ks, kd = SK.key(C[good]), SK.key(S[good])
    u, cnt = np.unique(ks * (1 << 24) + kd, return_counts=True)
    us, ud = u // (1 << 24), u % (1 << 24)
    order = np.lexsort((-cnt, us))
    us, ud = us[order], ud[order]
    first = np.ones(len(us), bool)
    first[1:] = us[1:] != us[:-1]
    lk, lv = us[first], ud[first]
    pal = np.unique(S.reshape(-1, 3), axis=0)
    kb = SK.key(C).reshape(-1)
    pos = np.clip(np.searchsorted(lk, kb), 0, len(lk) - 1)
    hit = lk[pos] == kb
    flat = C.reshape(-1, 3).copy()
    flat[hit] = SK.unkey(lv[pos[hit]])
    flat[~hit] = SK.snap(flat[~hit], pal)
    return flat.reshape(H, W, 3), float(hit.mean())


class Glow:
    """Living Worlds colour cycling (s2_cycle.Glow): bands of a shape step through 0, 1/3, 2/3, 1, 2/3, 1/3 of a blend
    toward the shape's brightest colour, one band a beat, so whole bands change together and nothing sparkles."""
    TRI = np.array([0.0, 1 / 3, 2 / 3, 1.0, 2 / 3, 1 / 3])

    def __init__(self, name, S, mask, band, k, amount, off=0):
        self.name = name
        self.ys, self.xs = np.nonzero(mask)
        self.c = S[self.ys, self.xs].astype(np.float64)
        self.top = self.c[np.argmax(self.c @ LUMW)]
        self.band = band[self.ys, self.xs].astype(int) % 6
        assert N % (k * 6) == 0, (name, k)
        self.every, self.amount, self.off = N // (k * 6), amount, off

    def apply(self, img, f):
        s = self.TRI[(self.band - ((f % N) + self.off) // self.every) % 6]
        img[self.ys, self.xs] = np.round(self.c + (self.top - self.c) * (self.amount * s)[:, None]).astype(np.int64)


def setup():
    S = np.asarray(Image.open(PXS).convert("RGB")).astype(np.int64)
    Craw = np.asarray(Image.open(CLEAN).convert("RGB")).astype(np.int64)
    C, hitrate = onto_stage(Craw, S)
    notes = ["clean plate on the stage's colours: %.0f%% by the table, the rest to the nearest" % (100 * hitrate)]
    dC = np.abs(S - C).sum(2)
    dL = np.abs(S @ LUMW - C @ LUMW)
    lum = S @ LUMW
    # the eclipse: its dark disc near the top middle
    disc0 = (lum < 40) & (np.hypot(XX - 840, YY - 42) < 40)
    cy, cx = np.nonzero(disc0)
    ecx, ecy = float(cx.mean()), float(cy.mean())
    er = float(np.sqrt(disc0.sum() / np.pi))
    r = np.hypot(XX - ecx, YY - ecy)
    notes.append("eclipse disc centre (%.0f, %.0f), radius %.1f" % (ecx, ecy, er))
    fiery = (S[..., 0] > 150) & (S[..., 0] > S[..., 2] + 50)
    # clouds: where the stage and the clean plate differ in the sky, away from the eclipse
    cs = C.astype(np.float64)
    skyish = (cs[..., 2] > cs[..., 1] + 12) & ((cs @ LUMW) < 150)
    region = (YY < SKY_Y) & (r > er + 26)
    # the thorn branches reach into the sky and the clean plate redrew them: keep 4 px off any bone pixel
    bone = (lum > 130) & (S[..., 1] > 110)
    region &= ~dil(bone & (YY < SKY_Y + 10), 4)
    # a cloud pixel is red or magenta in the stage (R over B); the violet sky between the branches is not
    raw = region & skyish & (S[..., 0] > S[..., 2] + 10) & ((dL > 14) | (dC > 60))
    raw = ero(dil(raw, 1), 1) & region
    cloud = np.zeros((H, W), bool)
    pieces = MO.components(raw, 60)
    for ys, xs in pieces:
        cloud[ys, xs] = True
    ss = S.astype(np.float64)
    sky_s = (ss[..., 2] > ss[..., 1] + 12) & ((ss @ LUMW) < 150)       # sky in the stage too, so never the cliffs
    skyok = region & ((skyish & sky_s) | cloud)
    notes.append("clouds: %d pieces, %d px" % (len(pieces), int(cloud.sum())))
    base = S.copy()
    base[cloud] = C[cloud]
    # glows: the corona pulses outward, the citadel fire flickers upward
    corona = fiery & (r > er) & (r < er + 30)
    fire = fiery & (np.abs(XX - ecx) < 26) & (YY > ecy + er + 8) & (YY < ecy + er + 50)
    glows = [Glow("corona", S, corona, np.floor((r - er) / 3.0), 4, 0.45),
             Glow("citadel_fire", S, fire, np.floor((YY.max() - YY) / 2.0), 8, 0.55, off=1)]
    notes.append("glows: corona %d px, citadel fire %d px" % (int(corona.sum()), int(fire.sum())))
    # watchers: their own sprites; the clean plate (bushes) behind them
    watchers = []
    for k, (x0, y0, x1, y1) in enumerate(WATCH):
        d = dC[y0:y1, x0:x1] > 80
        comps = MO.components(d, 30)
        if not comps:
            notes.append("watcher %d: not found" % k)
            continue
        ys, xs = max(comps, key=lambda c: len(c[0]))
        m = np.zeros(d.shape, bool)
        m[ys, xs] = True
        m = fill_holes(ero(dil(m, 1), 1) | m)
        ys, xs = np.nonzero(m)
        ys, xs = ys + y0, xs + x0
        cols = S[ys, xs].copy()
        top, bot = ys.min(), ys.max()
        eye = (cols[:, 0] > 170) & (cols[:, 1] < 150) & (cols[:, 2] < 100) & (ys < top + 0.6 * (bot - top))
        face = cols[(cols @ LUMW) < 40]
        shut = np.median(face, 0) if len(face) else np.array([20, 10, 16])
        hole = np.zeros((H, W), bool)
        hole[ys, xs] = True
        base[dil(hole, 1)] = C[dil(hole, 1)]
        watchers.append(dict(k=k, ys=ys, xs=xs, cols=cols, eye=eye, shut=shut.astype(np.int64), bot=int(bot),
                             hgt=int(bot - top + 1)))
        notes.append("watcher %d: %d px, %d eye px, %d px tall" % (k, len(ys), int(eye.sum()), bot - top + 1))
    # the near corners: their own layer over the clean floor
    near = np.zeros((H, W), bool)
    for (x0, y0, x1, y1) in NEAR:
        d = np.zeros((H, W), bool)
        d[y0:y1, x0:x1] = dC[y0:y1, x0:x1] > 70
        for ys, xs in MO.components(ero(dil(d, 2), 2), 200):
            near[ys, xs] = True
    near_under = C.copy()
    notes.append("near corners: %d px" % int(near.sum()))
    # loops: only the pixels that really move; the rest of each box stays the stage's own
    loops = []
    for name in LOOPS:
        p = ANIM / name / "loop.npz"
        if not p.exists():
            notes.append("loop %s: missing" % name)
            continue
        z = np.load(p)
        fr = z["frames"].astype(np.int64)
        x0, y0, x1, y1 = [int(v) for v in z["box"]]
        crop = S[y0:y1, x0:x1]
        op = fr[..., 3] > 0
        # per frame, only thick changes (a frond or a strip that really moved); the 1 px edge jitter of the redrawn
        # branches is opened away, so everything else in the box stays the stage's own pixels
        pk = []
        for k in range(len(fr)):
            ch = op[k] & (np.abs(fr[k, ..., :3] - crop).sum(2) > 90)
            th = dil(ero(ch, 1), 1) & ch
            km = np.zeros(ch.shape, bool)
            for ys, xs in MO.components(th, 20):
                km[ys, xs] = True
            pk.append(dil(km, 1) & op[k])
        # the whole frame is taken inside one solid region round everything that moved (grown 3 px, holes filled):
        # taking only the changed pixels left ghost outlines of the skull at rest (19 Nov look)
        mm = fill_holes(dil(np.stack(pk).any(0), 3))
        take = mm[None] & op
        parts = np.repeat(crop[None], len(fr), 0)
        parts[take] = fr[..., :3][take]
        loops.append(dict(name=name, box=(x0, y0, x1, y1), frames=fr, parts=parts, m=mm, fill=crop,
                          hold=HOLD, off=5 * len(loops)))
        notes.append("loop %s: %d moving px of %d in the box" % (name, int(mm.sum()), mm.size))
    from s11_compose import Clouds
    clouds = Clouds(MO, cloud, S, skyok, CLOUD_V[0], CLOUD_V[1], CLOUD_SPLIT)
    return dict(S=S, C=C, base=base, cloud=cloud, skyok=skyok, clouds=clouds, glows=glows, watchers=watchers,
                near=near, near_under=near_under, loops=loops, notes=notes, ecl=(ecx, ecy, er))


def duck_dy(k, f, w):
    """How far watcher k has sunk at frame f: down 6 px a frame, hidden 30 frames, back up 3 px a frame."""
    if k not in DUCKS:
        return 0
    t = f - DUCKS[k]
    full = w["hgt"] + 2
    down = -(-full // 6)
    up = -(-full // 3)
    if t < 0 or t >= down + 30 + up:
        return 0
    if t < down:
        return min(full, 6 * (t + 1))
    if t < down + 30:
        return full
    return max(0, full - 3 * (t - down - 30 + 1))


def frame(st, f):
    img = st["base"].copy()
    for g in st["glows"]:
        g.apply(img, f)
    st["clouds"].apply(img, f)
    for w in st["watchers"]:
        dy = duck_dy(w["k"], f, w)
        cols = w["cols"].copy()
        bl = BLINK[w["k"]]
        if (f % N) in (bl, bl + 1) or dy > 0:
            cols[w["eye"]] = w["shut"]
        ty = w["ys"] + dy
        ok = ty <= w["bot"]
        img[ty[ok], w["xs"][ok]] = cols[ok]
    for L in st["loops"]:
        x0, y0, x1, y1 = L["box"]
        k = (((f % N) + L["off"]) // L["hold"]) % len(L["frames"])
        sub = img[y0:y1, x0:x1]
        sub[L["m"]] = L["parts"][k][L["m"]]
    return img


def masks():
    st = setup()
    v = (st["S"] * 0.35).astype(np.int64)
    v[st["cloud"]] = (255, 60, 220)
    v[st["skyok"] & ~st["cloud"]] = (v[st["skyok"] & ~st["cloud"]] + np.array([0, 40, 60])).clip(0, 255)
    for g in st["glows"]:
        v[g.ys, g.xs] = (255, 200, 0)
    for w in st["watchers"]:
        v[w["ys"], w["xs"]] = (0, 220, 255)
        v[w["ys"][w["eye"]], w["xs"][w["eye"]]] = (255, 255, 255)
    v[st["near"]] = (120, 255, 120)
    for L in st["loops"]:
        x0, y0, x1, y1 = L["box"]
        sub = v[y0:y1, x0:x1]
        sub[L["m"]] = (255, 120, 40)
    LIVE.mkdir(parents=True, exist_ok=True)
    Image.fromarray(v.clip(0, 255).astype(np.uint8)).save(LIVE / "masks.png")
    Image.fromarray(st["base"].clip(0, 255).astype(np.uint8)).save(LIVE / "base.png")
    print("\n".join(st["notes"]))
    print("written", LIVE / "masks.png")


def gif(src_pattern, out, scale, crop=None):
    vf = ("crop=%d:%d:%d:%d," % crop if crop else "") + "scale=iw*%d:ih*%d:flags=neighbor" % (scale, scale)
    pal = out.with_suffix(".pal.png")
    subprocess.run([MO.FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", src_pattern, "-vf",
                    vf + ",palettegen=max_colors=256:stats_mode=full", str(pal)], check=True)
    subprocess.run([MO.FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", src_pattern, "-i", str(pal),
                    "-lavfi", vf + "[x];[x][1:v]paletteuse=dither=none", "-loop", "0", str(out)], check=True)
    pal.unlink()


def render():
    st = setup()
    fd = LIVE / "frames"
    if fd.exists():
        shutil.rmtree(fd)
    fd.mkdir(parents=True)
    count = np.zeros((H, W), np.int32)
    per_f, prev, first, keep = [], None, None, {}
    for f in range(NP):
        a = frame(st, f).clip(0, 255).astype(np.uint8)
        Image.fromarray(a).save(fd / ("f%03d.png" % f))
        if prev is None:
            first = a
        else:
            ch = (a != prev).any(2)
            count += ch
            per_f.append(int(ch.sum()))
        if f in (0, 46, 60, 200):
            keep[f] = a
        prev = a
    off = (frame(st, NP).clip(0, 255).astype(np.uint8) != first).any(2)
    glowm = np.zeros((H, W), bool)
    for g in st["glows"]:
        glowm[g.ys, g.xs] = True
    moving = count > 0
    per_s = count / (NP / float(FPS))
    rep = st["notes"] + ["preview %d frames (%.0f s) at %d fps" % (NP, NP / float(FPS), FPS),
                         "pixels that move: %.1f%% of the stage (stage 1's loop: about 5%%)" % (100 * moving.mean())]
    for name, (x0, y0, x1, y1) in (("sky y<160", (0, 0, W, 160)), ("forest y 160..366", (0, 160, W, 366)),
                                   ("floor y>=366", (0, 366, W, H))):
        rep.append("  %s: %.1f%%" % (name, 100 * moving[y0:y1, x0:x1].mean()))
    rep.append("changes a second, worst pixel outside the glows: %.1f (stage 1's limit 4); %d px over 4"
               % (per_s[~glowm].max(), int((per_s[~glowm] > 4).sum())))
    pf = np.array(per_f)
    rep.append("changed px a frame: min %d, median %d, max %d" % (pf.min(), int(np.median(pf)), pf.max()))
    rep.append("join: frame %d differs from frame 0 at %d px (%d in the sky, where the clouds drift on)"
               % (NP, int(off.sum()), int((off & (YY < SKY_Y)).sum())))
    gif(str(fd / "f%03d.png"), LIVE / "stage2-loop.gif", 1)
    gif(str(fd / "f%03d.png"), LIVE / "forest-2x.gif", 2, crop=(688, 230, 344, 140))
    for p in (LIVE / "stage2-loop.gif", LIVE / "forest-2x.gif"):
        rep.append("gif: %s (%d KB)" % (p.name, p.stat().st_size // 1024))
    import s1_takes as T
    b, fm = T.fighters()
    f0 = keep[0].copy()
    f0[fm] = b[fm]
    look = Image.new("RGB", (W, H + 10 + H // 2), (255, 255, 255))
    look.paste(Image.fromarray(f0), (0, 0))
    heat = np.zeros((H, W, 3), np.uint8) + 16
    lv = np.clip(per_s / 4.0, 0, 1)
    heat[moving] = np.stack([255 * np.ones_like(lv), 220 * (1 - lv), 60 * (1 - lv)], -1)[moving].astype(np.uint8)
    look.paste(Image.fromarray(heat).resize((W // 2, H // 2), Image.NEAREST), (0, H + 10))
    look.paste(Image.fromarray(keep[60]).resize((W // 2, H // 2), Image.NEAREST), (W // 2, H + 10))
    look.save(LIVE / "look.png")
    z = Image.new("RGB", (4 * 270, 2 * 200 + 6), (255, 255, 255))
    for j, fk in enumerate((0, 46, 60, 200)):
        for i, (x0, y0) in enumerate(((330, 270), (960, 270))):
            z.paste(Image.fromarray(keep[fk]).crop((x0, y0, x0 + 135, y0 + 100)).resize((270, 200), Image.NEAREST),
                    (j * 270, i * 206))
    z.save(LIVE / "watchers_zoom.png")
    (LIVE / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


def export():
    st = setup()
    if LAY.exists():
        shutil.rmtree(LAY)
    (LAY / "loops").mkdir(parents=True)
    (LAY / "watchers").mkdir()
    man = dict(stage="Bloodridge stage 2, the desert forest", size=[W, H], fps=FPS, loop_frames=N,
               order_back_to_front=["back_still", "glows", "clouds", "watchers", "loops", "near_corners"], layers={})

    def rgba(img, m):
        a = np.zeros(img.shape[:2] + (4,), np.uint8)
        a[..., :3] = img.clip(0, 255).astype(np.uint8)
        a[..., 3] = np.where(m, 255, 0)
        return Image.fromarray(a)
    back = st["base"].copy()
    back[st["near"]] = st["near_under"][st["near"]]
    for L in st["loops"]:
        x0, y0, x1, y1 = L["box"]
        sub = back[y0:y1, x0:x1]
        sub[L["m"]] = L["fill"][L["m"]]
    Image.fromarray(back.clip(0, 255).astype(np.uint8)).save(LAY / "back_still.png")
    man["layers"]["back_still"] = dict(file="back_still.png", note="everything that never moves: clouds, watchers and "
                                       "near corners lifted off (the clean plate under them), the space behind every "
                                       "loop filled")
    rgba(st["S"], st["near"]).save(LAY / "near_corners.png")
    man["layers"]["near_corners"] = dict(file="near_corners.png", note="drawn over the fighters' floor at the bottom "
                                         "left and right; still, their crowns sway in loops nearL and nearR")
    c = st["clouds"]
    a = np.zeros((H, W, 4), np.uint8)
    a[c.ys, c.xs, :3] = c.cols.clip(0, 255).astype(np.uint8)
    a[c.ys, c.xs, 3] = 255
    Image.fromarray(a).save(LAY / "clouds.png")
    Image.fromarray((st["skyok"] * 255).astype(np.uint8)).save(LAY / "clouds_show_mask.png")
    man["layers"]["clouds"] = dict(file="clouds.png", mask="clouds_show_mask.png", px_per_frame=list(CLOUD_V),
                                   split_row=CLOUD_SPLIT, direction="right", wrap=W,
                                   note="each cloud piece scrolls right at the first speed if its mean row is above "
                                   "split_row, else the second, wrapping at the stage width; a cloud pixel is drawn "
                                   "only where the mask is white")
    for w in st["watchers"]:
        x0, y0 = int(w["xs"].min()), int(w["ys"].min())
        hh, ww = int(w["ys"].max()) - y0 + 1, int(w["xs"].max()) - x0 + 1
        im = np.zeros((hh, ww, 4), np.uint8)
        im[w["ys"] - y0, w["xs"] - x0, :3] = w["cols"].clip(0, 255).astype(np.uint8)
        im[w["ys"] - y0, w["xs"] - x0, 3] = 255
        Image.fromarray(im).save(LAY / "watchers" / ("watcher%d.png" % w["k"]))
        shut = im.copy()
        ey = w["ys"][w["eye"]] - y0
        ex = w["xs"][w["eye"]] - x0
        shut[ey, ex, :3] = w["shut"].clip(0, 255).astype(np.uint8)
        Image.fromarray(shut).save(LAY / "watchers" / ("watcher%d_eyes_shut.png" % w["k"]))
        man["layers"]["watcher%d" % w["k"]] = dict(
            file="watchers/watcher%d.png" % w["k"], eyes_shut="watchers/watcher%d_eyes_shut.png" % w["k"],
            top_left=[x0, y0], blink_frame=BLINK[w["k"]], blink_frames=2,
            duck=dict(down_px_per_frame=6, hidden_frames=30, up_px_per_frame=3, clip_below_row=w["bot"],
                      note="slide the sprite down, never drawing below clip_below_row, eyes shut while down; the "
                      "preview ducks watcher 1 at frame 40 and watcher 2 at frame 196; in the game pick a "
                      "watcher at random every 6 to 12 s"))
    for L in st["loops"]:
        fr = L["frames"]
        strip = []
        for k in range(len(fr)):
            part = L["parts"][k]
            im = np.zeros(part.shape[:2] + (4,), np.uint8)
            im[..., :3] = part.clip(0, 255).astype(np.uint8)
            im[..., 3] = np.where(L["m"], 255, 0)
            strip.append(im)
        Image.fromarray(np.concatenate(strip, 1)).save(LAY / "loops" / ("%s.png" % L["name"]))
        man["layers"][L["name"]] = dict(file="loops/%s.png" % L["name"], top_left=list(L["box"][:2]),
                                        frame=[L["box"][2] - L["box"][0], L["box"][3] - L["box"][1]],
                                        frames=len(fr), hold=L["hold"], offset_frames=L["off"], mode="loop")
    g = {}
    for gl in st["glows"]:
        g[gl.name] = dict(ys=gl.ys, xs=gl.xs, band=gl.band, c=gl.c, top=gl.top, amount=gl.amount, every=gl.every,
                          off=gl.off)
    np.savez_compressed(LAY / "glows.npz", **{"%s__%s" % (k, f): v for k, d in g.items() for f, v in d.items()})
    man["layers"]["glows"] = dict(file="glows.npz", note="Living Worlds colour cycling as Glow.apply: light pattern "
                                  "[0,1/3,2/3,1,2/3,1/3] shifts one band every `every` frames (offset `off`); pixel = "
                                  "round(c + (top - c) * amount * pattern[(band - shift) % 6])")
    (LAY / "manifest.json").write_text(json.dumps(man, indent=1, default=lambda o: np.asarray(o).tolist()),
                                       encoding="utf-8")
    print("exported %d layers to %s" % (len(man["layers"]), LAY))


if __name__ == "__main__":
    {"masks": masks, "render": render, "export": export}[sys.argv[1]]()
