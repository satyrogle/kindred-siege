"""Bloodridge stage 1, the relic's ground attack, take 3. Jacob, 18 Nov 2026, on take 2: "why a literal circle? And what
are those lines ... do it like a painting on it with death and decay, plague ... the Death Knight spell ... Death and
Decay ... you put it on the ground. You literally see a spread of plague, disease ... everywhere, and out of which hands
come out. Hands are really nice." A craft reference only. The circle and the veins go; a painted plague patch soaks
into the sand where the relic lands, spreading out in ragged clumps, its ooze bubbling (Living Worlds bands), and the
mummy hands of take 2 come up out of it.
python s14_plague.py paint             -> plague/take_1.png, take_2.png (GPT paints the patch inside a marked shape)
python s14_plague.py cut <n>           -> plague/crop_in.png (the patch at 2x for PixelLab), plague/cut.npz, check.png
python s14_plague.py decal             -> plague/decal.png (pixel art patch, cut out), plague/decal_check.png
python s14_plague.py attack ['{cfg}']  -> plague/attack/ (frames, attack.mp4, look.png, report.txt)
PixelLab's pixel art of crop_in.png goes to plague/crop_out.png."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s12_graves as G
import s13_hands as HH
import s1_takes as T
import s1_motion as MO

OUT = HERE / "plague"
OUT.mkdir(exist_ok=True)
W, H, Y0, FPS = G.W, G.H, G.Y0, G.FPS
YY, XX = G.YY, G.XX
LUMW = G.LUMW
V8 = G.PX / "stage1_px_v8.png"
CX, CY, MRX, MRY = 935, 640, 205, 100            # the marked shape: the relic's spot among three of their men
DEF = dict(relic=[935, 630], bg="cycle10/frames", t_land=12, t_spread=15, spread_frames=10, t_hands=22, wave=45.0,
           rise=4, hold_s=5.0, sink=4, recede=6, tail=12, hold=2, team_x=760, seed=717, per_man=3, scattered=8,
           show=0.9, motes=5, bubble=0.18)

PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You edit finished battle stage backgrounds.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the stage; the black bands at the top and bottom are not part of it, leave them plain black. A flat magenta shape marks one spot on the sand floor. Keep EVERYTHING outside the magenta shape exactly as it is, the same places, shapes, sizes, colours and pixel style. Paint only inside the magenta shape, and leave no magenta at all:

A spreading patch of plague and decay soaked into the sand, as if a curse of death and disease has rotted the ground: blackened rotting earth, bruise violet and deep purple rot, glistening dark ooze puddles with a few bubbles, blistered cracked crust, thin low curls of foul violet mist hugging the ground. Its edge is ragged and organic, creeping out into the sand in fingers, blots and stains, never a clean outline. It lies flat on the ground at the same low angle as the floor, under where warriors would stand. No circle, no ring, no lines, no runes, no symbols, no skulls, no bones, no hands, no people.

Crisp pixel art in a late 16 bit console style, the same pixel size as image 1, hard pixel edges, no outlines, no lettering.

When the image is saved, reply with only its full file path."""


def cfg_from(argv):
    c = dict(DEF)
    if argv:
        c.update(json.loads(argv[0]))
    return c


def marker():
    ang = np.arctan2((YY - CY) / MRY, (XX - CX) / MRX)
    r = 1.0 + 0.10 * np.sin(3 * ang + 0.7) + 0.07 * np.sin(7 * ang + 2.1) + 0.05 * np.sin(11 * ang + 4.0)
    d = np.sqrt(((XX - CX) / MRX) ** 2 + ((YY - CY) / MRY) ** 2)
    return (d <= r) & (YY >= Y0)


