"""Bloodridge stage 1, moving layers pass (Jacob, 18 Nov 2026: "need more layers that can move", then "go").
The sky painted twice, like the floor: GPT repaints the sky with every cloud gone, PixelLab makes it pixel art (3 tiles
of 512 x 256), the clear sky is moved onto the stage's own colours, and the clouds are where the stage and the clear sky
differ strongly. The clouds become their own layer that drifts over the clear sky (s11_compose.py).
python s11_sky.py paint                 -> sky2/take_1.png, take_2.png (two GPT takes, same prompt)
python s11_sky.py tiles <take>          -> sky2/tiles_in/clear_f<c>.png (3 tiles at 2x for PixelLab)
python s11_sky.py build ['{json cfg}']  -> sky2/sky_layers.npz (clear, cloud, skyok), sky2/check.png, sky2/report.txt
cfg keys (defaults in DEF): sky_y (clouds only above this row), t_lum, t_col (difference that counts as cloud),
bmin (a cloud or sky pixel has B > G + bmin), min_px (smallest cloud piece kept), close (px)"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s1_motion as MO

OUT = HERE / "sky2"
OUT.mkdir(exist_ok=True)
PX = HERE / "pixel"
V7 = PX / "stage1_px_v7.png"
W, H = 1376, 768
TX, TW, TH = [0, 432, 864], 512, 256
LUMW = np.array([0.30, 0.59, 0.11])
ECL_C, ECL_R0 = (1006, 41), 21
BOATS = [(168, 4, 404, 100), (700, 20, 848, 84), (1144, 38, 1264, 94)]
YY, XX = np.mgrid[0:H, 0:W]
DEF = dict(sky_y=100, t_lum=14, t_col=60, bmin=0, min_px=40, close=1)

PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You edit finished battle stage backgrounds.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the stage as it is now; the black bands at the top and bottom are not part of it, leave them plain black. Keep EVERYTHING in image 1 exactly as it is, the same places, shapes, sizes, colours and pixel style: the three flying sky ships, the black eclipse and its red corona, the distant mesas, the pyramid, the gate, the obelisks, the watch tower, the caravan, the tents, the wall and the whole floor. Change only this:

Remove every cloud from the sky. Where a cloud was there is now the clear evening sky that would be behind it, the same smooth bands of colour as the open sky around it: deep blue violet at the top, warming to violet and red toward the eclipse and down to the horizon, with the eclipse's red glow around it. No cloud, wisp or streak is left anywhere. Nothing else changes.

Crisp pixel art in a late 16 bit console style, the same pixel size as image 1, hard pixel edges, no lines or outlines, no lettering, no people.

When the image is saved, reply with only its full file path."""


def cfg_from(argv):
    c = dict(DEF)
    if argv:
        c.update(json.loads(argv[0]))
    return c


def key(a):
    a = a.astype(np.int64)
    return (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]


def unkey(k):
    k = np.asarray(k, np.int64)
    return np.stack([(k >> 16) & 255, (k >> 8) & 255, k & 255], -1)


def snap(cols, pal):
    out = np.empty((len(cols), 3), np.int64)
    pal = pal.astype(np.float64)
    for i in range(0, len(cols), 4096):
        c = cols[i:i + 4096].astype(np.float64)
        d = ((c[:, None, :] - pal[None, :, :]) ** 2).sum(2)
        out[i:i + 4096] = pal[np.argmin(d, 1)].astype(np.int64)
    return out


def dil(m, n=1):
    for _ in range(n):
        m = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)
    return m


def ero(m, n=1):
    for _ in range(n):
        m = m & np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)
    return m


