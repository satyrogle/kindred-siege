"""Bloodridge stage 2, layer 1, done the way stage 1's floor was (s7_floor.py): planned first around the fighters, then
painted over the plan. Jacob, 19 Nov 2026, on s30's three free floors: "if youre going to make something good do a
good job bro not this shit bro", then "go" to: plan at the real fighter scale with all 12 test fighter spots kept
clear; the old road's half buried slabs down the clear lane between the middle columns to the cave; the ambush at the
sides (the toppled reed wagon in the near left corner, no taller than a fighter, jars and chests spilling toward the
edge; dropped shields and a torn sun banner in the near right corner); forest litter and canopy shadows framing the
edges; stage 1's floor rules (lit forms, not crack lines; finer texture far; a muted middle; darker busier edges;
scenery shadows across the floor); two GPT paints over the plan, each checked with the fighters on before sending.
python s31_st2_floor4.py block    -> st2/floor4/block.png, block_fight.png, keepout.png
python s31_st2_floor4.py paint    -> st2/floor4/take_1.png, take_2.png, sheet.png (block, takes, greys), audit.txt"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s1_motion as MO
import s22_stage2e as S22

ST2 = HERE / "st2"
OUT = ST2 / "floor4"
OUT.mkdir(parents=True, exist_ok=True)
STILL = ST2 / "stage2_px.png"
S1 = HERE / "pixel" / "stage1_px_v8.png"
W, H = 1376, 768
Y0 = 364                                  # the foot of the tree line
VP = (690, 300)                           # the cave mouth: the road runs to it
LANE = 714                                # the clear lane between the middle fighter columns (641 .. 787)
RNG = np.random.default_rng(1119)
LUMW = np.array([0.30, 0.59, 0.11])
YY, XX = np.mgrid[0:H, 0:W]


def depth(y):
    return np.clip((np.asarray(y, float) - Y0) / (H - Y0), 0, 1)


def smooth_noise(shape, scale, seed):
    r = np.random.default_rng(seed)
    g = r.random((shape[0] // scale + 3, shape[1] // scale + 3))
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((shape[1] + 3 * scale, shape[0] + 3 * scale), Image.BICUBIC)
    return np.asarray(im).astype(float)[:shape[0], :shape[1]] / 255.0


def keepout():
    """Every test fighter's body box, grown 14 px to the sides and down past the feet: nothing stands there."""
    b, m = T.fighters()
    ko = np.zeros((H, W), bool)
    boxes = []
    for ys, xs in MO.components(m, 200):
        x0, x1, y0, y1 = xs.min() - 14, xs.max() + 14, ys.min() - 6, ys.max() + 14
        ko[max(0, y0):min(H, y1), max(0, x0):min(W, x1)] = True
        boxes.append((int(x0), int(y0), int(x1), int(y1)))
    ko[375:402, 300:362] = True                    # the fox's burrow
    return ko, boxes, (b, m)


def lit_form(d, poly, base, light=(26, 22, 16), dark=(-60, -58, -40)):
    """A flat shape with a lit far edge and a shadowed near edge (backlit evening: the near faces are in shade)."""
    d.polygon(poly, fill=tuple(int(v) for v in base))
    up = tuple(int(np.clip(base[i] + light[i], 0, 255)) for i in range(3))
    dn = tuple(int(np.clip(base[i] + dark[i], 0, 255)) for i in range(3))
    n = len(poly)
    for i in range(n):
        a, c = poly[i], poly[(i + 1) % n]
        far = (a[1] + c[1]) / 2 < sum(p[1] for p in poly) / n
        d.line([a, c], fill=up if far else dn, width=2)


def ellipse_form(d, cx, cy, rx, ry, base, light=(30, 26, 18), dark=(-62, -60, -44)):
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=tuple(int(np.clip(v + dark[i], 0, 255))
                                                               for i, v in enumerate(base)))
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry * 0.55), fill=tuple(int(v) for v in base))
    d.ellipse((cx - rx * 0.7, cy - ry, cx + rx * 0.5, cy - ry * 0.35),
              fill=tuple(int(np.clip(v + light[i], 0, 255)) for i, v in enumerate(base)))


def frond(d, x0, y0, x1, y1, col):
    """A fallen dry palm frond lying flat: a spine and short leaflets both sides."""
    n = 14
    for k in range(n + 1):
        t = k / n
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        L = 9 * np.sin(np.pi * min(1, t * 1.2)) + 2
        d.line([(x, y), (x - L * 0.6, y - L * 0.5)], fill=col, width=2)
        d.line([(x, y), (x + L * 0.2, y + L * 0.5)], fill=tuple(max(0, c - 40) for c in col), width=2)
    d.line([(x0, y0), (x1, y1)], fill=tuple(max(0, c - 55) for c in col), width=2)


