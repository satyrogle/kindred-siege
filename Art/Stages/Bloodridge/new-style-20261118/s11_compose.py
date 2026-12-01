"""Bloodridge stage 1, moving layers pass (Jacob, 18 Nov 2026: "fix it bro need more layers that can move i guess as
most of them are still static", then "go"). Round 2's loop moved 2.4% of the stage and left the floor dead still.
Every layer here moves as a whole shape, never pixel by pixel (round 1's noise hurt his eyes):
  clouds   their own layer (s11_sky.py) drifting right over the clear sky, each piece at one speed by its height
           (nearer, higher pieces faster), behind the boats, the gate and everything solid
  boats    the old glide and bob, with drawn sail loops where PixelLab made them (s11_anim.py)
  cloth    drawn loops in place: banners, tents, the tower canopy, the wall drapes, the ox (s11_anim.py)
  glows    round 2's colour cycling (doorway, lintel, cracks, the pyramid fire; the corona unless a drawn one exists)
  fires    the drawn brazier fires (fx2)
  effects  drawn GIFs from the VFX workbench in fx3/: <name>__x<X>_y<Y>__<sky|mid|front>[__bc|__cc].gif, anchored at
           the bottom centre (bc, default) or the centre (cc) of their drawn pixels; smoke, embers, the corona
  light    the fire light on the floor breathes in three held steps (down, as painted, up), in rings
  sand     thin wind streaks along the floor that grow, run right and shrink away, never over props
The preview runs 24 s (the clouds never repeat; everything else repeats every 8 s).
python s11_compose.py render ['{cfg}']  -> cycle9/ (frames, stage1-loop.mp4, audit.txt, look.png)
python s11_compose.py export ['{cfg}']  -> layers4/ (every layer as its own file, manifest.json for Codex)"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
PX = HERE / "pixel"
SKY = HERE / "sky2" / "sky_layers.npz"
ANIM = HERE / "anim"
FX2, FX3, LAY3 = HERE / "fx2", HERE / "fx3", HERE / "layers3"
FX3.mkdir(exist_ok=True)
W, H, N, FPS = 1376, 768, 96, 12
Y0 = 296
LUMW = np.array([0.30, 0.59, 0.11])
YY, XX = np.mgrid[0:H, 0:W]
DEF = dict(np=288, out="cycle9", cloud_v=[1 / 6.0, 1 / 12.0], cloud_split=50, cloud_over_disc=True, drop=[],
           pools=[[12, 500, 90, 26], [1362, 500, 90, 26], [446, 316, 46, 10], [917, 330, 46, 10], [700, 300, 60, 8]],
           pool_amt=[0.30, 0.20, 0.10], warm=[255, 176, 96], sand_n=16, sand_seed=717, glide=[4, 3, 3],
           banners_held=True)
FXPAT = re.compile(r"^(?P<name>[A-Za-z0-9_]+)__x(?P<x>\d+)_y(?P<y>\d+)__(?P<slot>sky|mid|front)"
                   r"(?:__(?P<anchor>bc|cc))?\.gif$")


def cfg_from(argv):
    c = dict(DEF)
    if argv:
        c.update(json.loads(argv[0]))
    return c


def dil(m, n=1):
    for _ in range(n):
        m = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)
    return m


def row_fill(src, hole):
    out = src.copy()
    idx = np.arange(W)
    for y in np.unique(np.nonzero(hole)[0]):
        ok = ~hole[y]
        if not ok.any():
            continue
        lft = np.maximum.accumulate(np.where(ok, idx, -1))
        rgt = np.minimum.accumulate(np.where(ok, idx, W)[::-1])[::-1]
        use_l = (lft >= 0) & ((idx - lft <= rgt - idx) | (rgt >= W))
        near = np.where(use_l, lft, np.clip(rgt, 0, W - 1))
        out[y, hole[y]] = src[y, near[hole[y]]]
    return out


def place(mask_small, box):
    m = np.zeros((H, W), bool)
    x0, y0 = box[0], box[1]
    h, w = mask_small.shape
    ys, xs = np.nonzero(mask_small)
    ty, tx = ys + y0, xs + x0
    ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
    m[ty[ok], tx[ok]] = True
    return m


def paste(img, fr, x0, y0):
    ys, xs = np.nonzero(fr[..., 3] > 127)
    ty, tx = ys + y0, xs + x0
    ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
    img[ty[ok], tx[ok]] = fr[ys[ok], xs[ok], :3]


def loop_index(L, f):
    n = len(L["frames"])
    seq = list(range(n)) + (list(range(n - 2, 0, -1)) if L["mode"] == "pingpong" and n > 2 else [])
    return seq[((f % N) // L["hold"]) % len(seq)], len(seq) * L["hold"]


def load_fx3():
    out = []
    for p in sorted(FX3.glob("*.gif")):
        m = FXPAT.match(p.name)
        if not m:
            print("  fx3 skipped (name not in the pattern):", p.name)
            continue
        im = Image.open(p)
        frames, durs = [], []
        for fr in ImageSequence.Iterator(im):
            frames.append(np.asarray(fr.convert("RGBA")).copy())
            durs.append(fr.info.get("duration", 83) or 83)
        anyop = np.zeros(frames[0].shape[:2], bool)
        for fr in frames:
            anyop |= fr[..., 3] > 127
        if not anyop.any():
            continue
        ys, xs = np.nonzero(anyop)
        allc = np.concatenate([fr[fr[..., 3] > 127, :3] for fr in frames]).astype(np.int64)
        lit = allc[allc.max(1) >= 45]
        if len(lit):                                   # no black outlines: they take the effect's own darkest colour
            dark = lit[np.argmin(lit @ LUMW)]
            for fr in frames:
                blk = (fr[..., 3] > 127) & (fr[..., :3].max(2) < 45)
                fr[blk, :3] = dark
        x, y = int(m["x"]), int(m["y"])
        cx = (int(xs.min()) + int(xs.max())) // 2
        cy = int(ys.max()) if (m["anchor"] or "bc") == "bc" else (int(ys.min()) + int(ys.max())) // 2
        n = len(frames)
        r = max(1, int(round(8000.0 / (n * float(np.mean(durs))))))
        out.append(dict(name=m["name"], slot=m["slot"], frames=frames, ox=x - cx, oy=y - cy, n=n, r=r, path=p))
        print("  fx3 %s: %d frames, plays %d times in 8 s, at (%d, %d) %s %s" % (m["name"], n, r, x, y, m["slot"],
                                                                               m["anchor"] or "bc"))
    return out


def draw_fx3(img, e, f):
    k = ((f % N) * e["n"] * e["r"] // N) % e["n"]
    paste(img, e["frames"][k], e["ox"], e["oy"])


class Clouds:
    def __init__(self, M, cloud, cols, skyok, vt, vl, split):
        pieces = M.components(cloud, 1)
        ys, xs, v = [], [], []
        for py, px in pieces:
            ys.append(py)
            xs.append(px)
            v.append(np.full(len(py), vt if py.mean() < split else vl))
        self.n = len(pieces)
        self.ys, self.xs, self.v = np.concatenate(ys), np.concatenate(xs), np.concatenate(v)
        self.cols = cols[self.ys, self.xs]
        self.skyok = skyok

    def apply(self, img, f):
        dx = np.floor(f * self.v + 1e-9).astype(int)
        xn = (self.xs + dx) % W
        ok = self.skyok[self.ys, xn]
        img[self.ys[ok], xn[ok]] = self.cols[ok]
        return img


class Pools:
    """Fire light on the floor: each pool steps between darker, as painted and brighter (held 3 frames), in rings."""
    SEQ = [2, 1, 2, 2, 1, 0, 1, 2]
    HOLD = 3

    def __init__(self, floor, pools, amt, warm):
        self.warm = np.array(warm, float)
        self.p = []
        for k, (cx, cy, rx, ry) in enumerate(pools):
            d = np.sqrt(((XX - cx) / float(rx)) ** 2 + ((YY - cy) / float(ry)) ** 2)
            ys, xs = np.nonzero(floor & (d < 1.0))
            if len(ys):
                ring = np.minimum(2, np.floor(d[ys, xs] * 3).astype(int))
                self.p.append((ys, xs, np.array(amt)[ring][:, None], k * 5))

    def apply(self, img, f):
        for ys, xs, a, o in self.p:
            L = self.SEQ[(((f % N) + o) // self.HOLD) % len(self.SEQ)]
            if L == 1:
                continue
            c = img[ys, xs].astype(float)
            v = c + (self.warm - c) * a if L == 2 else c * (1 - 0.5 * a)
            img[ys, xs] = np.round(v).astype(np.int32)
        return img


class Sand:
    """Wind streaks: each grows from a point, runs right (faster and longer nearer the camera) and shrinks away, so it
    never pops; a lighter head, a fainter body; a second short row near the camera; never over props."""

    def __init__(self, base, floor, n, seed):
        rng = np.random.default_rng(seed)
        fl = base[floor].astype(np.float64)
        lum = fl @ LUMW
        self.light = fl[np.argsort(lum)[int(len(lum) * 0.95)]]
        self.floor = floor
        self.s = []
        for _ in range(n):
            y = int(rng.uniform(312, H - 14))
            t = (y - Y0) / float(H - Y0)
            ln = int(round(6 + 18 * t))
            v = 1 + int(round(2 * t))
            P = [48, 96][int(rng.integers(0, 2))]
            x0 = int(rng.uniform(-60, W - v * P * 0.6))
            self.s.append((y, ln, v, P, x0, int(rng.integers(0, P)), t))

    def apply(self, img, f):
        for (y, ln, v, P, x0, o, t) in self.s:
            k = ((f % N) + o) % P
            L = int(round(ln * min(1.0, (k + 1) / 4.0, (P - k) / 4.0)))
            head = x0 + v * k
            rows = [(y, L, 0)] + ([(y + 1, L // 2, 2)] if t > 0.55 else [])
            for yy, LL, back in rows:
                for j in range(LL):
                    x = head - j - back
                    if 0 <= x < W and 0 <= yy < H and self.floor[yy, x]:
                        c = img[yy, x].astype(np.float64)
                        a = 0.55 if (j < 2 and back == 0) else 0.32
                        img[yy, x] = np.round(c + (self.light - c) * a).astype(np.int32)
        return img


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def setup(cfg):
    v7 = np.asarray(Image.open(PX / "stage1_px_v7.png").convert("RGB")).astype(np.int32)
    base0 = v7.copy()
    sky = np.load(SKY) if SKY.exists() else None
    if sky is not None:
        cloud = sky["cloud"]
        base0[cloud] = sky["clear"].astype(np.int32)[cloud]
    import s1_run as RUN
    RUN.M.fixed_still = lambda: (base0.copy(), ["v8 base: clouds lifted off"])
    import s2_cycle as C2
    import s1_params as Q
    plain = C2.Glow
    import s3_fix as F
    import s6_fx as S6
    C2.Glow = plain
    M, S = C2.M, C2.S
    notes = []
    # the drawn brazier fires replace the painted flames under them (as s8)
    S6.FX = FX2
    fires = S6.load_fx()
    hot = ((C2.R > 200) & (C2.G > 90) & (C2.B < 110) & (C2.R > C2.G + 40)) | ((C2.LUM > 200) & (C2.R > C2.B + 40))
    base = S.copy()
    replaced = []
    for e in fires:
        for (x0, y0, x1, y1) in Q.FLAMES:
            if x0 <= e["x"] < x1 and y0 <= e["y"] <= y1 + 6:
                replaced.append((x0, y0, x1, y1))
                mm = np.zeros((H, W), bool)
                mm[y0:y1, x0:x1] = hot[y0:y1, x0:x1]
                for y in np.unique(np.nonzero(mm)[0]):
                    cool = [x for x in range(x0, x1) if not mm[y, x]]
                    for x in np.nonzero(mm[y])[0]:
                        if cool:
                            base[y, x] = S[y, min(cool, key=lambda c: abs(c - x))]
    Q.FLAMES = [bx for bx in Q.FLAMES if bx not in replaced]
    S[:] = base
    # loops made by s11_anim.py
    loops = {}
    if (ANIM / "boxes.json").exists():
        for name in json.loads((ANIM / "boxes.json").read_text(encoding="utf-8")):
            p = ANIM / name / "loop.npz"
            if name not in cfg["drop"] and p.exists():
                z = np.load(p)
                loops[name] = dict(name=name, frames=z["frames"], box=[int(v) for v in z["box"]], hold=int(z["hold"]),
                                   mode=str(z["mode"]))
    notes.append("drawn loops: %s" % (", ".join(sorted(loops)) or "none"))
    # the stars find the boats in the still to stay clear of them, so they are built before the boats are lifted out
    stars = F.StarsSolid()
    # boats: masks from the still while the boats are still in it
    bv = RUN.BoatsV2(Q)
    holes = np.zeros((H, W), bool)
    boats = []
    for i, m in enumerate(bv.masks):
        holes |= dil(m, 1)
        L = loops.get("boat%d" % (i + 1))
        if L is not None:
            holes |= place(dil((L["frames"][..., 3] > 0).any(0), 1), L["box"])
            boats.append(("loop", L))
        else:
            ys, xs = np.nonzero(m)
            boats.append(("still", (ys, xs, S[ys, xs].copy())))
    ents = [L for n, L in loops.items() if not n.startswith("boat")]
    ents.sort(key=lambda L: L["box"][3])
    for L in ents:
        holes |= place(dil((L["frames"][..., 3] > 0).any(0), 1), L["box"])
    S[:] = row_fill(S.copy(), holes)
    # banners not covered by a drawn loop keep round 2's held sway
    Q.BANNERS = [b for b in Q.BANNERS if not any(overlap(b, L["box"]) for L in loops.values())]
    banners = C2.BannersHeld() if (cfg["banners_held"] and Q.BANNERS) else None
    fx3 = load_fx3()
    glows = C2.glows()
    if any(e["name"].startswith("corona") for e in fx3):
        # the painted rays (the band cycled glow's mask, grown by 1) are wiped to the sky beside them, so only the
        # drawn corona moves there; the disc itself is never a source or a target of the fill
        cor = [g for g in glows if g.name == "corona"]
        glows = [g for g in glows if g.name != "corona"]
        if cor:
            r = np.hypot(XX - Q.ECL_C[0], YY - Q.ECL_C[1])
            disc = r <= Q.ECL_R0 + 1
            wipe = np.zeros((H, W), bool)
            wipe[cor[0].ys, cor[0].xs] = True
            wipe = dil(wipe, 1) & ~disc & (r <= Q.ECL_R1 + 4)
            filled = row_fill(S.copy(), wipe | disc)
            S[wipe] = filled[wipe]
            notes.append("corona: drawn; %d painted ray px wiped (the band cycled one is off)" % int(wipe.sum()))
    for g in glows:                                     # glows never light a pixel a drawn loop has left
        keep = ~holes[g.ys, g.xs]
        g.ys, g.xs, g.c, g.band = g.ys[keep], g.xs[keep], g.c[keep], g.band[keep]
        if np.ndim(g.amount) > 0:
            g.amount = g.amount[keep]
    clouds = None
    if sky is not None:
        skyok = sky["skyok"].copy()
        if not cfg["cloud_over_disc"]:
            skyok &= ~(np.hypot(XX - Q.ECL_C[0], YY - Q.ECL_C[1]) <= Q.ECL_R0 + 1)
        clouds = Clouds(M, sky["cloud"], v7, skyok, cfg["cloud_v"][0], cfg["cloud_v"][1], cfg["cloud_split"])
        notes.append("clouds: %d pieces, %d px, %.2f / %.2f px a frame above / below row %d"
                     % (clouds.n, len(clouds.ys), cfg["cloud_v"][0], cfg["cloud_v"][1], cfg["cloud_split"]))
    props = np.asarray(Image.open(LAY3 / "props.png").convert("RGBA"))[..., 3] > 0
    floor = (YY >= Y0) & ~props & ~holes
    pools = Pools(floor, cfg["pools"], cfg["pool_amt"], cfg["warm"])
    sand = Sand(S, floor, cfg["sand_n"], cfg["sand_seed"])

    def draw_fire(img, e, f):
        t = int(round((f % N) * 1000.0 / FPS)) % e["total"]
        k = int(np.searchsorted(e["ends"], t, side="right"))
        fr = e["frames"][min(k, len(e["frames"]) - 1)]
        h, w = fr.shape[:2]
        paste(img, fr, e["x"] - w // 2, e["y"] - h)

    def frame(f):
        img = S.copy()
        for g in glows:
            g.apply(img, f)
        r = stars.apply(img, f)
        img = img if r is None else r
        for e in fx3:
            if e["slot"] == "sky":
                draw_fx3(img, e, f)
        if clouds is not None:
            clouds.apply(img, f)
        for i, (kind, d) in enumerate(boats):
            a = cfg["glide"][i] if i < len(cfg["glide"]) else 3
            o = [0, 32, 64][i % 3]
            u = ((f + o) % N) / float(N)
            tri = 1 - abs(2 * u - 1)
            dx = int(np.floor(tri * 2 * a + 0.5)) - a
            dy = 0 if ((f + o) // 24) % 2 == 0 else -1
            if kind == "still":
                ys, xs, cols = d
                ty, tx = ys + dy, xs + dx
                ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
                img[ty[ok], tx[ok]] = cols[ok]
            else:
                k, _ = loop_index(d, f)
                paste(img, d["frames"][k], d["box"][0] + dx, d["box"][1] + dy)
        pools.apply(img, f)
        sand.apply(img, f)
        if banners is not None:
            r = banners.apply(img, f)
            img = img if r is None else r
        for e in fx3:
            if e["slot"] == "mid":
                draw_fx3(img, e, f)
        for L in ents:
            k, _ = loop_index(L, f)
            paste(img, L["frames"][k], L["box"][0], L["box"][1])
        for e in fires:
            draw_fire(img, e, f)
        for e in fx3:
            if e["slot"] == "front":
                draw_fx3(img, e, f)
        return img

    return dict(frame=frame, S=S, v7=v7, sky=sky, clouds=clouds, boats=boats, ents=ents, loops=loops, fires=fires,
                fx3=fx3, glows=glows, pools=pools, sand=sand, notes=notes, M=M, Q=Q, holes=holes, floor=floor)


def render(cfg):
    st = setup(cfg)
    M = st["M"]
    out = HERE / cfg["out"]
    fd = out / "frames"
    if fd.exists():
        shutil.rmtree(fd)
    fd.mkdir(parents=True)
    NP = int(cfg["np"])
    count = np.zeros((H, W), np.int32)
    per_f = []
    seen = np.zeros(1 << 24, bool)
    first = prev = None
    keep = {}
    for f in range(NP):
        a = st["frame"](f).clip(0, 255).astype(np.uint8)
        Image.fromarray(a).save(fd / ("f%03d.png" % f))
        k = (a[..., 0].astype(np.int64) << 16) | (a[..., 1].astype(np.int64) << 8) | a[..., 2]
        seen[k.ravel()] = True
        if prev is None:
            first = a
        else:
            ch = (a != prev).any(2)
            count += ch
            per_f.append(int(ch.sum()))
        if f in (0, 12, 48, 96, 144):
            keep[f] = a
        prev = a
    ch = (first != prev).any(2)
    count += ch
    per_f.append(int(ch.sum()))
    end = st["frame"](NP).clip(0, 255).astype(np.uint8)
    off = (end != first).any(2)
    still_cols = len(np.unique(st["v7"].reshape(-1, 3), axis=0))
    # effects: where the fires, the drawn effects and the band cycled flames draw
    fxm = np.zeros((H, W), bool)
    for e in st["fires"]:
        for fr in e["frames"]:
            h, w = fr.shape[:2]
            fxm |= place(fr[..., 3] > 127, [e["x"] - w // 2, e["y"] - h])
    for e in st["fx3"]:
        for fr in e["frames"]:
            fxm |= place(fr[..., 3] > 127, [e["ox"], e["oy"]])
    for g in st["glows"]:
        if g.name == "flame":
            fxm[g.ys, g.xs] = True
    moving = count > 0
    per_s = count / (NP / float(FPS))
    rep = ["preview: %d frames (%.0f s); %s" % (NP, NP / float(FPS), "; ".join(st["notes"])),
           "pixels that move: %.1f%% of the stage (round 2: 2.4%%; Living Worlds' Mirror Pond: 4.9%%)"
           % (100 * moving.mean())]
    for name, (x0, y0, x1, y1) in (("sky y<110", (0, 0, W, 110)), ("land y 110..296", (0, 110, W, 296)),
                                   ("gate", (540, 60, 860, 300)), ("floor y>=296", (0, 296, W, H))):
        rep.append("  %s: %.1f%%" % (name, 100 * moving[y0:y1, x0:x1].mean()))
    rep.append("changes a second, worst pixel outside fires and effects: %.1f (limit 4); %d px over 4"
               % (per_s[~fxm].max(), int((per_s[~fxm] > 4).sum())))
    pf = np.array(per_f)
    rep.append("changed px a frame: min %d, median %d, max %d (round 2: 184, 2178, 9531)"
               % (pf.min(), int(np.median(pf)), pf.max()))
    rep.append("join: frame %d differs from frame 0 at %d px, %d of them in the sky above row 110 (the clouds drift on)"
               % (NP, int(off.sum()), int((off & (YY < 110)).sum())))
    for L in list(st["ents"]) + [d for k, d in st["boats"] if k == "loop"]:
        _, cyc = loop_index(L, 0)
        if N % cyc:
            rep.append("  WARNING: %s loops every %d frames, which does not divide %d" % (L["name"], cyc, N))
    rep.append("colours across the loop: %d (still %d)" % (int(seen.sum()), still_cols))
    mp4 = out / "stage1-loop.mp4"
    subprocess.run([M.FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fd / "f%03d.png"),
                    "-vf", "scale=%d:%d:flags=neighbor" % (2 * W, 2 * H), "-c:v", "libx264", "-crf", "1", "-tune",
                    "animation", "-x264-params", "no-deblock=1", "-pix_fmt", "yuv444p", str(mp4)], check=True)
    rep.append("mp4: %s (%d KB)" % (mp4, mp4.stat().st_size // 1024))
    # look: frame 0 with the test fight's fighters; motion map + frame 48; 2x zooms at frames 0 and 12
    import s1_takes as T
    b, fm = T.fighters()
    f0 = keep[0].copy()
    f0[fm] = b[fm]
    heat = np.zeros((H, W, 3), np.uint8) + 16
    lv = np.clip(per_s / 4.0, 0, 1)
    heat[moving] = np.stack([255 * np.ones_like(lv), 220 * (1 - lv), 60 * (1 - lv)], -1)[moving].astype(np.uint8)
    heat[(per_s > 4) & ~fxm] = (255, 0, 255)
    zooms = [(0, 120, 344, 320), (1032, 30, 1376, 230), (520, 300, 864, 500)]
    look = Image.new("RGB", (W, H + 10 + H // 2 + 10 + 3 * 410), (255, 255, 255))
    look.paste(Image.fromarray(f0), (0, 0))
    look.paste(Image.fromarray(heat).resize((W // 2, H // 2), Image.NEAREST), (0, H + 10))
    look.paste(Image.fromarray(keep.get(48, keep[0])).resize((W // 2, H // 2), Image.NEAREST), (W // 2, H + 10))
    y = H + 10 + H // 2 + 10
    for (x0, y0, x1, y1) in zooms:
        for j, fk in enumerate((0, 12)):
            im = Image.fromarray(keep[fk]).crop((x0, y0, x1, y1)).resize((2 * (x1 - x0), 2 * (y1 - y0)), Image.NEAREST)
            look.paste(im, (j * (W // 2), y))
        y += 410
    look.save(out / "look.png")
    (out / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


def export(cfg):
    st = setup(cfg)
    L4 = HERE / "layers4"
    if L4.exists():
        shutil.rmtree(L4)
    (L4 / "loops").mkdir(parents=True)
    (L4 / "fx").mkdir()
    man = dict(stage="Bloodridge stage 1, Tribute Gate", size=[W, H], fps=FPS, loop_frames=N,
               order_back_to_front=["back_still", "glows", "stars", "fx slot sky", "clouds", "boats", "light_pools",
                                    "sand", "banners_held", "fx slot mid", "loops", "fires", "fx slot front"],
               layers={})
    Image.fromarray(st["S"].clip(0, 255).astype(np.uint8)).save(L4 / "back_still.png")
    man["layers"]["back_still"] = dict(file="back_still.png", note="everything that never moves; clouds lifted off, "
                                       "painted flames cleared, the space behind every drawn loop filled")
    if st["clouds"] is not None:
        c = st["clouds"]
        a = np.zeros((H, W, 4), np.uint8)
        a[c.ys, c.xs, :3] = c.cols.clip(0, 255).astype(np.uint8)
        a[c.ys, c.xs, 3] = 255
        fast = np.zeros((H, W, 4), np.uint8)
        fm = c.v == c.v.max()
        fast[c.ys[fm], c.xs[fm]] = a[c.ys[fm], c.xs[fm]]
        slow = a.copy()
        slow[c.ys[fm], c.xs[fm]] = 0
        Image.fromarray(fast).save(L4 / "clouds_fast.png")
        Image.fromarray(slow).save(L4 / "clouds_slow.png")
        Image.fromarray((st["sky"]["skyok"] * 255).astype(np.uint8)).save(L4 / "clouds_show_mask.png")
        man["layers"]["clouds"] = dict(files=["clouds_fast.png", "clouds_slow.png"], mask="clouds_show_mask.png",
                                       px_per_frame=[float(c.v.max()), float(c.v.min())], direction="right",
                                       wrap=W, note="scroll each layer right at its speed, wrapping at the stage "
                                       "width; draw a cloud pixel only where the mask is white")
    for kind, d in st["boats"]:
        pass
    for i, (kind, d) in enumerate(st["boats"]):
        name = "boat%d" % (i + 1)
        if kind == "loop":
            fr = d["frames"]
            Image.fromarray(np.concatenate(list(fr), 1)).save(L4 / "loops" / ("%s.png" % name))
            man["layers"][name] = dict(file="loops/%s.png" % name, top_left=d["box"][:2], frame=[fr.shape[2],
                                       fr.shape[1]], frames=len(fr), hold=d["hold"], mode=d["mode"])
        else:
            ys, xs, cols = d
            x0, y0 = int(xs.min()), int(ys.min())
            a = np.zeros((int(ys.max()) - y0 + 1, int(xs.max()) - x0 + 1, 4), np.uint8)
            a[ys - y0, xs - x0, :3] = cols.clip(0, 255).astype(np.uint8)
            a[ys - y0, xs - x0, 3] = 255
            Image.fromarray(a).save(L4 / "loops" / ("%s.png" % name))
            man["layers"][name] = dict(file="loops/%s.png" % name, top_left=[x0, y0], frames=1)
        man["layers"][name]["glide"] = dict(amp_px=cfg["glide"][i], phase_frames=[0, 32, 64][i],
                                            note="triangle glide over 96 frames, dx = floor(tri*2*amp+0.5)-amp; "
                                            "bob 1 px up every other 24 frames")
    for L in st["ents"]:
        fr = L["frames"]
        Image.fromarray(np.concatenate(list(fr), 1)).save(L4 / "loops" / ("%s.png" % L["name"]))
        man["layers"][L["name"]] = dict(file="loops/%s.png" % L["name"], top_left=L["box"][:2],
                                        frame=[fr.shape[2], fr.shape[1]], frames=len(fr), hold=L["hold"],
                                        mode=L["mode"])
    for e in st["fires"]:
        h, w = e["frames"][0].shape[:2]
        shutil.copy(FX2 / [p.name for p in FX2.glob("%s__*.gif" % e["name"])][0], L4 / "fx")
        man["layers"]["fire_" + e["name"]] = dict(file="fx/" + [p.name for p in FX2.glob("%s__*.gif" % e["name"])][0],
                                                  top_left=[e["x"] - w // 2, e["y"] - h], slot="fires")
    for e in st["fx3"]:
        shutil.copy(e["path"], L4 / "fx")
        man["layers"]["fx_" + e["name"]] = dict(file="fx/" + e["path"].name, top_left=[e["ox"], e["oy"]],
                                                slot=e["slot"], plays_per_8s=e["r"])
    man["layers"]["light_pools"] = dict(pools_cx_cy_rx_ry=cfg["pools"], ring_amounts=cfg["pool_amt"], warm=cfg["warm"],
                                        steps=Pools.SEQ, hold_frames=Pools.HOLD, offset_frames_each=5,
                                        note="2 = blend toward warm by the ring amount, 0 = darken by half of it, "
                                        "1 = as painted")
    man["layers"]["sand"] = dict(streaks=[dict(y=s[0], length=s[1], px_per_frame=s[2], period=s[3], x0=s[4],
                                               offset=s[5]) for s in st["sand"].s], light=st["sand"].light.tolist(),
                                 note="head 2 px blended 55% toward light, body 32%; length grows over 4 frames and "
                                 "shrinks over the last 4")
    g = {}
    for k, gl in enumerate(st["glows"]):
        g["%02d_%s" % (k, gl.name)] = dict(ys=gl.ys, xs=gl.xs, band=gl.band, c=gl.c, top=gl.top,
                                           amount=np.broadcast_to(gl.amount, gl.ys.shape), every=gl.every, off=gl.off)
    np.savez_compressed(L4 / "glows.npz", **{"%s__%s" % (k, f): v for k, d in g.items() for f, v in d.items()})
    man["layers"]["glows"] = dict(file="glows.npz", note="Living Worlds colour cycling as in s2_cycle.Glow: light "
                                  "pattern [0,1/3,2/3,1,2/3,1/3] shifts one band every `every` frames (offset `off`); "
                                  "pixel = round(c + (top - c) * amount * pattern[(band - shift) % 6])")
    (L4 / "manifest.json").write_text(json.dumps(man, indent=1, default=lambda o: o.tolist()), encoding="utf-8")
    print("exported %d layers to %s" % (len(man["layers"]), L4))


if __name__ == "__main__":
    {"render": render, "export": export}[sys.argv[1]](cfg_from(sys.argv[2:]))
