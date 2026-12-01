"""Bloodridge stage 1, the combat floor, pass 2 (Jacob, 18 Nov 2026: "i hate all the floor layouts bro take more
creative freedom from me ... research what ever you want to make good passes", then "go" to the plan).
Rules from the research (Slynyrd 2 and 62, Pixel Joint critiques, Carre's Corner, Saltsman's Sexy Tiles, SF3's stages):
material as lit forms (light side against shadow side), never crack lines; texture smaller toward the far edge; a muted
middle in a narrow value band, darker busier edges framing it; scenery casts big shadows across the floor; light as its
own layer. Tool 3 (DESIGN_LOCKS line 2125, the Spells chat's answer): 3 to 5 long roots, one through the middle,
dark ash brown, half buried, bark and knots, no glow, no outlines.
Claude's design: the road through the Tribute Gate is an old sandstone causeway half swallowed by sand; giant roots
heave its slabs as at Ta Prohm, running as long buried ridges (sunlit top, shadow side, bark only where the sand has
slid off), thin far away and thick near, the biggest from the frame edges; a worn sun disc set in the slabs where the
squads meet; the gate and obelisks throw long dawn shadows to the right; braziers throw warm pools; sledge drag ruts
run to the gate.
python s7_floor.py block        -> floor7/block.png (the stage with the floor blocked in), floor7/masks.npz
python s7_floor.py paint        -> two GPT paintings over the block (floor7/paint_1, paint_2), sheet.png with fighters
                                   and greyscale
python s7_floor.py tiles N      -> paint N's floor onto the still, three 512x512 tiles at 2x for PixelLab (tiles_in/)
python s7_floor.py stitch       -> tiles_out/ stitched and seamed in under the wall: pixel/stage1_px_v4.png, compare"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T

OUT = HERE / "floor7"
OUT.mkdir(exist_ok=True)
W, H = 1376, 768
Y0 = 296                                  # top of the floor (the wall's foot)
VP = (688, 140)                           # vanishing point, over the gate
STILL = HERE / "pixel" / "stage1_px_v3.png"
RNG = np.random.default_rng(1118)


def depth(y):
    """0 at the far edge of the floor, 1 at the bottom of the frame."""
    return np.clip((np.asarray(y, float) - Y0) / (H - Y0), 0, 1)


def rows(n=9):
    """Slab rows: spacing grows toward the viewer (texture smaller toward the far edge)."""
    return [Y0 + (H - Y0) * (k / n) ** 1.7 for k in range(n + 1)]


def toward_vp(x, y, y2):
    """The x a converging line through (x, y) has at row y2."""
    t = (y2 - VP[1]) / (y - VP[1])
    return VP[0] + (x - VP[0]) * t


def smooth_noise(shape, scale, seed):
    r = np.random.default_rng(seed)
    g = r.random((shape[0] // scale + 3, shape[1] // scale + 3))
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((shape[1] + 3 * scale, shape[0] + 3 * scale), Image.BICUBIC)
    return np.asarray(im).astype(float)[:shape[0], :shape[1]] / 255.0


def block():
    still = np.asarray(Image.open(STILL).convert("RGB")).astype(np.int32)
    img = still.copy()
    yy, xx = np.mgrid[0:H, 0:W]
    d = depth(yy)
    floor = yy >= Y0
    # sand: far cooler and paler (haze), near warmer and more saturated
    far, near = np.array([206, 176, 160]), np.array([214, 160, 112])
    sand = far[None, None, :] * (1 - d[..., None]) + near[None, None, :] * d[..., None]
    n = smooth_noise((H, W), 40, 5)
    sand += ((n - 0.5) * 18)[..., None]
    img[floor] = sand[floor].astype(np.int32)
    canvas = Image.fromarray(img.clip(0, 255).astype(np.uint8))
    dr = ImageDraw.Draw(canvas)
    # the causeway: slabs between converging edges, half swallowed by sand toward its sides and the frame
    ys = rows()
    cols = np.linspace(-7, 7, 15)                       # column lines at the far edge, spread by the converge
    cover = smooth_noise((H, W), 60, 9)
    slab_mask = np.zeros((H, W), bool)
    for i in range(len(ys) - 1):
        ya, yb = ys[i], ys[i + 1]
        off = 0.5 if i % 2 else 0.0
        for c in range(len(cols) - 1):
            xa0 = VP[0] + (cols[c] + off) * 30 * (ya - VP[1]) / (Y0 - VP[1])
            xa1 = VP[0] + (cols[c + 1] + off) * 30 * (ya - VP[1]) / (Y0 - VP[1])
            xb0, xb1 = toward_vp(xa0, ya, yb), toward_vp(xa1, ya, yb)
            cx, cy = (xa0 + xa1 + xb0 + xb1) / 4, (ya + yb) / 2
            if not (0 <= cx < W and Y0 <= cy < H):
                continue
            road = abs(cx - VP[0]) / (60 + 520 * depth(cy))           # 0 in the middle of the road, 1 at its edge
            if road > 1.15 or cover[int(cy), int(cx)] < 0.35 + 0.45 * road:
                continue                                                  # buried under the sand
            g = 4                                                         # a gap of sand between slabs
            poly = [(xa0 + g, ya + 1), (xa1 - g, ya + 1), (xb1 - g, yb - 2), (xb0 + g, yb - 2)]
            tone = 172 + RNG.integers(-10, 10)
            base = (tone + 10, tone - 8, tone - 30)
            dr.polygon(poly, fill=base)
            m = Image.new("L", (W, H), 0)
            ImageDraw.Draw(m).polygon(poly, fill=255)
            slab_mask |= np.asarray(m) > 0
            # lit far and left edges, shadow on the near and right edges (dawn light from the left)
            dr.line([poly[0], poly[1]], fill=(base[0] + 30, base[1] + 26, base[2] + 18), width=2)
            dr.line([poly[0], poly[3]], fill=(base[0] + 22, base[1] + 18, base[2] + 12), width=2)
            dr.line([poly[3], poly[2]], fill=(base[0] - 70, base[1] - 70, base[2] - 52), width=3)
            dr.line([poly[1], poly[2]], fill=(base[0] - 55, base[1] - 56, base[2] - 42), width=2)
    # the sun disc set into the slabs where the squads meet
    cx, cy, rx, ry = 688, 492, 150, 44
    dr.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(150, 112, 70))
    dr.ellipse((cx - rx + 14, cy - ry + 5, cx + rx - 14, cy + ry - 5), fill=(186, 150, 96))
    dr.ellipse((cx - 46, cy - 14, cx + 46, cy + 14), fill=(128, 88, 48))
    for k in range(16):
        a = 2 * np.pi * k / 16
        dr.line([(cx + 52 * np.cos(a), cy + 16 * np.sin(a)), (cx + (rx - 18) * np.cos(a), cy + (ry - 6) * np.sin(a))],
                fill=(120, 84, 50), width=3)
    # drag ruts of the tribute sledges, running to the gate: shallow troughs, lit far lip, shadowed near lip
    for side in (-1, 1):
        x_far = VP[0] + side * 26
        for y in range(Y0, H, 2):
            x = toward_vp(x_far, Y0, y) + side * 40 * depth(y) ** 1.3
            w = 3 + 9 * depth(y)
            dr.line([(x - w, y), (x + w, y)], fill=(176, 132, 98), width=2)
            dr.point([(x - w, y - 1)], fill=(236, 200, 160))
    canvas_np = np.asarray(canvas).astype(np.int32)
    # long dawn shadows of the gate and obelisks, falling right and a little toward us
    sh = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(sh)
    for x0, x1, length in ((540, 860, 330), (392, 446, 260), (1290, 1352, 200), (930, 990, 160)):
        sd.polygon([(x0, Y0), (x1, Y0), (x1 + length, Y0 + 60), (x0 + length, Y0 + 60)], fill=255)
    shadow = (np.asarray(sh) > 0) & floor
    canvas_np[shadow] = (canvas_np[shadow] * np.array([0.72, 0.68, 0.80])).astype(np.int32)
    # warm pools round the braziers, in three flat steps
    light = np.zeros((H, W))
    for bx, by, rx_, ry_ in ((699, 300, 90, 22), (446, 312, 70, 18), (917, 312, 70, 18), (12, 500, 120, 40),
                             (1362, 500, 120, 40)):
        e = ((xx - bx) / rx_) ** 2 + ((yy - by) / ry_) ** 2
        light = np.maximum(light, np.where(e < 0.35, 3, np.where(e < 0.7, 2, np.where(e < 1, 1, 0))))
    lit = (light > 0) & floor
    canvas_np[lit] = np.minimum(255, canvas_np[lit] + (light[lit][:, None] * np.array([10, 6, 0]))).astype(np.int32)
    # the roots: long buried ridges, thin far, thick near, the biggest from the frame edges; lit top, shadow side
    roots = [
        [(-40, 700), (180, 640), (420, 600), (640, 560), (900, 520), (1180, 470), (1420, 430)],   # through the middle
        [(470, 300), (500, 360), (560, 430), (600, 520), (590, 640), (540, 790)],                 # from the left obelisk
        [(1330, 330), (1240, 380), (1120, 440), (980, 500), (860, 600), (820, 790)],             # from the tribute stone
        [(-40, 420), (120, 450), (260, 500), (330, 580), (300, 700), (220, 800)],                 # left edge, big
        [(1420, 620), (1260, 640), (1100, 690), (980, 760), (940, 800)],                          # right corner, big
    ]
    root_mask = np.zeros((H, W), bool)
    ri = Image.fromarray(canvas_np.clip(0, 255).astype(np.uint8))
    rd = ImageDraw.Draw(ri)
    for pts in roots:
        P = np.array(pts, float)
        t = np.linspace(0, 1, 400)
        seg = np.interp(t * (len(P) - 1), np.arange(len(P)), np.arange(len(P)))
        X = np.interp(seg, np.arange(len(P)), P[:, 0])
        Y = np.interp(seg, np.arange(len(P)), P[:, 1])
        for x, y in zip(X, Y):
            if y < Y0 - 4:
                continue
            w = 3 + 22 * depth(y) ** 1.2
            hid = cover[int(np.clip(y, 0, H - 1)), int(np.clip(x, 0, W - 1))] > 0.55   # under sand: a sand ridge
            top = (226, 192, 150) if hid else (112, 82, 62)
            body = (196, 156, 116) if hid else (78, 56, 44)
            shade = (150, 110, 84) if hid else (46, 32, 28)
            rd.ellipse((x - w, y - w * 0.45, x + w, y + w * 0.45), fill=body)
            rd.ellipse((x - w * 0.8, y - w * 0.45, x + w * 0.4, y - w * 0.1), fill=top)
            rd.ellipse((x - w * 0.2, y + w * 0.05, x + w * 1.0, y + w * 0.55), fill=shade)
            m = Image.new("L", (W, H), 0)
        mm = Image.new("L", (W, H), 0)
        md = ImageDraw.Draw(mm)
        for x, y in zip(X, Y):
            if y >= Y0 - 4:
                w = 3 + 22 * depth(y) ** 1.2
                md.ellipse((x - w, y - w * 0.5, x + w, y + w * 0.6), fill=255)
        root_mask |= np.asarray(mm) > 0
    canvas_np = np.asarray(ri).astype(np.int32)
    # the frame: bottom 80 px and side 150 px darker, in two steps
    edge = np.zeros((H, W))
    edge[yy > H - 80] += 1
    edge[(xx < 150) | (xx > W - 150)] += 1
    edge[yy > H - 40] += 0.5
    k = 1 - 0.13 * np.minimum(edge, 2)
    canvas_np[floor] = (canvas_np[floor] * k[floor][:, None]).astype(np.int32)
    canvas_np[~floor] = still[~floor]
    Image.fromarray(canvas_np.clip(0, 255).astype(np.uint8)).save(OUT / "block.png")
    np.savez_compressed(OUT / "masks.npz", roots=root_mask, slabs=slab_mask, shadow=shadow, light=light)
    print("block written; root px %d, slab px %d, shadow px %d" % (root_mask.sum(), slab_mask.sum(), shadow.sum()))


PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You paint finished battle stage backgrounds: side view arenas where two small squads fight on the open ground. Crisp, readable pixel art with clean edges and a limited palette.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is this stage with its floor blocked in as flat shapes; the black bands at the top and bottom are not part of the stage, leave them plain black. Keep everything above the floor exactly as it is: the sky, the eclipse, the sun boats, the ridge, the gate, the obelisks, the wall, the caravan, the banners, the tents and the tribute, in the same places, sizes and colours. Paint the floor as finished pixel art, keeping every shape of the block in where it is: this is the composition, you are finishing it.

The floor is the old processional road that runs out of the Tribute Gate toward us: worn sandstone slabs of a causeway, half swallowed by drifted sand, some heaved and tilted by giant roots. The roots are what bound this land: long, thick, half buried roots that run as low ridges of sand with the dark ash brown bark showing only where the sand has slid off, with knots and tapering ends, thin and flat far away near the wall and thick and close at the bottom of the picture. Every slab, root and ridge reads as a lit form: its left and far side catch the cool low dawn light from the left, its right and near side fall into a violet shadow. There are no crack lines and nothing drawn as a line or an outline: forms read by light and shadow only. A worn sun disc of dark bronze and sandstone is set into the slabs in the middle of the road, where the two squads meet, half covered by a drift and crossed by a root. Two shallow drag ruts of the tribute sledges run to the gate. The gate and the obelisks throw long soft violet shadows to the right across the far floor, and the braziers throw small warm pools of light on the sand around them. The middle of the floor stays calm and muted, a narrow range of mid tones, so small fighters standing on it read clearly; the bottom edge and the far left and right edges are darker and busier and frame the fight. Texture is small and tight near the wall and larger and chunkier toward the bottom. Nothing stands on the floor and there are no people.

Crisp pixel art in a late 16 bit console style, hard pixel edges, flat colour clusters of two to four shades per material, no painterly brushwork, no soft gradients, no lettering.

When the image is saved, reply with only its full file path."""