def block():
    still = np.asarray(Image.open(STILL).convert("RGB")).astype(np.int32)
    ko, boxes, _ = keepout()
    floor = YY >= Y0
    fl = still[Y0 + 10:H - 10, 300:1080].reshape(-1, 3).astype(float)
    lum = fl @ LUMW
    sand_far = fl[(lum > np.percentile(lum, 60)) & (lum < np.percentile(lum, 80))].mean(0)
    sand_near = fl[(lum > np.percentile(lum, 35)) & (lum < np.percentile(lum, 55))].mean(0)
    d_ = depth(YY)
    sand = sand_far[None, None] * (1 - d_[..., None]) + sand_near[None, None] * d_[..., None]
    n = smooth_noise((H, W), 44, 7)
    sand += ((n - 0.5) * 14)[..., None]
    img = still.copy()
    img[floor] = sand[floor].astype(np.int32)
    canvas = Image.fromarray(img.clip(0, 255).astype(np.uint8))
    dr = ImageDraw.Draw(canvas)
    report = []
    # sand drifts across the open sand, under the road: crescent ridges, a lit band on the far side of the crest and
    # a violet shadow band below it (lit forms, never lines), bigger near; drawn before everything else on the floor
    drift_rng = np.random.default_rng(77)
    for _ in range(22):
        y = Y0 + 24 + (H - Y0 - 50) * drift_rng.random() ** 0.8
        dd = float(depth(y))
        x0 = drift_rng.uniform(-100, W - 100)
        ln = 140 + 300 * dd
        amp = 4 + 12 * dd
        th = 2 + 5 * dd
        t = np.linspace(0, 1, 40)
        cx_, cy_ = x0 + ln * t, y - amp * np.sin(np.pi * t)
        tl, ts = th * np.sin(np.pi * t), 1.7 * th * np.sin(np.pi * t)
        lit_c = tuple(int(min(255, v + 18)) for v in sand_far)
        sh_c = tuple(int(v * 0.88) for v in (sand_near * 0.5 + sand_far * 0.5))
        top = list(zip(cx_, cy_))
        mid = list(zip(cx_, cy_ + tl))
        low = list(zip(cx_, cy_ + tl + ts))
        dr.polygon(mid + low[::-1], fill=sh_c)
        dr.polygon(top + mid[::-1], fill=lit_c)
    # 1 the old road: half buried slabs in the clear lane, rows growing toward us, converging on the cave
    ys = [Y0 + 4 + (H - Y0) * (k / 9.0) ** 1.6 for k in range(10)]
    cover = smooth_noise((H, W), 50, 13)
    slab = (176, 148, 116)
    nslab = 0
    for i in range(len(ys) - 1):
        ya, yb = ys[i], ys[i + 1]
        half_a, half_b = 30 + 124 * depth(ya), 30 + 124 * depth(yb)   # a causeway as wide as stage 1's
        ca = VP[0] + (LANE - VP[0]) * depth(ya)
        cb = VP[0] + (LANE - VP[0]) * depth(yb)
        cols = 4 if i < 3 else 6
        off = 0.5 if i % 2 else 0.0
        for c in range(cols):
            u0, u1 = (c + off) / cols, (c + 1 + off) / cols
            if u1 > 1.0:
                continue
            xa0, xa1 = ca - half_a + 2 * half_a * u0, ca - half_a + 2 * half_a * u1
            xb0, xb1 = cb - half_b + 2 * half_b * u0, cb - half_b + 2 * half_b * u1
            cx, cy = (xa0 + xa1 + xb0 + xb1) / 4, (ya + yb) / 2
            edge = abs(u0 + u1 - 1)                                   # 0 in the middle of the road, 1 at its sides
            if cover[int(cy), int(cx)] < 0.12 + 0.36 * edge:
                continue                                              # buried under drifted sand
            g = 2 + 3 * depth(cy)
            poly = [(xa0 + g, ya + 1), (xa1 - g, ya + 1), (xb1 - g, yb - 2), (xb0 + g, yb - 2)]
            tone = RNG.integers(-10, 10)
            lit_form(dr, poly, (slab[0] + tone, slab[1] + tone, slab[2] + tone))
            nslab += 1
    report.append("road: %d slabs in the lane" % nslab)
    # drag ruts along the road's sides, to the cave
    for side in (-1, 1):
        for y in range(Y0 + 2, H, 2):
            x = VP[0] + (LANE - VP[0]) * depth(y) + side * (24 + 96 * depth(y))
            w = 2 + 6 * depth(y)
            dr.line([(x - w, y), (x + w, y)], fill=(int(sand_near[0] - 28), int(sand_near[1] - 34),
                                                  int(sand_near[2] - 30)), width=2)
            dr.point([(x - w, y - 1)], fill=(int(min(255, sand_far[0] + 26)), int(min(255, sand_far[1] + 22)),
                                             int(min(255, sand_far[2] + 18))))
    pre = np.asarray(canvas).astype(np.int32).copy()     # the floor before the props: clearing goes back to it
    # 2 the near left: the toppled reed wagon (its canopy drum on its side, the bed, a wheel up, a wheel broken flat),
    #   behind the near palm trunk, left of the leader; jars and chests spilling down toward the bottom left
    reed, wood, bronze, clay = (196, 162, 104), (118, 78, 50), (156, 116, 62), (172, 92, 60)
    wx0, wy0, wx1, wy1 = 30, 492, 180, 586                        # the drum, lying on its side
    dr.rounded_rectangle((wx0, wy0 + 30, wx1, wy1), radius=34, fill=tuple(c - 40 for c in reed))
    dr.rounded_rectangle((wx0, wy0, wx1, wy1 - 26), radius=34, fill=reed)
    for k in range(9):                                             # woven reed bands
        x = wx0 + 12 + k * 16
        dr.line([(x, wy0 + 6), (x - 6, wy1 - 6)], fill=tuple(c - 36 for c in reed), width=2)
    dr.ellipse((wx1 - 34, wy0 + 6, wx1 + 6, wy1 - 4), fill=(52, 34, 30))      # the open end, dark inside
    lit_form(dr, [(wx0 + 6, wy1 - 4), (wx1 - 10, wy1 - 4), (wx1 - 20, wy1 + 12), (wx0 + 14, wy1 + 12)], wood)
    cx, cy, r = wx0 + 34, wy0 - 6, 24                              # a wheel sticking up off the top
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=wood, width=5)
    for a in np.linspace(0, np.pi, 5):
        dr.line([(cx, cy), (cx + r * np.cos(a), cy - r * np.sin(a))], fill=wood, width=3)
    ellipse_form(dr, 150, 612, 26, 7, wood)                        # the broken wheel lying flat
    for (x, y, kind) in ((120, 600, "jar"), (146, 622, "chest"), (172, 606, "jar"), (106, 632, "chest"),
                         (178, 640, "jar"), (88, 612, "jar")):
        if kind == "jar":
            ellipse_form(dr, x, y, 8, 10, clay)
        else:
            lit_form(dr, [(x - 12, y - 6), (x + 12, y - 6), (x + 12, y + 8), (x - 12, y + 8)], bronze)
    for (x0, y0, x1, y1) in ((70, 650, 150, 668), (40, 690, 120, 702)):       # rolled carpets, flat
        ellipse_form(dr, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, (150, 52, 46))
    # 3 the near right: dropped shields, a broken spear, the torn sun banner, between the fighters and the palm
    for (x, y, rx, ry) in ((1262, 470, 18, 6), (1100, 714, 24, 8), (1250, 640, 22, 7)):
        ellipse_form(dr, x, y, rx, ry, bronze)
        dr.ellipse((x - rx * 0.4, y - ry * 0.4, x + rx * 0.4, y + ry * 0.4), fill=(150, 40, 36))
    dr.line([(1226, 540), (1306, 520)], fill=wood, width=3)
    dr.line([(1306, 520), (1318, 516)], fill=bronze, width=4)
    dr.line([(1070, 742), (1150, 752)], fill=wood, width=3)
    lit_form(dr, [(1232, 566), (1300, 556), (1310, 590), (1270, 604), (1240, 596)], (140, 46, 40))
    ellipse_form(dr, 1272, 580, 9, 5, (196, 150, 70))              # the sun disc on the banner
    # spent arrows stuck in the sand at the sides
    for (x, y) in ((92, 420), (160, 448), (1236, 430), (1296, 492), (348, 728), (1060, 600), (500, 380),
                   (930, 386)):
        dr.line([(x, y), (x + 8, y - 14)], fill=(150, 112, 74), width=2)
        dr.line([(x + 6, y - 11), (x + 9, y - 16)], fill=(150, 34, 34), width=3)
    # 4 forest litter: fallen fronds and pink petal drifts along the far edge, the sides and the bottom
    frond_col = (170, 150, 96)
    for (x0, y0, x1, y1) in ((60, 384, 150, 392), (200, 396, 300, 386), (470, 380, 540, 386), (880, 384, 960, 380),
                             (1100, 388, 1190, 396), (1220, 380, 1300, 388), (200, 744, 330, 752),
                             (420, 750, 520, 744), (880, 748, 980, 756), (1090, 760, 1180, 750), (1238, 520, 1300, 506)):
        frond(dr, x0, y0, x1, y1, frond_col)
    pink = (214, 106, 128)
    for _ in range(520):
        side = RNG.random()
        if side < 0.35:
            x, y = RNG.uniform(0, W), RNG.uniform(Y0 + 2, Y0 + 30)
        elif side < 0.6:
            x, y = RNG.uniform(0, W), RNG.uniform(H - 46, H - 2)
        elif side < 0.8:
            x, y = RNG.uniform(0, 130), RNG.uniform(Y0, H)
        else:
            x, y = RNG.uniform(W - 130, W), RNG.uniform(Y0, H)
        dr.rectangle((x, y, x + 1, y + 1), fill=pink if RNG.random() < 0.7 else (240, 170, 180))
    for (x, y, rx, ry) in ((40, 440, 16, 8), (1330, 456, 18, 8), (260, 386, 12, 5), (1150, 386, 12, 5),
                           (40, 748, 22, 9), (1236, 752, 18, 8)):
        ellipse_form(dr, x, y, rx, ry, (160, 118, 88))             # weathered sandstone rocks
    canvas_np = np.asarray(canvas).astype(np.int32)
    # the clear spots stay clear: whatever the props drew inside a fighter's spot goes back to the plain floor
    cleared = ko & floor & (np.abs(canvas_np - pre).sum(2) > 0)
    canvas_np[cleared] = pre[cleared]
    report.append("props cleared off fighter spots: %d px" % int(cleared.sum()))
    # 5 canopy shadows: dappled violet shade falling forward from the tree line, and long tree shadows
    # (19 Nov look: big blobs read as camouflage; now small leaf shadows, only close under the trees)
    shade = smooth_noise((H, W), 9, 21)
    reach = Y0 + 18 + 44 * smooth_noise((H, W), 90, 3)
    dapple = floor & (YY < reach) & (shade > 0.56)
    canvas_np[dapple] = (canvas_np[dapple] * np.array([0.86, 0.82, 0.90])).astype(np.int32)
    for x0 in (40, 270, 520, 930, 1050, 1290):                    # the palms' long shadows toward us
        sh = Image.new("L", (W, H), 0)
        ImageDraw.Draw(sh).polygon([(x0 - 10, Y0), (x0 + 10, Y0), (x0 + 30 + 0.12 * (x0 - VP[0]), Y0 + 150),
                                    (x0 + 6 + 0.12 * (x0 - VP[0]), Y0 + 150)], fill=255)
        m = (np.asarray(sh) > 0) & floor
        canvas_np[m] = (canvas_np[m] * np.array([0.84, 0.80, 0.90])).astype(np.int32)
    # 6 the frame: the bottom and the far left and right darker in two steps
    edge = np.zeros((H, W))
    edge[YY > H - 70] += 1
    edge[(XX < 140) | (XX > W - 140)] += 1
    edge[YY > H - 34] += 0.5
    k = 1 - 0.12 * np.minimum(edge, 2)
    canvas_np[floor] = (canvas_np[floor] * k[floor][:, None]).astype(np.int32)
    canvas_np[~floor] = still[~floor]
    # the near corner palms and tamarisk are the stage's own (their sway loops were cut from them): put them back
    import s26_st2_live as L
    near = L.dil(L.setup()["near"], 1)
    canvas_np[near] = still[near]
    report.append("near corners kept: %d px" % int(near.sum()))
    Image.fromarray(canvas_np.clip(0, 255).astype(np.uint8)).save(OUT / "block.png")
    b, m = T.fighters()
    f = canvas_np.copy()
    f[m] = b[m]
    Image.fromarray(f.clip(0, 255).astype(np.uint8)).save(OUT / "block_fight.png")
    kv = (canvas_np * 0.5).astype(np.int32)
    kv[ko] = (kv[ko] + np.array([0, 90, 0])).clip(0, 255)
    kv[m] = b[m]
    Image.fromarray(kv.clip(0, 255).astype(np.uint8)).save(OUT / "keepout.png")
    (OUT / "block_report.txt").write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))


PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You paint finished battle stage backgrounds: side view arenas where two small squads fight on the open ground. Crisp, readable pixel art with clean edges and a limited palette.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is this stage with its floor blocked in as flat shapes; the black bands at the top and bottom of both images are not part of them, leave them plain black. Keep everything above the floor exactly as it is: the sky, the eclipse, the citadel, the red canyon cliffs and the cave mouth, the thorn trees with their skulls and bandages, the palms, the pink tamarisk and the hooded figures, and the palms and tamarisk at the near left and near right corners, in the same places, sizes and colours. Paint the floor as finished pixel art, keeping every shape of the block in exactly where it is and the size it is: this is the composition, you are finishing it, adding nothing big and moving nothing.

The place: a small desert forest on the old road from the border gate to the cave in the canyon, where a caravan was ambushed. The floor is drifted sand in the warm red evening light. The old road runs from the bottom of the picture to the cave mouth: worn sandstone slabs of a causeway, cracked, tilted and half swallowed by the sand, with two shallow cart ruts at its sides. At the near left, behind the palm trunk, a covered wagon of woven reeds lies toppled on its side, one wheel sticking up and one broken flat on the sand, its clay jars, bronze tribute chests and rolled red carpets spilled down onto the sand. At the near right lie the ambush's leavings: dropped round bronze shields with a red sun disc, a broken spear and a torn sun banner. A few spent arrows with dark red feathers stick out of the sand at the sides. Fallen dry palm fronds, pink tamarisk petals and weathered sandstone rocks gather along the far edge, the sides and the bottom. The trees cast dappled violet shade forward over the far floor and long thin shadows toward us.

