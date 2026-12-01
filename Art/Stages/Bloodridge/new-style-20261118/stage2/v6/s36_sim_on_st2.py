"""The unit combat study's own fight (sim2 v43 trace, fight 1) drawn on Bloodridge stage 2 v5, with the stage's live
loop under it (Jacob, 20 Nov 2026: "make the necessary changes so the layer will be coherent and can hold the sim",
"it is the v43", "go"). Read only on the study: its render2.py is loaded from its own folder, two lines changed in
memory (the still becomes stage 2's live frame, scaled 1.5x the way render2 scales its stage), the film written here.
python s36_sim_on_st2.py [--until N]  -> st2/simtest/fight1.mp4, stills, gifs"""
import os
import sys
import types
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
VER = os.environ.get("KS_ST2_VER", "5")       # which stage 2 build: "5" (live5, simtest) or "6" (live6, simtest6)
OUT = HERE / "st2" / ("simtest" if VER == "5" else "simtest" + VER)
OUT.mkdir(parents=True, exist_ok=True)
STUDY = "C:/Users/jacob/KindredSiege-Clean/Art/Studies/Unit-Combat-20261115/"
R2 = STUDY + "render/render2.py"
LIVE = HERE / "st2" / ("live" + VER) / "frames"
LIVE_FPS = 12                     # s26's loop frames, 288 of them (24 s)


class LiveStage:
    """Stands in for render2's stage image: hands back stage 2's live frame for the film frame being drawn."""

    def __init__(self, W, H, fps):
        self.W, self.H, self.fps = W, H, fps
        self.files = sorted(LIVE.glob("f*.png"))
        self.f = 0
        self.k = -1
        self.img = None

    def current(self):
        k = (self.f * LIVE_FPS // self.fps) % len(self.files)
        if k != self.k:
            s = Image.open(self.files[k]).convert("RGBA")
            self.img = s.resize((s.width * 3, s.height * 3), Image.NEAREST).resize((self.W, self.H), Image.BOX)
            self.k = k
        return self.img


def main():
    src = open(R2, encoding="utf-8").read()
    a = "        canvas.alpha_composite(stage, (ox, oy))\n"
    b = "        LIVE_STAGE.f = f\n        canvas.alpha_composite(LIVE_STAGE.current(), (ox, oy))\n"
    assert src.count(a) == 1
    src = src.replace(a, b)
    mod = types.ModuleType("render2_st2")
    mod.__file__ = R2
    sys.path.insert(0, os.path.dirname(R2))
    os.chdir(os.path.dirname(R2))
    code = compile(src, R2, "exec")
    mod.__dict__["__name__"] = "render2_st2"
    exec(code, mod.__dict__)
    mod.LIVE_STAGE = LiveStage(mod.W, mod.H, mod.FPS)
    mod.STAGE = str(HERE / "st2" / "stage2_px_v5.png")
    args = [R2, STUDY + "out/v43/fight1.json", str(OUT / "fight1.mp4")]
    if "--until" in sys.argv:
        args += ["--until", sys.argv[sys.argv.index("--until") + 1]]
    sys.argv = args
    mod.main()
    print("written", OUT / "fight1.mp4")


if __name__ == "__main__":
    main()