def paint():
    st = Image.open(OUT / "block.png").convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    T.OUT = OUT
    g.save(OUT / "guide.png")
    Image.open(STILL).convert("RGB").save(OUT / "style_camp.png")
    T.IDEAS = {1: ("PASS 2 A", ""), 2: ("PASS 2 B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    font = ImageFont.truetype("arialbd.ttf", 30)
    b, m = T.fighters()
    tiles = []
    blk = np.asarray(Image.open(OUT / "block.png").convert("RGB")).copy()
    blk[m] = b[m]
    tiles.append(("BLOCK IN", blk))
    for n in T.IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            a = T.crop(n)
            tiles.append(("%s" % T.IDEAS[n][0], a))
            grey = (a @ np.array([0.30, 0.59, 0.11])).clip(0, 255).astype(np.uint8)
            tiles.append(("%s GREY" % T.IDEAS[n][0], np.repeat(grey[..., None], 3, 2)))
    sh = Image.new("RGB", (W + 12, (H // 2 + 12) * ((len(tiles) + 1) // 2)), (255, 255, 255))
    for k, (lab, t) in enumerate(tiles):
        x, y = (k % 2) * (W // 2 + 12), (k // 2) * (H // 2 + 12)
        sh.paste(Image.fromarray(t.astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS), (x, y))
        d = ImageDraw.Draw(sh)
        d.rectangle((x, y, x + 20 + d.textlength(lab, font=font), y + 40), fill=(0, 0, 0))
        d.text((x + 10, y + 4), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    # value numbers: the fight band against the frame
    for n in T.IDEAS:
        p = OUT / ("take_%d.png" % n)
        if p.exists():
            a = np.asarray(Image.open(p).convert("RGB")).astype(float)
            L = a @ np.array([0.30, 0.59, 0.11])
            mid, frame = L[380:680, 200:1176], np.concatenate([L[H - 80:].ravel(), L[Y0:, :150].ravel()])
            print("take %d: fight band luminance mean %.0f, spread (std) %.1f; frame mean %.0f" %
                  (n, mid.mean(), mid.std(), frame.mean()))


TY0 = 256                                    # floor tiles: y 256..768, three across
TX = [0, 432, 864]
TS = 512


def tiles(n):
    still = np.asarray(Image.open(STILL).convert("RGB")).astype(np.int32)
    take = np.asarray(Image.open(OUT / ("take_%d.png" % n)).convert("RGB")).astype(np.int32)
    comp = still.copy()
    comp[Y0:] = take[Y0:]                    # the painted floor under the still's upper stage
    Image.fromarray(comp.astype(np.uint8)).save(OUT / "comp_in.png")
    big = Image.fromarray(comp.astype(np.uint8)).resize((W * 2, H * 2), Image.LANCZOS)
    (OUT / "tiles_in").mkdir(exist_ok=True)
    (OUT / "tiles_out").mkdir(exist_ok=True)
    for c, x in enumerate(TX):
        big.crop((2 * x, 2 * TY0, 2 * (x + TS), 2 * (TY0 + TS))).save(OUT / "tiles_in" / ("f%d.png" % c))
    (OUT / "picked.txt").write_text(str(n))
    print("tiles for take %d written" % n)


def stitch():
    import s1_pixel as P
    t = [np.asarray(Image.open(OUT / "tiles_out" / ("f%d.png" % c)).convert("RGB").resize((TS, TS), Image.NEAREST))
         .astype(np.int32) for c in range(3)]
    row = t[0]
    for c in range(1, 3):
        ov = TX[c - 1] + TS - TX[c]
        row, k = P.join_across(row, t[c], ov)
        print("floor seam %d: cost %.0f" % (c, k))
    still = np.asarray(Image.open(STILL).convert("RGB")).astype(np.int32)
    # seam the floor strip into the still under the wall: a cheapest path through rows 262..300
    band0, band1 = 262 - TY0, 300 - TY0
    a = still[262:300].transpose(1, 0, 2)
    b = row[band0:band1].transpose(1, 0, 2)
    path, k = P.seam_cols(a, b)
    out = still.copy()
    for x in range(W):
        cut = 262 + int(path[x])
        out[cut:, x] = row[cut - TY0:, x]
    print("wall seam cost %.0f; colours %d" % (k, len(np.unique(out.reshape(-1, 3), axis=0))))
    Image.fromarray(out.astype(np.uint8)).save(HERE / "pixel" / "stage1_px_v4.png")
    b2, m = T.fighters()
    f = out.copy()
    f[m] = b2[m]
    g = (f @ np.array([0.30, 0.59, 0.11])).clip(0, 255).astype(np.uint8)
    old = np.asarray(Image.open(STILL).convert("RGB")).copy()
    old[m] = b2[m]
    sh = Image.new("RGB", (W, 3 * H + 24), (255, 255, 255))
    sh.paste(Image.fromarray(old.astype(np.uint8)), (0, 0))
    sh.paste(Image.fromarray(f.astype(np.uint8)), (0, H + 12))
    sh.paste(Image.fromarray(np.repeat(g[..., None], 3, 2)), (0, 2 * H + 24))
    sh.save(OUT / "compare_v4.png")
    L = out @ np.array([0.30, 0.59, 0.11])
    print("v4 fight band luminance mean %.0f, spread %.1f; frame mean %.0f" % (
        L[380:680, 200:1176].mean(), L[380:680, 200:1176].std(),
        np.concatenate([L[H - 80:].ravel(), L[Y0:, :150].ravel()]).mean()))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "block":
        block()
    elif cmd == "paint":
        paint()
    elif cmd == "tiles":
        tiles(int(sys.argv[2]))
    else:
        stitch()