Every slab, prop and rock reads as a lit form: its far side catches the low red light, its near side falls into violet shadow, and there are no crack lines and nothing drawn as a thin line. The middle of the floor stays calm and muted, a narrow range of mid tones, because small dark fighters stand there in three rows and must read clearly; the bottom edge and the far left and right edges are darker and busier and frame the fight. Texture is small and tight near the far edge and larger and chunkier toward the bottom. No dust and no fog.

Crisp pixel art in a late 16 bit console style, the same pixel size and outline style as image 2, hard pixel edges, flat colour clusters of two to four shades per material, no painterly brushwork, no soft gradients, no lettering, and no people other than the hooded figures already there.

When the image is saved, reply with only its full file path."""


def audit_one(a, b, m, ko):
    """Each fighter against the floor ring right around it: luminance contrast and how busy the ring is."""
    out = []
    L = a.astype(float) @ LUMW
    Lb = b.astype(float) @ LUMW
    for ys, xs in MO.components(m, 200):
        fm = np.zeros((H, W), bool)
        fm[ys, xs] = True
        ring = MO.dilate(fm, 8) & ~MO.dilate(fm, 2)
        out.append((abs(Lb[fm].mean() - L[ring].mean()), L[ring].std()))
    return np.array(out)


def paint():
    ko, boxes, (b, m) = keepout()
    st = Image.open(OUT / "block.png").convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    T.OUT = S22.OUT = OUT
    g.save(OUT / "guide.png")
    S22.band(S1).save(OUT / "style_camp.png")
    T.IDEAS = {1: ("PAINT A", ""), 2: ("PAINT B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    rep = []
    s1 = np.asarray(Image.open(S1).convert("RGB")).astype(float)
    a1 = audit_one(s1, b, m, ko)
    rep.append("stage 1 (accepted): fighter contrast min %.0f mean %.0f; ring busyness mean %.1f"
               % (a1[:, 0].min(), a1[:, 0].mean(), a1[:, 1].mean()))
    blk = np.asarray(Image.open(OUT / "block.png").convert("RGB")).astype(float)
    tiles = [("BLOCK IN", np.asarray(Image.open(OUT / "block_fight.png").convert("RGB")))]
    for n in T.IDEAS:
        if not (OUT / ("paint_%d.png" % n)).exists():
            continue
        S22.crop(n)
        a = np.asarray(Image.open(OUT / ("take_%d.png" % n)).convert("RGB")).astype(float)
        r = audit_one(a, b, m, ko)
        drift = np.abs(a - blk).sum(2)
        rep.append("take %d: fighter contrast min %.0f mean %.0f; ring busyness mean %.1f; drift from the block on the "
                   "floor %.0f, inside fighter spots %.0f" % (n, r[:, 0].min(), r[:, 0].mean(), r[:, 1].mean(),
                                                             drift[YY >= Y0].mean(), drift[ko & (YY >= Y0)].mean()))
        f = a.copy()
        f[m] = b[m]
        tiles.append(("TAKE %d" % n, f.astype(np.uint8)))
        grey = np.asarray(Image.fromarray(f.astype(np.uint8)).convert("L").filter(ImageFilter.GaussianBlur(3)))
        tiles.append(("TAKE %d SQUINT" % n, np.repeat(grey[..., None], 3, 2)))
    font = ImageFont.truetype("arialbd.ttf", 30)
    sh = Image.new("RGB", (W + 12, (H // 2 + 12) * ((len(tiles) + 1) // 2)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    for k, (lab, t) in enumerate(tiles):
        x, y = (k % 2) * (W // 2 + 12), (k // 2) * (H // 2 + 12)
        sh.paste(Image.fromarray(t.astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + 20 + d.textlength(lab, font=font), y + 40), fill=(0, 0, 0))
        d.text((x + 10, y + 4), lab, fill=(255, 230, 120), font=font)
    sh.save(OUT / "sheet.png")
    (OUT / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


TY0, TX, TS = 256, [0, 432, 864], 512
SEAM = (364, 392)


def tiles(n):
    """The picked take at 2x in three 512 x 512 floor tiles for PixelLab (1 generation each)."""
    take = Image.open(OUT / ("take_%d.png" % n)).convert("RGB").resize((W * 2, H * 2), Image.LANCZOS)
    (OUT / "tiles_in").mkdir(exist_ok=True)
    (OUT / "tiles_out").mkdir(exist_ok=True)
    for c, x in enumerate(TX):
        take.crop((2 * x, 2 * TY0, 2 * (x + TS), 2 * (TY0 + TS))).save(OUT / "tiles_in" / ("f%d.png" % c))
    (OUT / "take_used.txt").write_text(str(n), encoding="utf-8")
    print("tiles written from take %d" % n)


def build():
    """Stitch the pixel floor in under the tree line; the near corner palms and tamarisk go back as the stage's own
    pixels (their mask, from the old stage, is saved for the layers: st2/near_mask.npy); no palette snap this time,
    the new floor keeps its own colours. -> st2/stage2_px_v3.png, stage2_px_v3_fight.png, floor4/compare.png"""
    import s1_pixel as P
    import s26_st2_live as L
    S = np.asarray(Image.open(STILL).convert("RGB")).astype(np.int32)
    t = [np.asarray(Image.open(OUT / "tiles_out" / ("f%d.png" % c)).convert("RGB")
                    .resize((TS, TS), Image.NEAREST)).astype(np.int32) for c in range(3)]
    row = t[0]
    for c in range(1, 3):
        row, _ = P.join_across(row, t[c], TX[c - 1] + TS - TX[c])
    a = S[SEAM[0]:SEAM[1]].transpose(1, 0, 2)
    b = row[SEAM[0] - TY0:SEAM[1] - TY0].transpose(1, 0, 2)
    path, cost = P.seam_cols(a, b)
    out = S.copy()
    for x in range(W):
        cut = SEAM[0] + int(path[x])
        out[cut:, x] = row[cut - TY0:, x]
    L.PXS = STILL
    near = L.setup()["near"]
    np.save(ST2 / "near_mask.npy", near)
    keep = L.dil(near, 1)
    out[keep] = S[keep]
    o8 = out.clip(0, 255).astype(np.uint8)
    Image.fromarray(o8).save(ST2 / "stage2_px_v3.png")
    b_, m = T.fighters()
    f = o8.copy()
    f[m] = b_[m]
    Image.fromarray(f).save(ST2 / "stage2_px_v3_fight.png")
    take = np.asarray(Image.open(OUT / ("take_%s_fight.png" % (OUT / "take_used.txt").read_text().strip()))
                      .convert("RGB"))
    sh = Image.new("RGB", (W, 2 * H + 12), (255, 255, 255))
    sh.paste(Image.fromarray(take), (0, 0))
    sh.paste(Image.fromarray(f), (0, H + 12))
    sh.save(OUT / "compare.png")
    print("seam cost %.0f; near px kept %d; written %s" % (cost, int(keep.sum()), ST2 / "stage2_px_v3.png"))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "tiles":
        tiles(int(sys.argv[2]))
    else:
        {"block": block, "paint": paint, "build": build}[cmd]()
