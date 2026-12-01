"""Bloodridge stage 1: the floor painted twice so the layers line up by construction (Jacob, 18 Nov 2026: "go").
Cutting roots by colour kept failing (roots, slab shadows and shaded sand share colours). Instead:
  noroots  GPT repaints the stage's floor with the roots gone (slabs and sand where they were), PixelLab makes it pixel art
  furrows  GPT repaints it with the roots ripped out, open furrows left where each one lay
The roots layer is where the stage (v6) and the noroots floor differ strongly; the spent layer is the furrows floor
inside that mask; the base is the noroots floor. Props come from v3 inside tight boxes (no old sand rectangle).
python s10_twice.py paint            -> twice/take_noroots.png, take_furrows.png
python s10_twice.py tiles            -> twice/tiles_in/<name>_f<c>.png (2 x 3 tiles for PixelLab, 6 generations)
python s10_twice.py build            -> twice/tiles_out stitched; layers3/ (base, roots, spent, props, notes, sheet);
                                        pixel/stage1_px_v7.png; the loop in cycle8/"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s1_motion as MO
import s8_v5 as S8
import s9_layers as S9

OUT, LAY, PX = HERE / "twice", HERE / "layers3", HERE / "pixel"
OUT.mkdir(exist_ok=True)
LAY.mkdir(exist_ok=True)
W, H, Y0 = 1376, 768, 296
TY0, TX, TS = 256, [0, 432, 864], 512
LUMW = S8.LUMW
YY, XX = S8.YY, S8.XX
V6 = PX / "stage1_px_v6.png"
NAMES = ["noroots", "furrows"]
COMMON = """You are the lead pixel artist on a dark fantasy pixel art game. You edit finished battle stage backgrounds.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the stage as it is now; the black bands at the top and bottom are not part of it, leave them plain black. Keep EVERYTHING in image 1 exactly as it is, the same places, shapes, sizes, colours and pixel style: the sky, the gate, the wall, the slabs of the causeway, the sun disc in the road, the drag ruts, the drifts and ripples of sand, the long shadows, the light pools, the broken pylon block, the near braziers, the blocks and jars at the bottom corners and the tribute heap. Change only this:

"""
EDITS = {
    "noroots": "Remove every root from the floor. Where a root lay, there is now the sand, or the slab, that would be "
               "under it, continuing the texture, ripples and light around it so no trace of the root is left. Nothing "
               "else changes.",
    "furrows": "The roots have just been ripped up out of the ground and are gone. Where each root lay there is now an "
               "open furrow in the sand following its exact path: a trench with a dark shadowed inside, a lit near lip of "
               "sand, loose sand spilling into it, and torn slab edges where a root heaved a slab. Same width as the root "
               "was. Nothing else changes.",
}
TAIL = """

Crisp pixel art in a late 16 bit console style, the same pixel size as image 1, hard pixel edges, no lines or outlines, no lettering, no people.

