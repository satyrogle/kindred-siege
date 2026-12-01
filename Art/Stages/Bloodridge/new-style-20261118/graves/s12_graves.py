"""Bloodridge stage 1: the roots go, the buried dead come up. Jacob, 18 Nov 2026: "i just don't like the roots ... where
is the hazard coming from? ... the dead people come from the ground and start attacking", then "yes go build it i like
this" to Claude's call: Bloodridge is a burial court of the bandaged dead, so the floor is sand over sealed grave lids;
the relic lands, the buried dead burst up through the sand in a line from it and grab their men; for 5 s open graves
stay with bandaged arms still holding on (the locked effects: theirs can't step out of their duel, ours take less
damage); bodies really climbing out, never skulls and a dark stain (the 17 Nov version he hated).
python s12_graves.py noroots          -> pixel/stage1_px_v8a.png (v7 with the roots taken back to the floor under them)
python s12_graves.py paint            -> graves/take_1.png, take_2.png (GPT: grave lids in the floor, no roots)
python s12_graves.py tiles <n>        -> graves/tiles_in/lids_f<c>.png (3 floor tiles at 2x for PixelLab)
python s12_graves.py build            -> pixel/stage1_px_v8.png, graves/v8_fight.png, graves/floor_cmp.png
python s12_graves.py ref              -> graves/dead_ref.png (a Bloodridge fighter from the test fight: the dead's style)
python s12_graves.py attack ['{cfg}'] -> graves/attack/ (frames, attack.mp4, look.png)
The dead's frames come from PixelLab into graves/dead/f0.png .. f<n>.png (f0 = the still the loop starts from); the
sand burst is a VFX workbench GIF at graves/burst.gif."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s1_motion as MO

OUT = HERE / "graves"
OUT.mkdir(exist_ok=True)
PX, LAY3 = HERE / "pixel", HERE / "layers3"
W, H, Y0, FPS = 1376, 768, 296, 12
TY0, TX, TS = 256, [0, 432, 864], 512
LUMW = np.array([0.30, 0.59, 0.11])
YY, XX = np.mgrid[0:H, 0:W]
FFMPEG = MO.FFMPEG
VIOLET = np.array([150.0, 70.0, 225.0])
DEF = dict(relic=[935, 630], rx=190, ry=100, bg="cycle10/frames", t_land=12, t_crack=16, crack_frames=6, t_burst=20,
           burst_gap=2, rise=5, hold_s=5.0, sink=5, close=4, tail=12, hold=2, team_x=760, seed=717)

COMMON = """You are the lead pixel artist on a dark fantasy pixel art game. You edit finished battle stage backgrounds.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the stage as it is now; the black bands at the top and bottom are not part of it, leave them plain black. Keep EVERYTHING in image 1 exactly as it is, the same places, shapes, sizes, colours and pixel style: the sky, the gate, the wall, the drag ruts, the sun disc in the road, the drifts and ripples of sand, the long shadows, the light pools, the broken pylon block, the near braziers, the blocks and jars at the bottom corners and the tribute heap. Change only this:

The floor is the burial court of a desert tribe that wraps its dead in bandages. Turn the stone slabs of the road into sealed stone grave lids: each slab a flat lid set into the ground with a carved border and a sealed seam, worn smooth and half covered by drifting sand. Add a few more sealed grave lids of the same kind lying flat in the sand in loose rows across the open floor, in the same perspective as the road, smaller toward the back. They stay low and quiet, close in colour and value to the sand around them, with no bright edges. Nothing rises above the ground: no roots, no bones, no skulls, no tombstones. Nothing else changes."""
TAIL = """

Crisp pixel art in a late 16 bit console style, the same pixel size as image 1, hard pixel edges, no lines or outlines, no lettering, no people.

