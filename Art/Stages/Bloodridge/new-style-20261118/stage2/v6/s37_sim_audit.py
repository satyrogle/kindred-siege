"""Does stage 2 v5 hold the sim? The same v43 fight 1, on stage 1 (the sim chat's film, out/v43/fight1.mp4) and on
stage 2 v5 (s36's film), compared at the same moments: every man's contrast against the ground right round him and how
busy that ground is, the pixel-scenes audit; plus a stills sheet of both. The films are lossy, so a man is where the
film differs from its own stage by more than 60 (summed over RGB), opened 1 px; touching men merge into one blob.
python s37_sim_audit.py  -> st2/simtest/audit.txt, sheet_*.png"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_motion as MO
import s26_st2_live as L

import os
VER = os.environ.get("KS_ST2_VER", "5")       # which stage 2 build: "5" (live5, simtest) or "6" (live6, simtest6)
OUT = HERE / "st2" / ("simtest" if VER == "5" else "simtest" + VER)
STUDY = "C:/Users/jacob/KindredSiege-Clean/Art/Studies/Unit-Combat-20261115/"
FF = "C:/Users/jacob/Desktop/PR/dark-lattice-site/node_modules/ffmpeg-static/ffmpeg.exe"
S1 = "C:/Users/jacob/KS-Painter/Art/Stages/Bloodridge/new-style-20261118/graves/stage1_px_v8.png"
LIVE = HERE / "st2" / ("live" + VER) / "frames"
W, H, FPS = 2064, 1152, 60
TIMES = [2, 5, 8, 11, 14, 18, 22, 26, 30]
LUMW = np.array([0.30, 0.59, 0.11])


def up(p):
    s = Image.open(p).convert("RGB")
    return np.asarray(s.resize((s.width * 3, s.height * 3), Image.NEAREST).resize((W, H), Image.BOX)).astype(np.int32)


def grab(mp4, t):
    raw = subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-ss", "%.3f" % t, "-i", mp4, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.int32)


def men(film, bg):
    m = np.abs(film - bg).sum(2) > 60
    m = L.dil(L.ero(m, 1), 1)
    return MO.components(m, 150)


def measure(film, bg):
    Lf, Lb = film @ LUMW, bg @ LUMW
    out = []
    for ys, xs in men(film, bg):
        fm = np.zeros((H, W), bool)
        fm[ys, xs] = True
        ring = L.dil(fm, 10) & ~L.dil(fm, 2)
        out.append((abs(Lf[fm].mean() - Lb[ring].mean()), Lb[ring].std(), int(xs.mean()), int(ys.max())))
    return out


def main():
    bg1 = up(S1)
    files = sorted(LIVE.glob("f*.png"))
    rep, tiles = [], []
    all1, all2 = [], []
    for t in TIMES:
        f = int(round(t * FPS))
        a = grab(STUDY + "out/v43/fight1.mp4", t)
        b = grab(str(OUT / "fight1.mp4"), t)
        bg2 = up(files[(f * 12 // FPS) % len(files)])
        r1, r2 = measure(a, bg1), measure(b, bg2)
        all1 += r1
        all2 += r2
        rep.append("t %4.1f s: stage 1 %2d blobs contrast %3.0f busy %4.1f | stage 2 %2d blobs contrast %3.0f busy %4.1f"
                   % (t, len(r1), np.mean([r[0] for r in r1]), np.mean([r[1] for r in r1]), len(r2),
                      np.mean([r[0] for r in r2]), np.mean([r[1] for r in r2])))
        tiles.append((t, a, b))
    c1, c2 = np.array([r[0] for r in all1]), np.array([r[0] for r in all2])
    b1, b2 = np.array([r[1] for r in all1]), np.array([r[1] for r in all2])
    rep.append("all: stage 1 contrast mean %.0f, under 20: %d of %d; busy %.1f" % (c1.mean(), (c1 < 20).sum(), len(c1),
                                                                                  b1.mean()))
    rep.append("all: stage 2 contrast mean %.0f, under 20: %d of %d; busy %.1f" % (c2.mean(), (c2 < 20).sum(), len(c2),
                                                                                  b2.mean()))
    # where the weak ones stand on stage 2 (x, feet y on the 1.5x film)
    weak = sorted([r for r in all2 if r[0] < 20], key=lambda r: r[0])[:12]
    rep.append("stage 2 weakest: " + ", ".join("x %d feet %d (%.0f)" % (r[2], r[3], r[0]) for r in weak))
    font = ImageFont.truetype("arialbd.ttf", 28)
    for k in range(0, len(tiles), 3):
        grp = tiles[k:k + 3]
        sh = Image.new("RGB", (2 * (W // 2) + 8, len(grp) * (H // 2 + 8)), (255, 255, 255))
        d = ImageDraw.Draw(sh)
        for j, (t, a, b) in enumerate(grp):
            y = j * (H // 2 + 8)
            sh.paste(Image.fromarray(a.astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS), (0, y))
            sh.paste(Image.fromarray(b.astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS), (W // 2 + 8, y))
            for x, lab in ((0, "STAGE 1  %.0f s" % t), (W // 2 + 8, "STAGE 2 v%s  %.0f s" % (VER, t))):
                d.rectangle((x, y, x + 24 + d.textlength(lab, font=font), y + 40), fill=(0, 0, 0))
                d.text((x + 12, y + 4), lab, fill=(255, 230, 120), font=font)
        sh.save(OUT / ("sheet_%d.png" % (k // 3 + 1)))
    (OUT / "audit.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