def paint():
    T.OUT = OUT
    v8 = np.asarray(Image.open(V8).convert("RGB")).copy()
    m = marker()
    v8[m] = (255, 0, 255)
    Image.fromarray(v8).save(OUT / "marked.png")
    st = Image.fromarray(v8).resize((T.GW, T.BAND), Image.NEAREST)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    g.save(OUT / "guide.png")
    Image.open(V8).convert("RGB").save(OUT / "style_camp.png")
    T.IDEAS = {1: ("PLAGUE A", ""), 2: ("PLAGUE B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    for n in T.IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            T.crop(n)
            print("take %d written" % n)


def cut(n):
    v8 = G.load(V8)
    take = G.load(OUT / ("take_%d.png" % n))
    props = np.asarray(Image.open(G.LAY3 / "props.png").convert("RGBA"))[..., 3] > 0
    near = MO.dilate(marker(), 24) & (YY >= Y0) & ~props
    dL = np.abs(take @ LUMW - v8 @ LUMW)
    dC = np.abs(take - v8).sum(2)
    mag = (take[..., 0] > 200) & (take[..., 1] < 90) & (take[..., 2] > 200)
    raw = near & ((dL > 18) | (dC > 60)) & ~mag
    raw = MO.dilate(raw, 1) & near & ~mag
    keep = np.zeros((H, W), bool)
    pieces = MO.components(raw, 30)
    for ys, xs in pieces:
        keep[ys, xs] = True
    ys, xs = np.nonzero(keep)
    x0, y0 = max(0, xs.min() - 8), max(Y0, ys.min() - 8)
    x1, y1 = min(W, xs.max() + 9), min(H, ys.max() + 9)
    if (x1 - x0) > 512:
        cxm = (x0 + x1) // 2
        x0, x1 = cxm - 256, cxm + 256
    if (y1 - y0) > 512:
        y1 = y0 + 512
    comp = v8.copy()
    comp[keep] = take[keep]
    crop = Image.fromarray(comp.clip(0, 255).astype(np.uint8)).crop((x0, y0, x1, y1))
    crop.resize((2 * (x1 - x0), 2 * (y1 - y0)), Image.LANCZOS).save(OUT / "crop_in.png")
    np.savez_compressed(OUT / "cut.npz", keep=keep, box=np.array([x0, y0, x1, y1]), take=n)
    chk = (v8 * 0.35).astype(np.int64)
    chk[keep] = take[keep]
    Image.fromarray(chk.clip(0, 255).astype(np.uint8)).crop((x0 - 40, y0 - 40, x1 + 40, min(H, y1 + 40))).save(
        OUT / "check.png")
    print("plague patch: %d pieces, %d px, box %s (%dx%d); magenta left: %d px"
          % (len(pieces), int(keep.sum()), [x0, y0, x1, y1], x1 - x0, y1 - y0, int((mag & near).sum())))


def decal():
    z = np.load(OUT / "cut.npz")
    keep, (x0, y0, x1, y1) = z["keep"], [int(v) for v in z["box"]]
    px = np.asarray(Image.open(OUT / "crop_out.png").convert("RGB").resize((x1 - x0, y1 - y0), Image.NEAREST))
    a = np.zeros((H, W, 4), np.uint8)
    a[y0:y1, x0:x1, :3] = px
    a[..., 3] = np.where(keep, 255, 0)
    a[..., 3][:y0] = 0
    Image.fromarray(a).save(OUT / "decal.png")
    v8 = G.load(V8)
    f = v8.copy()
    f[keep] = a[keep, :3]
    b, fm = T.fighters()
    f[fm] = b[fm]
    Image.fromarray(f.clip(0, 255).astype(np.uint8)).crop((x0 - 60, y0 - 120, x1 + 60, min(H, y1 + 30))).save(
        OUT / "decal_check.png")
    print("decal: %d px, %d colours" % (int(keep.sum()), len(np.unique(a[keep, :3].reshape(-1, 3), axis=0))))


def attack(cfg):
    rng = np.random.default_rng(cfg["seed"])
    still = G.load(V8)
    bgdir = HERE / cfg["bg"]
    bg = sorted(bgdir.glob("f*.png")) if bgdir.exists() else []
    dec = np.asarray(Image.open(OUT / "decal.png").convert("RGBA")).astype(np.int64)
    # only the plague's own colours (violet, purple, near black: B at least G); the pale sand left round the cut made a
    # beige halo (18 Nov look)
    dl = dec[..., :3] @ LUMW
    patch = (dec[..., 3] > 0) & ((dec[..., 2] >= dec[..., 1] - 4) | (dl < 60))
    props = np.asarray(Image.open(G.LAY3 / "props.png").convert("RGBA"))[..., 3] > 0
    floor = (YY >= Y0) & ~props
    fl = still[floor].astype(np.float64)
    order = np.argsort(fl @ LUMW)
    dark, light = fl[order[int(len(fl) * 0.02)]], fl[order[int(len(fl) * 0.9)]]
    b, fm = T.fighters()
    men = MO.components(fm, 400)
    px, py = cfg["relic"]
    # the spread: each patch pixel appears at its own frame, by its distance from the relic plus smooth blobby noise
    # (bilinear between 18 px cells, not square cells: the 8 px hash cells popped in as blocks, 18 Nov) and a little
    # 2 px grain at the edge, so the plague creeps out in fingers and blots, never as a ring or a checker
    pys, pxs = np.nonzero(patch)

    def vnoise(x, y, cell, seed):
        gx, gy = x / float(cell), y / float(cell)
        x0, y0 = np.floor(gx).astype(int), np.floor(gy).astype(int)
        fx, fy = gx - x0, gy - y0
        sx, sy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
        a, b_, c_, d = (MO.hash01(x0, y0, seed), MO.hash01(x0 + 1, y0, seed), MO.hash01(x0, y0 + 1, seed),
                        MO.hash01(x0 + 1, y0 + 1, seed))
        return (a * (1 - sx) + b_ * sx) * (1 - sy) + (c_ * (1 - sx) + d * sx) * sy

    dist = np.hypot((pxs - px) / 1.0, (pys - py) * 2.0)
    dist = dist / max(1.0, dist.max())
    lump = vnoise(pxs, pys * 2, 18, 3) * 0.45 + MO.hash01(pxs // 2, pys // 2, 5) * 0.05
    t_in = cfg["t_spread"] + np.round((np.clip(dist + lump - 0.2, 0, 1.3) / 1.3) * cfg["spread_frames"]).astype(int)
    pcol = dec[pys, pxs, :3]
    # bubbling: the brightest ooze pixels step through three lit bands (Living Worlds), a band every 3 frames
    lum = pcol @ LUMW
    hi = lum >= np.quantile(lum, 1 - cfg["bubble"])
    top = pcol[np.argmax(lum)].astype(np.float64)
    band = (np.floor(MO.hash01(pxs // 4, pys // 3, 9) * 6)).astype(int)
    TRI = np.array([0.0, 1 / 3, 2 / 3, 1.0, 2 / 3, 1 / 3])
    feet = [(int(xs.mean()), int(ys.max())) for ys, xs in men]
    caught = []
    for ys, xs in men:
        fx, fy = int(xs.mean()), int(ys.max())
        if xs.mean() > cfg["team_x"] and MO.dilate(patch, 6)[min(fy, H - 1), fx]:
            caught.append(dict(ys=ys, xs=xs, fx=fx, fy=fy))
    kinds = [HH.loop_of(d) for d in sorted(HH.OUT.glob("h*")) if d.is_dir() and list(d.glob("f*.png"))]
    puff = HH.gif_frames(HH.OUT / "puff.gif")
    motes = HH.gif_frames(HH.OUT / "motes.gif")
    hold_f = int(round(cfg["hold_s"] * FPS))
    t_of = {}
    for i in range(len(pys)):
        t_of[(int(pxs[i]), int(pys[i]))] = int(t_in[i])

    def hand(x, y, behind, man):
        t_here = t_of.get((x, y), cfg["t_hands"])
        t0 = max(cfg["t_hands"] + int(np.hypot(x - px, y - py) / cfg["wave"]), t_here + 2) + int(rng.integers(0, 2))
        return dict(x=int(x), y=int(y), k=int(rng.integers(0, len(kinds))), flip=bool(rng.random() < 0.5),
                    ph=int(rng.integers(0, 8)), t0=t0, t_sink=t0 + cfg["rise"] + hold_f, behind=behind, man=man)

    hands = []
    offs = [(-15, -3, True), (3, 5, False), (17, 1, False), (-4, 8, False)]
    for i, c in enumerate(caught):
        for (dx, dy, behind) in offs[:cfg["per_man"]]:
            hands.append(hand(c["fx"] + dx, c["fy"] + dy, behind, i))
    order_idx = rng.permutation(len(pys))
    for j in order_idx:
        if sum(1 for h in hands if h["man"] < 0) >= cfg["scattered"]:
            break
        x, y = int(pxs[j]), int(pys[j])
        if not floor[y, x] or min(np.hypot(x - fx, (y - fy) * 2) for fx, fy in feet) < 45:
            continue
        if any(np.hypot(x - h["x"], (y - h["y"]) * 2) < 30 for h in hands):
            continue
        hands.append(hand(x, y, False, -1))
    for c_i, c in enumerate(caught):
        mine = [h for h in hands if h["man"] == c_i]
        c["hit"] = min(h["t0"] for h in mine) + 2 if mine else cfg["t_hands"]
    t_off = max(h["t_sink"] for h in hands) + cfg["sink"] if hands else cfg["t_hands"] + 10
    # the plague recedes from the edge inward, the reverse of how it came
    t_out = t_off + np.round((1 - (t_in - cfg["t_spread"]) / float(max(1, cfg["spread_frames"]))) *
                             cfg["recede"]).astype(int)
    t_end = t_off + cfg["recede"] + 2 + cfg["tail"]
    mote_spots = []
    for j in rng.permutation(len(pys))[:cfg["motes"]]:
        mote_spots.append((int(pxs[j]), int(pys[j]), int(rng.integers(0, 12))))
    out = OUT / "attack"
    if out.exists():
        shutil.rmtree(out)
    (out / "frames").mkdir(parents=True)
    keep = {}
    rep = ["plague patch: %d px; hands: %d (%d round their %d men caught, %d scattered); %d designs"
           % (len(pys), len(hands), sum(1 for h in hands if h["man"] >= 0), len(caught),
              sum(1 for h in hands if h["man"] < 0), len(kinds)),
           "frames: %d (%.1f s); the relic shard is a stand in for the Spells chat's relic" % (t_end, t_end / float(FPS))]

    def draw_hand(img, h, f):
        fr_all = kinds[h["k"]]
        hh = fr_all.shape[1]
        t1 = h["t0"] + 1
        if f < t1 or f >= h["t_sink"] + cfg["sink"]:
            return
        if f < t1 + cfg["rise"]:
            u = (f - t1 + 1) / float(cfg["rise"])
            dy = int(round(hh * (1 - u) ** 2)) - (1 if f == t1 + cfg["rise"] - 1 else 0)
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
        on = (t_in <= f) & (f < t_out)
        if on.any():
            col = pcol.astype(np.float64).copy()
            lit = on & hi
            if lit.any():
                s = TRI[(band[lit] - f // 3) % 6]
                col[lit] = col[lit] + (top - col[lit]) * (0.5 * s)[:, None]
            img[pys[on], pxs[on]] = np.round(col[on]).astype(np.int64)
        for h in hands:
            if f < h["t0"] or f >= h["t_sink"] + cfg["sink"] + 2:
                continue
            sc = min(1.0, (f - h["t0"] + 1) / 2.0) if f < h["t_sink"] + cfg["sink"] else 0.5
            prx, pry = max(1, int(round(7 * sc))), max(1, int(round(3 * sc)))
            bx = (np.abs(XX - h["x"]) <= prx + 1) & (np.abs(YY - h["y"]) <= pry + 1)
            dd = ((XX - h["x"]) / prx) ** 2 + ((YY - h["y"]) / pry) ** 2
            img[bx & (dd <= 1.0)] = np.round(dark * 0.45).astype(np.int64)
        for h in hands:
            if h["behind"] or h["man"] < 0:
                draw_hand(img, h, f)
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
    moments = [cfg["t_spread"] + 3, cfg["t_spread"] + cfg["spread_frames"], first + 3, first + 8, first + 30,
               t_off + cfg["recede"] // 2]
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
    cmd = sys.argv[1]
    if cmd == "cut":
        cut(int(sys.argv[2]))
    elif cmd == "attack":
        attack(cfg_from(sys.argv[2:]))
    else:
        {"paint": paint, "decal": decal}[cmd]()
