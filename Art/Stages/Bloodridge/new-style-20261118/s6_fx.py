"""Bloodridge stage 1: drawn effects (the lich method, pixel-spells) composited into the stage loop. Jacob, 18 Nov
2026: "need better animation this is shit", then "go" to drawing each moving piece as real frames.
Every effect is a GIF exported from PixelLab's VFX workbench, dropped in fx/ with its place in the name:
    fx/<name>__x<X>_y<Y>__<front|behind>.gif     X, Y = where the effect's bottom centre sits on the stage
An effect whose bottom centre falls inside one of the FLAMES boxes replaces that painted flame: the painted flame's
hot pixels are cleared to the brazier around them (nearest cool pixel in the row, inside the box) and its band
cycling is switched off. Frames follow the GIF's own durations against the stage clock (12 fps); the GIF's whole
length must divide the 8 s loop, or the audit says the join is broken.
python s6_fx.py -> cycle5/ (frames, loop mp4, audit, look) on stage1_px_v3 with the smooth cycling for the rest"""
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
FX = HERE / "fx"
FX.mkdir(exist_ok=True)
PAT = re.compile(r"^(?P<name>.+)__x(?P<x>\d+)_y(?P<y>\d+)__(?P<side>front|behind)\.gif$")


def load_fx():
    out = []
    for p in sorted(FX.glob("*.gif")):
        m = PAT.match(p.name)
        if not m:
            print("  skipped (name not in the pattern):", p.name)
            continue
        im = Image.open(p)
        frames, durs = [], []
        for fr in ImageSequence.Iterator(im):
            frames.append(np.asarray(fr.convert("RGBA")))
            durs.append(fr.info.get("duration", 83) or 83)
        # anchor on the drawn pixels, not the canvas: the bottom centre of every frame's opaque pixels together, so
        # an effect sits on its spot however much empty margin its canvas has
        anyop = np.zeros(frames[0].shape[:2], bool)
        for fr in frames:
            anyop |= fr[..., 3] > 127
        ys, xs = np.nonzero(anyop)
        cx, by = (int(xs.min()) + int(xs.max())) // 2, int(ys.max())
        frames = [np.roll(np.roll(fr, fr.shape[1] // 2 - cx, axis=1), fr.shape[0] - 1 - by, axis=0) for fr in frames]
        out.append(dict(name=m["name"], x=int(m["x"]), y=int(m["y"]), side=m["side"], frames=frames,
                        ends=np.cumsum(durs), total=int(sum(durs))))
        print("  fx %s: %d frames, %d ms, at (%s, %s) %s" % (m["name"], len(frames), sum(durs), m["x"], m["y"], m["side"]))
    return out


def main():
    v3 = np.asarray(Image.open(HERE / "pixel" / "stage1_px_v3.png").convert("RGB")).astype(np.int32)
    import s1_run as RUN
    RUN.M.fixed_still = lambda: (v3, ["still v3"])
    import s2_cycle as C2
    import s1_params as Q
    plain_glow = C2.Glow
    import s3_fix as F
    C2.Glow = plain_glow
    C2.StarsAll = F.StarsSolid
    fxs = load_fx()
    S = C2.S
    W, H, N, FPS = C2.W, C2.H, C2.N, C2.FPS
    hot = ((C2.R > 200) & (C2.G > 90) & (C2.B < 110) & (C2.R > C2.G + 40)) | ((C2.LUM > 200) & (C2.R > C2.B + 40))
    replaced = []
    base = S.copy()
    for e in fxs:
        for (x0, y0, x1, y1) in Q.FLAMES:
            if x0 <= e["x"] < x1 and y0 <= e["y"] <= y1 + 6:
                replaced.append((x0, y0, x1, y1))
                m = np.zeros((H, W), bool)
                m[y0:y1, x0:x1] = hot[y0:y1, x0:x1]
                for y in np.unique(np.nonzero(m)[0]):
                    xs = np.nonzero(m[y])[0]
                    cool = [x for x in range(x0, x1) if not m[y, x]]
                    for x in xs:
                        if cool:
                            near = min(cool, key=lambda c: abs(c - x))
                            base[y, x] = S[y, near]
    keep_flames = [b for b in Q.FLAMES if b not in replaced]
    Q.FLAMES = keep_flames                                  # band cycling stays only on the flames not redrawn
    C2.S[:] = base                                          # the cleared braziers become the still the layers use
    glows = C2.glows()
    layers = [C2.BoatsSteady(), C2.StarsAll()] + glows + [C2.BannersHeld()]

    def draw(img, e, f):
        t = int(round((f % N) * 1000.0 / FPS)) % e["total"]
        k = int(np.searchsorted(e["ends"], t, side="right"))
        fr = e["frames"][min(k, len(e["frames"]) - 1)]
        h, w = fr.shape[:2]
        x0, y0 = e["x"] - w // 2, e["y"] - h
        a = fr[..., 3] > 127
        ys, xs = np.nonzero(a)
        ty, tx = ys + y0, xs + x0
        ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
        img[ty[ok], tx[ok]] = fr[ys[ok], xs[ok], :3]

    class FxLayer:
        def __init__(self, side):
            self.side = side

        def apply(self, img, f):
            for e in fxs:
                if e["side"] == self.side:
                    draw(img, e, f)
            return img

    C2.OUT = HERE / "cycle5"
    (C2.OUT / "frames").mkdir(parents=True, exist_ok=True)
    loop_ms = int(N * 1000 / FPS)
    for e in fxs:
        if loop_ms % e["total"]:
            print("  WARNING: %s lasts %d ms, which does not divide the %d ms loop: the join will jump"
                  % (e["name"], e["total"], loop_ms))
    orig_glows = C2.glows
    C2.glows = lambda: [FxLayer("behind")] + glows + []
    C2.BannersHeld_orig = C2.BannersHeld

    class BannersThenFront(C2.BannersHeld_orig):
        def apply(self, img, f):
            img = super().apply(img, f)
            return FxLayer("front").apply(img, f)

    C2.BannersHeld = BannersThenFront
    print("painted flames replaced by drawn effects: %d; flames still band cycled: %d" % (len(replaced), len(keep_flames)))
    C2.render()
    C2.glows = orig_glows


if __name__ == "__main__":
    main()