When the image is saved, reply with only its full file path."""
PROP_BOXES = [(100, 315, 180, 395), (0, 375, 40, 525), (1335, 330, W, 525), (0, 705, 140, H), (1270, 650, W, H),
              (1130, 195, 1300, 335), (1290, 185, 1356, 345), (380, 250, 470, 320), (0, 262, W, 300)]


def paint():
    T.OUT = OUT
    st = Image.open(V6).convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    g.save(OUT / "guide.png")
    Image.open(V6).convert("RGB").save(OUT / "style_camp.png")
    T.IDEAS = {1: ("NOROOTS", ""), 2: ("FURROWS", "")}
    for n, name in zip((1, 2), NAMES):
        (OUT / ("prompt_%d.txt" % n)).write_text(COMMON + EDITS[name] + TAIL, encoding="utf-8")
    T.paint()
    for n, name in zip((1, 2), NAMES):
        if (OUT / ("paint_%d.png" % n)).exists():
            T.crop(n)
            Image.open(OUT / ("take_%d.png" % n)).save(OUT / ("take_%s.png" % name))


def tiles():
    still = np.asarray(Image.open(V6).convert("RGB")).astype(np.int32)
    (OUT / "tiles_in").mkdir(exist_ok=True)
    (OUT / "tiles_out").mkdir(exist_ok=True)
    for name in NAMES:
        take = np.asarray(Image.open(OUT / ("take_%s.png" % name)).convert("RGB")).astype(np.int32)
        comp = still.copy()
        comp[Y0:] = take[Y0:]
        big = Image.fromarray(comp.astype(np.uint8)).resize((W * 2, H * 2), Image.LANCZOS)
        for c, x in enumerate(TX):
            big.crop((2 * x, 2 * TY0, 2 * (x + TS), 2 * (TY0 + TS))).save(OUT / "tiles_in" / ("%s_f%d.png" % (name, c)))
    print("tiles written")


def stitched(name, still):
    import s1_pixel as P
    t = [np.asarray(Image.open(OUT / "tiles_out" / ("%s_f%d.png" % (name, c))).convert("RGB")
                    .resize((TS, TS), Image.NEAREST)).astype(np.int32) for c in range(3)]
    row = t[0]
    for c in range(1, 3):
        row, _ = P.join_across(row, t[c], TX[c - 1] + TS - TX[c])
    a = still[262:300].transpose(1, 0, 2)
    b = row[262 - TY0:300 - TY0].transpose(1, 0, 2)
    path, _ = P.seam_cols(a, b)
    out = still.copy()
    for x in range(W):
        cut = 262 + int(path[x])
        out[cut:, x] = row[cut - TY0:, x]
    return out


def build():
    v6 = np.asarray(Image.open(V6).convert("RGB")).astype(np.int64)
    v3 = np.asarray(Image.open(PX / "stage1_px_v3.png").convert("RGB")).astype(np.int64)
    base = stitched("noroots", v6).astype(np.int64)
    furrow = stitched("furrows", v6).astype(np.int64)
    # the base keeps v6's colours: each base colour moves to the v6 colour it most often sits on (same palette)
    S9.S8.PROP_BOXES = PROP_BOXES
    props = S9.props_mask(v3)
    floor = (YY >= Y0) & ~props
    rep = []
    # roots: strong luminance difference between the stage and the noroots floor, cleaned
    dL = np.abs(v6 @ LUMW - base @ LUMW)
    dC = np.abs(v6 - base).sum(2)
    raw = floor & ((dL > 28) | (dC > 90))
    m = MO.dilate(S9.erode(raw, 1), 1) & raw
    m = S9.erode(MO.dilate(m, 3), 3)
    keep = np.zeros((H, W), bool)
    pieces = MO.components(m, 300)
    for ys, xs in pieces:
        keep[ys, xs] = True
    roots = keep & floor
    rep.append("roots from the difference: %d pieces, %d px (%.0f%% of the floor)" %
               (len(pieces), int(roots.sum()), 100.0 * roots.sum() / floor.sum()))
    rep.append("noroots floor vs stage outside the roots: mean colour difference %.1f (texture drift of the repaint)" %
               float(dC[floor & ~MO.dilate(roots, 4)].mean()))
    spent_zone = MO.dilate(roots, 3) & floor
    v7 = base.copy()
    v7[roots] = v6[roots]
    v7[props] = v3[props]
    spent = base.copy()
    spent[spent_zone] = furrow[spent_zone]
    spent[props] = v3[props]
    Image.fromarray(v7.astype(np.uint8)).save(PX / "stage1_px_v7.png")

    def rgba(img, mm):
        a = np.zeros((H, W, 4), np.uint8)
        a[..., :3] = img.clip(0, 255).astype(np.uint8)
        a[..., 3] = np.where(mm, 255, 0)
        return Image.fromarray(a)
    rgba(base, floor).save(LAY / "floor_base.png")
    rgba(v6, roots).save(LAY / "roots.png")
    rgba(furrow, spent_zone).save(LAY / "spent_furrows.png")
    rgba(v3, props).save(LAY / "props.png")
    Image.open(HERE / "layers" / "light_and_shadow.png").save(LAY / "light_and_shadow.png")
    notes = (HERE / "layers" / "notes.txt").read_text(encoding="utf-8").splitlines()
    rep += [ln for ln in notes if ln.startswith("fighters") or ln.startswith("floor palette")]
    rep.append("props: %d px" % int(props.sum()))
    rep.append("layer order, back to front: floor_base, spent_furrows (only where the relic tore roots up), roots, props;"
               " the stage = floor_base + roots + props")
    (LAY / "notes.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))
    b, fm = T.fighters()
    f = v7.copy()
    f[fm] = b[fm]
    g = (f @ LUMW).clip(0, 255).astype(np.uint8)
    pv = (v7 * 0.3).astype(np.int64)
    pv[props] = (255, 200, 60)
    pv[roots] = (120, 255, 120)
    tiles_ = [f, np.repeat(g[..., None], 3, 2), pv, spent]
    s = Image.new("RGB", (W + 12, H + 12), (255, 255, 255))
    for k, t in enumerate(tiles_):
        s.paste(Image.fromarray(t.clip(0, 255).astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS),
                ((k % 2) * (W // 2 + 12), (k // 2) * (H // 2 + 12)))
    s.save(LAY / "sheet.png")
    S8.render(v7.astype(np.int32), HERE / "fx2")          # writes cycle6/; the caller renames it to cycle8


if __name__ == "__main__":
    {"paint": paint, "tiles": tiles, "build": build}[sys.argv[1]]()
