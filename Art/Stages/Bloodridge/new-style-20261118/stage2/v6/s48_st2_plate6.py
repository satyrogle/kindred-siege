"""Bloodridge stage 2 v6 clean plate, built in code from v6 itself. The GPT clean plate (s47 clean) matched v6's colours
only 14 percent, so s26 read whole boxes as watchers, whole corners as near plants and cliff tops as clouds. s26 finds
each layer where the plate differs from the stage, so this plate differs in exactly those pixels and nowhere else:
  clouds    inside v5's sky shape (same cliffs, GPT kept the shapes), a sky pixel more than 10 lighter than its rows'
            clear sky (35th percentile, 7 rows) is cloud; the plate there is the clear sky from the same row
  watchers  in each watcher box, the hood: the largest dark area (brightness under 45) a figure's size; the plate there
            is the bushes and sand from the same row
  near      in the near corner boxes, everything that is not the lavender ground (hue 230..310); the plate there is
            the ground from the same row
python s48_st2_plate6.py -> st2/clean6/take_code.png, pick.txt = code, plate_check.png"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_motion as MO
import s26_st2_live as L
import s43_st2_ground as G

ST2 = HERE / "st2"
OUT = ST2 / "clean6"
W, H = 1376, 768
YY, XX = np.mgrid[0:H, 0:W]


def fill_from(S, hole, ok):
    """Each hole pixel takes the nearest ok pixel in its row (S unchanged elsewhere)."""
    out = S.copy()
    filled = L.row_fill(S, ~ok)
    out[hole] = filled[hole]
    return out


def main():
    S = np.asarray(Image.open(ST2 / "stage2_px_v6.png").convert("RGB")).astype(np.int64)
    lum = S @ L.LUMW
    C = S.copy()
    rep = []
    # clouds
    sky = L.ero(np.load(OUT / "skyok_v5.npy"), 2) & (YY < L.SKY_Y)
    base = np.zeros(H)
    for y in range(L.SKY_Y):
        rows = sky[max(0, y - 3):y + 4]
        v = lum[max(0, y - 3):y + 4][rows]
        base[y] = np.percentile(v, 35) if len(v) > 20 else 255
    cloud = sky & (lum > base[:, None] + 10)
    m = np.zeros((H, W), bool)
    for ys, xs in MO.components(cloud, 20):
        m[ys, xs] = True
    cloud = L.dil(m, 1) & sky
    C = np.where(cloud[..., None], fill_from(S, cloud, sky & ~cloud), C)
    rep.append("clouds: %d px" % int(cloud.sum()))
    # watchers: v6's figures are brown cloaks among red bushes, which no threshold cuts apart (first try took whole
    # boxes); their black faces with two ember eyes do come apart, so the layer is the face (the eyes blink, s47 turns
    # the ducks off): the darkest area (under 32) a face's size with two or more ember pixels inside its box
    # (second try picked dark patches with bush red inside them, not the faces: the face joins the cloak's dark outline
    #  into one shape too big for a face.) Now from the eyes: ember pixels with near black all round them (over 55
    #  percent of their 7 x 7 neighbourhood under 30); the face is the near black (under 30) inside 26 x 22 px round them
    r_, g_, b_ = S[..., 0], S[..., 1], S[..., 2]
    ember = (r_ > 170) & (g_ < 160) & (b_ < 110)
    blk = (lum < 30).astype(float)
    nb = np.asarray(Image.fromarray((blk * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(3))).astype(float) / 255
    eye_px = ember & (nb > 0.55)
    # (third try: the dark insides of the red bushes passed the eye test too.) The face centres are read off a 3x close
    # up of v6 by eye (st2/clean6/watchers_3x.png), the same way the props were; the face is the near black round them
    FACES = [(113, 325), (413, 335), (1019, 335), (1266, 332)]
    for k, (x0, y0, x1, y1) in enumerate(L.WATCH):
        box = np.zeros((H, W), bool)
        box[y0 - 10:y1 + 6, x0 - 10:x1 + 10] = True
        cx, cy = FACES[k]
        ys, xs = np.nonzero(eye_px[cy - 8:cy + 6, cx - 10:cx + 10])
        ys, xs = ys + cy - 8, xs + cx - 10
        win = np.zeros((H, W), bool)
        win[cy - 8:cy + 14, cx - 13:cx + 13] = True
        face = L.fill_holes(L.dil(win & (lum < 30), 1)) & win
        face |= win & eye_px
        best = (ys, xs, len(ys))
        C = np.where(face[..., None], fill_from(S, face, box & ~face), C)
        rep.append("watcher %d: face %d px, %d ember px" % (k, int(face.sum()), int(best[2])))
    # near corners: what is not the lavender ground, in pieces that touch the picture's left, right or bottom edge
    # (first try also took the shade strip under the forest and rose patches in the floor)
    h, s = G.hue(S.reshape(-1, 3).astype(float))
    h, s = h.reshape(H, W), s.reshape(H, W)
    ground = (h >= 230) & (h <= 310) & (s > 0.06) & (lum > 60)
    plants = np.zeros((H, W), bool)
    for (x0, y0, x1, y1) in L.NEAR:
        d = np.zeros((H, W), bool)
        d[y0:y1, x0:x1] = ~ground[y0:y1, x0:x1]
        for ys, xs in MO.components(L.ero(L.dil(d, 2), 2), 200):
            if xs.min() == 0 or xs.max() == W - 1 or ys.max() == H - 1:
                plants[ys, xs] = True
    C = np.where(plants[..., None], fill_from(S, plants, ground & ~plants), C)
    rep.append("near plants: %d px" % int(plants.sum()))
    Image.fromarray(C.clip(0, 255).astype(np.uint8)).save(OUT / "take_code.png")
    (OUT / "pick.txt").write_text("code", encoding="utf-8")
    chk = (S * 0.45).astype(np.uint8)
    chk[cloud] = (255, 80, 255)
    chk[plants] = (90, 255, 90)
    for (x0, y0, x1, y1) in L.WATCH:
        sub = (np.abs(C - S).sum(2) > 0)[y0:y1 + 6, x0:x1]
        chk[y0:y1 + 6, x0:x1][sub] = (60, 230, 255)
    Image.fromarray(chk).save(OUT / "plate_check.png")
    (OUT / "plate_report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