When the image is saved, reply with only its full file path."""


def cfg_from(argv):
    c = dict(DEF)
    if argv:
        c.update(json.loads(argv[0]))
    return c


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.int64)


def noroots():
    v7 = load(PX / "stage1_px_v7.png")
    base = np.asarray(Image.open(LAY3 / "floor_base.png").convert("RGBA")).astype(np.int64)
    roots = np.asarray(Image.open(LAY3 / "roots.png").convert("RGBA"))[..., 3] > 0
    out = v7.copy()
    out[roots] = base[roots, :3]
    Image.fromarray(out.astype(np.uint8)).save(PX / "stage1_px_v8a.png")
    print("roots taken out: %d px" % int(roots.sum()))


def paint():
    T.OUT = OUT
    src = PX / "stage1_px_v8a.png"
    st = Image.open(src).convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    g.save(OUT / "guide.png")
    Image.open(src).convert("RGB").save(OUT / "style_camp.png")
    T.IDEAS = {1: ("LIDS A", ""), 2: ("LIDS B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(COMMON + TAIL, encoding="utf-8")
    T.paint()
    for n in T.IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            T.crop(n)
            print("take %d written" % n)


def tiles(n):
    still = load(PX / "stage1_px_v8a.png")
    take = load(OUT / ("take_%d.png" % n))
    comp = still.copy()
    comp[Y0:] = take[Y0:]
    big = Image.fromarray(comp.astype(np.uint8)).resize((W * 2, H * 2), Image.LANCZOS)
    (OUT / "tiles_in").mkdir(exist_ok=True)
    (OUT / "tiles_out").mkdir(exist_ok=True)
    for c, x in enumerate(TX):
        big.crop((2 * x, 2 * TY0, 2 * (x + TS), 2 * (TY0 + TS))).save(OUT / "tiles_in" / ("lids_f%d.png" % c))
    (OUT / "take_used.txt").write_text(str(n), encoding="utf-8")
    print("tiles written from take %d" % n)


def build():
    import s10_twice as S10
    import s9_layers as S9
    S10.OUT = OUT
    v8a = load(PX / "stage1_px_v8a.png")
    v3 = load(PX / "stage1_px_v3.png")
    floor = S10.stitched("lids", v8a).astype(np.int64)
    S9.S8.PROP_BOXES = S10.PROP_BOXES
    props = S9.props_mask(v3)
    v8 = floor.copy()
    v8[props] = v3[props]
    Image.fromarray(v8.clip(0, 255).astype(np.uint8)).save(PX / "stage1_px_v8.png")
    b, m = T.fighters()
    f = v8.copy()
    f[m] = b[m]
    Image.fromarray(f.clip(0, 255).astype(np.uint8)).save(OUT / "v8_fight.png")
    a = Image.fromarray(v8a.astype(np.uint8)).crop((0, 280, W, H))
    c = Image.fromarray(v8.clip(0, 255).astype(np.uint8)).crop((0, 280, W, H))
    sh = Image.new("RGB", (W, 2 * (H - 280) + 8), (255, 255, 255))
    sh.paste(a, (0, 0))
    sh.paste(c, (0, H - 280 + 8))
    sh.save(OUT / "floor_cmp.png")
    fl = (YY >= Y0) & ~props
    print("floor vs no roots floor: mean colour difference %.1f" % float(np.abs(v8 - v8a).sum(2)[fl].mean()))


def ref():
    b, m = T.fighters()
    cs = MO.components(m, 400)
    best = min(cs, key=lambda c: abs(c[1].mean() - 838) + abs(c[0].max() - 420))
    ys, xs = best
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    a = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    a[ys - y0, xs - x0, :3] = b[ys, xs].clip(0, 255).astype(np.uint8)
    a[ys - y0, xs - x0, 3] = 255
    Image.fromarray(a).save(OUT / "dead_ref.png")
    print("ref %dx%d from x %d..%d y %d..%d" % (x1 - x0, y1 - y0, x0, x1, y0, y1))


# ------------------------------------------------------------------ the attack
def snap(cols, pal):
    out = np.empty((len(cols), 3), np.int64)
    pal = pal.astype(np.float64)
    for i in range(0, len(cols), 4096):
        c = cols[i:i + 4096].astype(np.float64)
        out[i:i + 4096] = pal[np.argmin(((c[:, None, :] - pal[None, :, :]) ** 2).sum(2), 1)].astype(np.int64)
    return out


def dead_frames():
    """The dead's loop: PixelLab's frames after f0, cut out, snapped to f0's own colours, cropped to all frames' box."""
    d = OUT / "dead"
    files = sorted(d.glob("f*.png"), key=lambda p: int(p.stem[1:]))
    f0 = np.asarray(Image.open(files[0]).convert("RGBA")).astype(np.int64)
    pal = np.unique(f0[f0[..., 3] > 127, :3], axis=0)
    frs = []
    for p in files[1:] if len(files) > 1 else files:
        a = np.asarray(Image.open(p).convert("RGBA").resize((f0.shape[1], f0.shape[0]), Image.NEAREST)).astype(np.int64)
        op = a[..., 3] > 127
        fr = np.zeros(a.shape, np.int64)
        if op.any():
            fr[op, :3] = snap(a[op, :3], pal)
        fr[op, 3] = 255
        frs.append(fr)
    frs = np.stack(frs)
    anyop = (frs[..., 3] > 0).any(0)
    ys, xs = np.nonzero(anyop)
    return frs[:, ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def burst_frames():
    p = OUT / "burst.gif"
    if not p.exists():
        return []
    frs = [np.asarray(f.convert("RGBA")).astype(np.int64) for f in ImageSequence.Iterator(Image.open(p))]
    anyop = np.zeros(frs[0].shape[:2], bool)
    for f in frs:
        anyop |= f[..., 3] > 127
    ys, xs = np.nonzero(anyop)
    return [f[ys.min():ys.max() + 1, xs.min():xs.max() + 1] for f in frs]


def paste(img, fr, x0, y0, clip_y=None, flip=False):
    if flip:
        fr = fr[:, ::-1]
    ys, xs = np.nonzero(fr[..., 3] > 127)
    ty, tx = ys + y0, xs + x0
    ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
    if clip_y is not None:
        ok &= ty <= clip_y
    img[ty[ok], tx[ok]] = fr[ys[ok], xs[ok], :3]


def crack_path(p, q, rng):
    """A jagged line from p to q: one point a pixel, wandering 1 px to the side every few steps, back on line at q."""
    (x0, y0), (x1, y1) = p, q
    n = int(max(abs(x1 - x0), abs(y1 - y0)))
    pts, off = [], 0.0
    nx, ny = -(y1 - y0), (x1 - x0)
    ln = max(1e-6, np.hypot(nx, ny))
    nx, ny = nx / ln, ny / ln
    for i in range(n + 1):
        t = i / max(1, n)
        if i % 4 == 0:
            off = float(np.clip(off + rng.choice([-1, 0, 1]), -3, 3)) * (1 - t ** 4)
        pts.append((int(round(x0 + (x1 - x0) * t + nx * off)), int(round(y0 + (y1 - y0) * t + ny * off))))
    return pts


def attack(cfg):
    rng = np.random.default_rng(cfg["seed"])
    still = load(PX / ("stage1_px_v8.png" if (PX / "stage1_px_v8.png").exists() else "stage1_px_v8a.png"))
    bgdir = HERE / cfg["bg"]
    bg = sorted(bgdir.glob("f*.png")) if bgdir.exists() else []
    props = np.asarray(Image.open(LAY3 / "props.png").convert("RGBA"))[..., 3] > 0
    floor = (YY >= Y0) & ~props
    fl = still[floor].astype(np.float64)
    lum = fl @ LUMW
    order = np.argsort(lum)
    dark, dark2, light = fl[order[int(len(fl) * 0.02)]], fl[order[int(len(fl) * 0.12)]], fl[order[int(len(fl) * 0.9)]]
    b, fm = T.fighters()
    men = MO.components(fm, 400)
    px, py = cfg["relic"]
    rx, ry = cfg["rx"], cfg["ry"]
    caught = []
    for ys, xs in men:
        fx, fy = int(xs.mean()), int(ys.max())
        if xs.mean() > cfg["team_x"] and ((fx - px) / rx) ** 2 + ((fy - py) / ry) ** 2 <= 1:
            caught.append(dict(ys=ys, xs=xs, fx=fx, fy=fy, d=np.hypot(fx - px, fy - py)))
    caught.sort(key=lambda c: c["d"])
    dead = dead_frames()
    dh, dw = dead.shape[1:3]
    burst = burst_frames()
    hold_f = int(round(cfg["hold_s"] * FPS))
    for i, c in enumerate(caught):
        c["tb"] = cfg["t_burst"] + cfg["burst_gap"] * i
        c["t_sink"] = c["tb"] + cfg["rise"] + hold_f
        c["t_gone"] = c["t_sink"] + cfg["sink"] + cfg["close"]
        t = (c["fy"] - Y0) / float(H - Y0)
        # 18 Nov look: under his feet the dead hid behind his legs and read as blobs; it comes up beside his feet
        # instead and reaches into him (the sprite reaches left, so on his left it turns round to face him)
        side = 1 if i % 2 == 0 else -1
        c["hx"], c["hy"] = c["fx"] + side * cfg.get("beside", 24), c["fy"] + 8
        c["hrx"] = int(round(20 + 12 * t))
        c["hry"] = max(4, int(round(c["hrx"] * 0.36)))
        c["crack"] = crack_path((px, py), (c["hx"], c["hy"]), rng)
        c["flip"] = side < 0
    t_end = max([c["t_gone"] for c in caught] + [cfg["t_crack"] + 10]) + cfg["tail"]
    zone_d = np.sqrt(((XX - px) / rx) ** 2 + ((YY - py) / ry) ** 2)
    zone = floor & (zone_d < 1)
    zys, zxs = np.nonzero(zone)
    zring = np.where(zone_d[zys, zxs] > 0.88, 0.55, np.where(zone_d[zys, zxs] > 0.5, 0.35, 0.25))[:, None]
    t_zone_off = max([c["t_sink"] for c in caught] + [cfg["t_crack"] + 10])
    out = OUT / "attack"
    if out.exists():
        shutil.rmtree(out)
    (out / "frames").mkdir(parents=True)
    keep = {}
    rep = ["their men caught: %d (feet %s)" % (len(caught), [(c["fx"], c["fy"]) for c in caught]),
           "dead loop: %d frames %dx%d, hold %d; sand burst: %d frames" % (len(dead), dw, dh, cfg["hold"], len(burst)),
           "frames: %d (%.1f s); the relic and its violet zone are a stand in for the Spells chat's relic" %
           (t_end, t_end / float(FPS))]

    for f in range(t_end):
        img = (load(bg[f % len(bg)]) if bg else still.copy())
        # the zone: the floor under the relic takes his violet, a brighter rim, steps away after the dead let go
        if cfg["t_land"] + 3 <= f < t_zone_off + 4:
            k = 1.0 if f < t_zone_off else (0.5 if f < t_zone_off + 2 else 0.25)
            c0 = img[zys, zxs].astype(np.float64)
            img[zys, zxs] = np.round(c0 + (VIOLET - c0) * zring * k).astype(np.int64)
        # cracks race out from the relic to each man, then close with his grave
        for c in caught:
            if f < cfg["t_crack"] or f >= c["t_gone"]:
                continue
            frac = min(1.0, (f - cfg["t_crack"] + 1) / float(cfg["crack_frames"]))
            n = int(len(c["crack"]) * frac)
            # 18 Nov look: 1 px cracks in the floor's own dark were too faint; now 2 px, darker, with a lit lip
            closing = f >= c["t_sink"] + cfg["sink"]
            col = np.round(dark * (0.75 if closing else 0.5)).astype(np.int64)
            col2 = np.round(dark * (0.9 if closing else 0.7)).astype(np.int64)
            for (x, y) in c["crack"][:n]:
                if 0 <= x < W and 1 <= y < H - 1 and floor[y, x]:
                    img[y, x] = col
                    if floor[y + 1, x]:
                        img[y + 1, x] = col2
                    if floor[y - 1, x] and not closing:
                        img[y - 1, x] = np.round(img[y - 1, x] + (light - img[y - 1, x]) * 0.5)
        # graves: the pit opens, the dead rises out of it, holds on, sinks, the pit closes
        for c in caught:
            tb = c["tb"]
            if f < tb or f >= c["t_gone"]:
                continue
            if f < tb + 3:
                s = (f - tb + 1) / 3.0
            elif f < c["t_sink"] + cfg["sink"]:
                s = 1.0
            else:
                s = max(0.0, 1 - (f - c["t_sink"] - cfg["sink"] + 1) / float(cfg["close"]))
            prx, pry = max(1, int(round(c["hrx"] * s))), max(1, int(round(c["hry"] * s)))
            dd = ((XX - c["hx"]) / prx) ** 2 + ((YY - c["hy"]) / pry) ** 2
            box = (np.abs(XX - c["hx"]) <= prx + 2) & (np.abs(YY - c["hy"]) <= pry + 2)
            img[box & (dd <= 1.0)] = np.round(dark * 0.8).astype(np.int64)
            img[box & (dd <= 0.45)] = np.round(dark * 0.55).astype(np.int64)
            lip = box & (dd > 1.0) & (dd <= 1.6) & (YY >= c["hy"])
            img[lip] = np.round(img[lip] + (light - img[lip]) * 0.45).astype(np.int64)
        # fighters, with the hit read on each caught man: white, normal, red, normal (it interrupts him)
        img[fm] = b[fm]
        for c in caught:
            k = f - c["tb"] - 3
            if k == 0:
                img[c["ys"], c["xs"]] = (245, 240, 230)
            elif k == 2:
                img[c["ys"], c["xs"]] = np.round(img[c["ys"], c["xs"]] * 0.4 + np.array([255, 70, 50]) * 0.6)
        # the dead, beside his feet, cut off a little below the pit's middle line; 85% of the body shows (at 62% it
        # read as a small blob, 18 Nov), the rest, the dirt heap at its base, stays in the pit
        for c in caught:
            tb = c["tb"] + 2
            if f < tb or f >= c["t_sink"] + cfg["sink"]:
                continue
            if f < tb + cfg["rise"]:
                u = (f - tb + 1) / float(cfg["rise"])
                lift = 1 - (1 - u) ** 2
                over = 2 if f == tb + cfg["rise"] - 1 else 0
                dy = int(round(dh * (1 - lift))) - over
            elif f < c["t_sink"]:
                dy = 0
            else:
                u = (f - c["t_sink"] + 1) / float(cfg["sink"])
                dy = int(round(dh * u * u))
            k = ((f - tb) // cfg["hold"]) % len(dead)
            x0 = c["hx"] - dw // 2
            y0 = c["hy"] + 2 - int(dh * cfg.get("show", 0.85)) + dy
            paste(img, dead[k], x0, y0, clip_y=c["hy"] + 2, flip=c["flip"])
        # sand bursts up as each grave opens
        for c in caught:
            k = f - c["tb"]
            if burst and 0 <= k < len(burst):
                fr = burst[k]
                paste(img, fr, c["hx"] - fr.shape[1] // 2, c["hy"] + 2 - fr.shape[0])
        # the relic stand in: a violet shard drops in and hangs over its spot until the zone goes
        if cfg["t_land"] <= f < t_zone_off + 4:
            hy = py - 34 - max(0, (cfg["t_land"] + 3 - f) * 30)
            for yy in range(-7, 8):
                half = 3 - abs(yy) * 3 // 7
                for xx in range(-half, half + 1):
                    y, x = hy + yy, px + xx
                    if 0 <= y < H and 0 <= x < W:
                        edge = abs(xx) == half or abs(yy) == 7
                        img[y, x] = (70, 30, 120) if edge else ((230, 200, 255) if xx < 0 and yy < 0 else (170, 90, 240))
        a = img.clip(0, 255).astype(np.uint8)
        Image.fromarray(a).save(out / "frames" / ("f%03d.png" % f))
        keep[f] = a
    mp4 = out / "attack.mp4"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(out / "frames" / "f%03d.png"),
                    "-vf", "scale=%d:%d:flags=neighbor" % (2 * W, 2 * H), "-c:v", "libx264", "-crf", "1", "-tune",
                    "animation", "-x264-params", "no-deblock=1", "-pix_fmt", "yuv444p", str(mp4)], check=True)
    rep.append("mp4: %s (%d KB)" % (mp4, mp4.stat().st_size // 1024))
    # look: six moments around the zone at 2x
    if caught:
        cx0 = max(0, min(W - 440, px - 220))
        cy0 = max(0, min(H - 250, py - 150))
        moments = [cfg["t_land"] + 3, cfg["t_crack"] + 3, caught[0]["tb"] + 3, caught[0]["tb"] + 6,
                   caught[0]["tb"] + 30, caught[-1]["t_sink"] + 2]
        look = Image.new("RGB", (2 * 880 + 10, 3 * 500 + 20), (255, 255, 255))
        for j, mf in enumerate(moments):
            mf = min(mf, t_end - 1)
            im = Image.fromarray(keep[mf]).crop((cx0, cy0, cx0 + 440, cy0 + 250)).resize((880, 500), Image.NEAREST)
            look.paste(im, ((j % 2) * 890, (j // 2) * 510))
        look.save(out / "look.png")
        rep.append("look frames: %s" % moments)
    (out / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "tiles":
        tiles(int(sys.argv[2]))
    elif cmd == "attack":
        attack(cfg_from(sys.argv[2:]))
    else:
        {"noroots": noroots, "paint": paint, "build": build, "ref": ref}[cmd]()
