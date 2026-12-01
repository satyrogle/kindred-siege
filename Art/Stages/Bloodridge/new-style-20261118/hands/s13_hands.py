"""Bloodridge stage 1, the relic's ground attack, take 2. Jacob, 18 Nov 2026, on the dead climbing out: "Just use mummy
hands, like the spell of Death Knight in World of Warcraft, and it looks like a plague where he's casting so much, and
hands come out of the ground and start grabbing you ... Don't actually make dead people spawn". A craft reference only,
nothing copied: the relic lands, a violet plague spreads out from it over the sand with rot veins running out, then
bandaged mummy hands burst up all over the zone in a wave from the relic, thickest round their men's feet, and grab;
they hold 5 s and sink back.
python s13_hands.py attack ['{cfg}'] -> hands/attack/ (frames, attack.mp4, look.png, report.txt)
Inputs: hands/h<k>/f0.png .. f<n>.png (PixelLab grab loops, f0 = the still), hands/puff.gif and hands/motes.gif
(VFX workbench)."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s12_graves as G
import s1_takes as T
import s1_motion as MO

OUT = HERE / "hands"
OUT.mkdir(exist_ok=True)
W, H, Y0, FPS = G.W, G.H, G.Y0, G.FPS
YY, XX = G.YY, G.XX
LUMW = G.LUMW
ROT = np.array([70.0, 30.0, 95.0])          # the plague's dark, his violet gone rotten
BRIGHT = np.array([175.0, 95.0, 240.0])     # his violet at the spreading rim
DEF = dict(relic=[935, 630], rx=190, ry=100, bg="cycle10/frames", t_land=12, t_spread=15, spread_frames=6,
           t_hands=20, wave=45.0, rise=4, hold_s=5.0, sink=4, tail=12, hold=2, team_x=760, seed=717, per_man=3,
           scattered=8, veins=7, show=0.9, motes=5)


def cfg_from(argv):
    c = dict(DEF)
    if argv:
        c.update(json.loads(argv[0]))
    return c


def rgba(p):
    return np.asarray(Image.open(p).convert("RGBA")).astype(np.int64)


def loop_of(d):
    """A grab loop: PixelLab's frames after f0, cut out, snapped to f0's own colours, cropped to all frames' box."""
    files = sorted(d.glob("f*.png"), key=lambda p: int(p.stem[1:]))
    f0 = rgba(files[0])
    pal = np.unique(f0[f0[..., 3] > 127, :3], axis=0)
    frs = []
    for p in (files[1:] or files):
        a = np.asarray(Image.open(p).convert("RGBA").resize((f0.shape[1], f0.shape[0]), Image.NEAREST)).astype(np.int64)
        op = a[..., 3] > 127
        fr = np.zeros(a.shape, np.int64)
        if op.any():
            fr[op, :3] = G.snap(a[op, :3], pal)
        fr[op, 3] = 255
        frs.append(fr)
    frs = np.stack(frs)
    ys, xs = np.nonzero((frs[..., 3] > 0).any(0))
    return frs[:, ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def gif_frames(p):
    if not p.exists():
        return []
    frs = [np.asarray(f.convert("RGBA")).astype(np.int64) for f in ImageSequence.Iterator(Image.open(p))]
    anyop = np.zeros(frs[0].shape[:2], bool)
    for f in frs:
        anyop |= f[..., 3] > 127
    ys, xs = np.nonzero(anyop)
    return [f[ys.min():ys.max() + 1, xs.min():xs.max() + 1] for f in frs]


def attack(cfg):
    rng = np.random.default_rng(cfg["seed"])
    still = G.load(G.PX / "stage1_px_v8.png")
    bgdir = HERE / cfg["bg"]
    bg = sorted(bgdir.glob("f*.png")) if bgdir.exists() else []
    props = np.asarray(Image.open(G.LAY3 / "props.png").convert("RGBA"))[..., 3] > 0
    floor = (YY >= Y0) & ~props
    fl = still[floor].astype(np.float64)
    order = np.argsort(fl @ LUMW)
    dark, light = fl[order[int(len(fl) * 0.02)]], fl[order[int(len(fl) * 0.9)]]
    b, fm = T.fighters()
    men = MO.components(fm, 400)
    px, py = cfg["relic"]
    rx, ry = cfg["rx"], cfg["ry"]
    zone_d = np.sqrt(((XX - px) / rx) ** 2 + ((YY - py) / ry) ** 2)
    feet = [(int(xs.mean()), int(ys.max())) for ys, xs in men]
    caught = []
    for ys, xs in men:
        fx, fy = int(xs.mean()), int(ys.max())
        if xs.mean() > cfg["team_x"] and zone_d[min(fy, H - 1), fx] <= 1:
            caught.append(dict(ys=ys, xs=xs, fx=fx, fy=fy))
    kinds = [loop_of(d) for d in sorted(OUT.glob("h*")) if d.is_dir() and list(d.glob("f*.png"))]
    puff = gif_frames(OUT / "puff.gif")
    motes = gif_frames(OUT / "motes.gif")
    hold_f = int(round(cfg["hold_s"] * FPS))

    def hand(x, y, behind, man):
        d = float(np.hypot(x - px, y - py))
        t0 = cfg["t_hands"] + int(d / cfg["wave"]) + int(rng.integers(0, 2))
        return dict(x=int(x), y=int(y), k=int(rng.integers(0, len(kinds))), flip=bool(rng.random() < 0.5),
                    ph=int(rng.integers(0, 8)), t0=t0, t_sink=t0 + cfg["rise"] + hold_f, behind=behind, man=man)

    hands = []
    offs = [(-15, -3, True), (3, 5, False), (17, 1, False), (-4, 8, False)]
    for i, c in enumerate(caught):
        for (dx, dy, behind) in offs[:cfg["per_man"]]:
            hands.append(hand(c["fx"] + dx, c["fy"] + dy, behind, i))
    tries = 0
    while sum(1 for h in hands if h["man"] < 0) < cfg["scattered"] and tries < 4000:
        tries += 1
        a, r = rng.uniform(0, 2 * np.pi), np.sqrt(rng.uniform(0.05, 0.85))
        x, y = int(px + rx * r * np.cos(a)), int(py + ry * r * np.sin(a))
        if not (0 <= x < W and Y0 <= y < H) or not floor[y, x]:
            continue
        if min(np.hypot(x - fx, (y - fy) * 2) for fx, fy in feet) < 45:
            continue
        if any(np.hypot(x - h["x"], (y - h["y"]) * 2) < 28 for h in hands):
            continue
        hands.append(hand(x, y, False, -1))
    for c_i, c in enumerate(caught):
        mine = [h for h in hands if h["man"] == c_i]
        c["hit"] = min(h["t0"] for h in mine) + 2 if mine else cfg["t_hands"]
    # rot veins run out from the relic: one to each caught man and a few out to the zone's edge
    ends = [(h["x"], h["y"]) for h in hands if h["man"] >= 0 and not h["behind"]][:len(caught)]
    base_a = rng.uniform(0, 2 * np.pi)
    for j in range(cfg["veins"]):
        a = base_a + 2 * np.pi * j / cfg["veins"] + rng.uniform(-0.25, 0.25)
        ends.append((int(px + rx * 0.92 * np.cos(a)), int(py + ry * 0.92 * np.sin(a))))
    veins = [G.crack_path((px, py), e, rng) for e in ends]
    t_off = max(h["t_sink"] for h in hands) + cfg["sink"] if hands else cfg["t_hands"] + 10
    t_end = t_off + 6 + cfg["tail"]
    mote_spots = []
    for _ in range(cfg["motes"]):
        a, r = rng.uniform(0, 2 * np.pi), np.sqrt(rng.uniform(0.1, 0.7))
        mote_spots.append((int(px + rx * r * np.cos(a)), int(py + ry * r * np.sin(a)), int(rng.integers(0, 12))))
    out = OUT / "attack"
    if out.exists():
        shutil.rmtree(out)
    (out / "frames").mkdir(parents=True)
    keep = {}
    rep = ["hands: %d (%d round their %d men caught, %d scattered); %d hand designs; puff %d frames; motes %d frames"
           % (len(hands), sum(1 for h in hands if h["man"] >= 0), len(caught), sum(1 for h in hands if h["man"] < 0),
              len(kinds), len(puff), len(motes)),
           "frames: %d (%.1f s); the relic and the violet are a stand in for the Spells chat's relic" %
           (t_end, t_end / float(FPS))]

    def draw_hand(img, h, f):
        fr_all = kinds[h["k"]]
        hh = fr_all.shape[1]
        t1 = h["t0"] + 1
        if f < t1 or f >= h["t_sink"] + cfg["sink"]:
            return
        if f < t1 + cfg["rise"]:
            u = (f - t1 + 1) / float(cfg["rise"])
            dy = int(round(hh * (1 - (1 - (1 - u) ** 2)))) - (1 if f == t1 + cfg["rise"] - 1 else 0)
        elif f < h["t_sink"]:
            dy = 0
        else:
            u = (f - h["t_sink"] + 1) / float(cfg["sink"])
            dy = int(round(hh * u * u))
        fr = fr_all[((f - t1) // cfg["hold"] + h["ph"]) % len(fr_all)]
        y0 = h["y"] + 1 - int(hh * cfg["show"]) + dy
        G.paste(img, fr, h["x"] - fr.shape[1] // 2, y0, clip_y=h["y"] + 1, flip=h["flip"])

    for f in range(t_end):
        img = G.load(bg[f % len(bg)]) if bg else still.copy()
        # the plague spreads out from the relic, holds while the hands do, then steps away
        if f >= cfg["t_spread"] and f < t_off + 6:
            grow = min(1.0, (f - cfg["t_spread"] + 1) / float(cfg["spread_frames"]))
            k = 1.0 if f < t_off else (0.6 if f < t_off + 3 else 0.3)
            m = floor & (zone_d < grow)
            ys, xs = np.nonzero(m)
            rel = zone_d[ys, xs] / max(grow, 1e-6)
            c0 = img[ys, xs].astype(np.float64)
            rim = rel > 0.86
            a = np.where(rim, 0.55, np.where(rel > 0.5, 0.30, 0.42))[:, None] * k
            tgt = np.where(rim[:, None], BRIGHT, ROT)
            img[ys, xs] = np.round(c0 + (tgt - c0) * a).astype(np.int64)
        # rot veins race out with the spread and fade with it
        if cfg["t_spread"] <= f < t_off + 6:
            frac = min(1.0, (f - cfg["t_spread"] + 1) / float(cfg["spread_frames"]))
            col = np.round(ROT * (0.55 if f < t_off else 0.8)).astype(np.int64)
            for v in veins:
                for (x, y) in v[:int(len(v) * frac)]:
                    if 0 <= x < W and 1 <= y < H - 1 and floor[y, x]:
                        img[y, x] = col
                        if floor[y + 1, x]:
                            img[y + 1, x] = np.round(ROT * 0.8).astype(np.int64)
        # each hand's small pit: opens as it bursts, closes after it sinks
        for h in hands:
            if f < h["t0"] or f >= h["t_sink"] + cfg["sink"] + 2:
                continue
            s = min(1.0, (f - h["t0"] + 1) / 2.0) if f < h["t_sink"] + cfg["sink"] else 0.5
            prx, pry = max(1, int(round(7 * s))), max(1, int(round(3 * s)))
            box = (np.abs(XX - h["x"]) <= prx + 1) & (np.abs(YY - h["y"]) <= pry + 1)
            dd = ((XX - h["x"]) / prx) ** 2 + ((YY - h["y"]) / pry) ** 2
            img[box & (dd <= 1.0)] = np.round(dark * 0.55).astype(np.int64)
            lip = box & (dd > 1.0) & (dd <= 1.7) & (YY >= h["y"])
            img[lip] = np.round(img[lip] + (light - img[lip]) * 0.45).astype(np.int64)
        for h in hands:
            if h["behind"] or h["man"] < 0:
                draw_hand(img, h, f)
        # fighters; each caught man flashes white then red as the first hand reaches him (the hit interrupts him)
        img[fm] = b[fm]
        for c in caught:
            k = f - c["hit"]
            if k == 0:
                img[c["ys"], c["xs"]] = (245, 240, 230)
            elif k == 2:
                img[c["ys"], c["xs"]] = np.round(img[c["ys"], c["xs"]] * 0.4 + np.array([255, 70, 50]) * 0.6)
        for h in hands:
            if not h["behind"] and h["man"] >= 0:
                draw_hand(img, h, f)
        for h in hands:
            k = f - h["t0"]
            if puff and 0 <= k < len(puff):
                fr = puff[k]
                G.paste(img, fr, h["x"] - fr.shape[1] // 2, h["y"] + 2 - fr.shape[0])
        if motes and cfg["t_hands"] <= f < t_off:
            for (x, y, o) in mote_spots:
                fr = motes[(f + o) % len(motes)]
                G.paste(img, fr, x - fr.shape[1] // 2, y - fr.shape[0])
        # the relic stand in, as in s12
        if cfg["t_land"] <= f < t_off + 4:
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
    subprocess.run([G.FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(out / "frames" / "f%03d.png"),
                    "-vf", "scale=%d:%d:flags=neighbor" % (2 * W, 2 * H), "-c:v", "libx264", "-crf", "1", "-tune",
                    "animation", "-x264-params", "no-deblock=1", "-pix_fmt", "yuv444p", str(mp4)], check=True)
    rep.append("mp4: %s (%d KB)" % (mp4, mp4.stat().st_size // 1024))
    cx0 = max(0, min(W - 440, px - 220))
    cy0 = max(0, min(H - 250, py - 150))
    first = min(h["t0"] for h in hands) if hands else cfg["t_hands"]
    moments = [cfg["t_spread"] + 2, cfg["t_spread"] + cfg["spread_frames"], first + 3, first + 8, first + 30, t_off - 1]
    look = Image.new("RGB", (2 * 880 + 10, 3 * 500 + 20), (255, 255, 255))
    for j, mf in enumerate(moments):
        mf = min(max(mf, 0), t_end - 1)
        im = Image.fromarray(keep[mf]).crop((cx0, cy0, cx0 + 440, cy0 + 250)).resize((880, 500), Image.NEAREST)
        look.paste(im, ((j % 2) * 890, (j // 2) * 510))
    look.save(out / "look.png")
    rep.append("look frames: %s" % moments)
    (out / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    {"attack": attack}[sys.argv[1]](cfg_from(sys.argv[2:]))