def paint():
    T.OUT = OUT
    st = Image.open(V7).convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    g.save(OUT / "guide.png")
    Image.open(V7).convert("RGB").save(OUT / "style_camp.png")
    T.IDEAS = {1: ("CLEAR A", ""), 2: ("CLEAR B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    for n in T.IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            T.crop(n)
            print("take %d written" % n)


def tiles(n):
    v7 = np.asarray(Image.open(V7).convert("RGB")).astype(np.int32)
    take = np.asarray(Image.open(OUT / ("take_%d.png" % n)).convert("RGB")).astype(np.int32)
    comp = v7.copy()
    comp[:TH] = take[:TH]
    big = Image.fromarray(comp.astype(np.uint8)).resize((W * 2, H * 2), Image.LANCZOS)
    (OUT / "tiles_in").mkdir(exist_ok=True)
    (OUT / "tiles_out").mkdir(exist_ok=True)
    for c, x in enumerate(TX):
        big.crop((2 * x, 0, 2 * (x + TW), 2 * TH)).save(OUT / "tiles_in" / ("clear_f%d.png" % c))
    (OUT / "take_used.txt").write_text(str(n), encoding="utf-8")
    print("tiles written from take %d" % n)


def stitched():
    import s1_pixel as P
    t = [np.asarray(Image.open(OUT / "tiles_out" / ("clear_f%d.png" % c)).convert("RGB")
                    .resize((TW, TH), Image.NEAREST)).astype(np.int64) for c in range(3)]
    row = t[0]
    for c in range(1, 3):
        row, _ = P.join_across(row, t[c], TX[c - 1] + TW - TX[c])
    assert row.shape[:2] == (TH, W), row.shape
    return row


def build(cfg):
    v7 = np.asarray(Image.open(V7).convert("RGB")).astype(np.int64)
    full = v7.copy()
    full[:TH] = stitched()
    rep = ["cfg: %s" % json.dumps(cfg)]
    band = YY < cfg["sky_y"]
    boxes = np.zeros((H, W), bool)
    for (x0, y0, x1, y1) in BOATS:
        boxes[y0:y1, x0:x1] = True
    # only the ships' own pixels (sky and clouds have B at least 16 over G, the ships at most 10), grown by 2: the
    # clouds round a ship are clouds too (18 Nov: excluding the whole box froze the clouds round the big ship)
    boats = dil(boxes & ~(v7[..., 2] > v7[..., 1] + 14), 2) & boxes
    disc = np.hypot(XX - ECL_C[0], YY - ECL_C[1]) <= ECL_R0 + 1
    skyish = v7[..., 2] > v7[..., 1] + cfg["bmin"]
    region = band & ~boats & ~disc & skyish

    def diff(a, b):
        return np.abs(a @ LUMW - b @ LUMW), np.abs(a - b).sum(2)

    dL, dC = diff(v7, full)
    raw = region & ((dL > cfg["t_lum"]) | (dC > cfg["t_col"]))
    # move the clear sky onto the stage's own colours: each clear colour becomes the stage colour it most often sits
    # on where both show open sky (outside the raw clouds); colours never seen there go to the nearest stage colour
    good = (YY < TH) & ~dil(raw, 3) & ~boats & skyish
    ks, kd = key(full[good]), key(v7[good])
    u, cnt = np.unique(ks * (1 << 24) + kd, return_counts=True)
    us, ud = u // (1 << 24), u % (1 << 24)
    order = np.lexsort((-cnt, us))
    us, ud = us[order], ud[order]
    first = np.ones(len(us), bool)
    first[1:] = us[1:] != us[:-1]
    lk, lv = us[first], ud[first]
    pal = np.unique(v7[:TH].reshape(-1, 3), axis=0)
    clear = full.copy()
    kb = key(full[:TH]).reshape(-1)
    pos = np.clip(np.searchsorted(lk, kb), 0, len(lk) - 1)
    hit = lk[pos] == kb
    flat = full[:TH].reshape(-1, 3).copy()
    flat[hit] = unkey(lv[pos[hit]])
    flat[~hit] = snap(flat[~hit], pal)
    clear[:TH] = flat.reshape(TH, W, 3)
    rep.append("clear sky colours moved onto the stage's: %d of %d px by the table, the rest to the nearest"
               % (int(hit.sum()), len(kb)))
    dL, dC = diff(v7, clear)
    cl = region & ((dL > cfg["t_lum"]) | (dC > cfg["t_col"]))
    if cfg["close"]:
        cl = ero(dil(cl, cfg["close"]), cfg["close"]) & region
    cloud = np.zeros((H, W), bool)
    pieces = MO.components(cl, cfg["min_px"])
    for ys, xs in pieces:
        cloud[ys, xs] = True
    skyok = band & (skyish | cloud | boats)
    rep.append("clouds: %d pieces, %d px (%.0f%% of the sky above row %d)"
               % (len(pieces), int(cloud.sum()), 100.0 * cloud.sum() / band.sum(), cfg["sky_y"]))
    rep.append("clear sky vs stage outside the clouds: mean colour difference %.1f"
               % float(dC[region & ~dil(cloud, 2)].mean()))
    np.savez_compressed(OUT / "sky_layers.npz", clear=clear.astype(np.uint8), cloud=cloud, skyok=skyok)
    base0 = v7.copy()
    base0[cloud] = clear[cloud]
    ov = (v7 * 0.35).astype(np.int64)
    ov[cloud] = (255, 60, 220)
    ov[skyok & ~cloud] = (ov[skyok & ~cloud] + np.array([0, 40, 60])).clip(0, 255)
    hb = cfg["sky_y"] + 24
    rows = [v7[:hb], clear[:hb], ov[:hb], base0[:hb]]
    sheet = np.full((4 * hb + 3 * 6, W, 3), 255, np.uint8)
    for k, r in enumerate(rows):
        sheet[k * (hb + 6):k * (hb + 6) + hb] = r.clip(0, 255).astype(np.uint8)
    Image.fromarray(sheet).save(OUT / "check.png")
    (OUT / "report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "paint":
        paint()
    elif cmd == "tiles":
        tiles(int(sys.argv[2]))
    elif cmd == "build":
        build(cfg_from(sys.argv[2:]))
