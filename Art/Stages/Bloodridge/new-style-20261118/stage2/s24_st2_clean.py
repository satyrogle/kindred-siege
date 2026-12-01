"""Bloodridge stage 2 painted twice, so its moving parts come apart as clean layers (Jacob, 19 Nov 2026: "go" to the
layers and motion plan). GPT repaints the pixel stage (st2/stage2_px.png) with three things taken out: the clouds, the
four hooded watchers and the near corner palms and tamarisk. Where the stage and this clean plate differ are the
layers; the clean plate is what shows behind them. Two takes of the same prompt; the better one is used.
python s24_st2_clean.py -> st2/clean/take_1.png, take_2.png"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T
import s22_stage2e as S22

OUT = HERE / "st2" / "clean"
OUT.mkdir(parents=True, exist_ok=True)
PXS = HERE / "st2" / "stage2_px.png"

PROMPT = """You are the lead pixel artist on a dark fantasy pixel art game. You edit finished battle stage backgrounds.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is the stage as it is now; the black bands at the top and bottom are not part of it, leave them plain black. Keep EVERYTHING in image 1 exactly as it is, the same places, shapes, sizes, colours and pixel style: the black eclipse and its red corona, the citadel and the fire on its top, the red canyon cliffs, the cave mouth, the bone white thorn trees with their ram skulls and bandages, the palms and pink tamarisk along the far edge, and the whole sand floor with its ripples and cracks. Change only these three things:

1. Remove every cloud from the sky. Where a cloud was there is now the clear evening sky that would be behind it, the same smooth bands of violet as the open sky around it, with the eclipse's red glow around the eclipse. No cloud, wisp or streak is left anywhere.

2. Remove the four small hooded figures crouching at the foot of the trees along the far edge of the sand. Where each one was, the bushes, trunks and shadows behind it continue, so no trace of them is left.

3. Remove the palm trees and the pink tamarisk bushes at the near left and near right corners. The sand floor continues out to the left and right edges of the picture, with the same ripples and cracks.

Nothing else changes.

Crisp pixel art in a late 16 bit console style, the same pixel size as image 1, hard pixel edges, no lettering, no people.

When the image is saved, reply with only its full file path."""


def main():
    T.OUT = S22.OUT = OUT
    S22.band(PXS).save(OUT / "guide.png")
    S22.band(PXS).save(OUT / "style_camp.png")
    T.IDEAS = {1: ("CLEAN A", ""), 2: ("CLEAN B", "")}
    for n in T.IDEAS:
        (OUT / ("prompt_%d.txt" % n)).write_text(PROMPT, encoding="utf-8")
    T.paint()
    for n in T.IDEAS:
        if (OUT / ("paint_%d.png" % n)).exists():
            S22.crop(n)


if __name__ == "__main__":
    main()
