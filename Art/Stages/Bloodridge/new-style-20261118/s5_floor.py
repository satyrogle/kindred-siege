"""Bloodridge stage 1, the combat floor (layer 1), three takes (Jacob, 18 Nov 2026: "we need to make the 1st layer
where combat takes place with hazards and more", then "go"). The ground is the Spells chat's call for tool 3 (DESIGN_LOCKS
line 2125, its answer of 18 Nov): roots on every Bloodridge stage, here running through this stage's own packed sand
from under the obelisks and the wall; shown before the relic comes, calm and quiet so fighters read: dark ash brown,
half buried, bark, knots, tapering ends, no glow, no outlines, 3 to 5 long runs, at least one crossing the middle.
Same camera, same stage, same everything above the floor; only where the roots run differs:
  1 FROM THE STONES   the roots come out from under the obelisks and the wall and reach forward into the road
  2 UNDER THE ROAD    long roots run across the road left to right like veins under the sand, half covered
  3 FROM THE CORNERS  the roots come in from the near left and right corners and meet in the middle
python s5_floor.py -> floor/take_<n>.png, take_<n>_fight.png, sheet.png"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T

BASE = HERE / "pixel" / "stage1_px_v2.png"
T.OUT = HERE / "floor"
T.OUT.mkdir(exist_ok=True)

T.HEAD = """You are the lead pixel artist on a dark fantasy pixel art game. You paint finished battle stage backgrounds: side view arenas where two small squads fight on the open ground. Crisp, readable pixel art with clean edges and a limited palette.

Use your image generation tool to make one new landscape image, 1536 x 1024 pixels. Image 1 is this stage as it is now. The black bands at the top and bottom of image 1 are not part of the stage; leave them plain black. Keep everything in image 1 exactly as it is: the sky, the eclipse, the sun boats, the ridge, the gate, the obelisks, the wall, the caravan, the banners, the tents, the tribute and the near pieces, in the same places, sizes and colours. Change only the open ground below the wall, where two squads will fight. Image 2 is a finished scene from the same game: match its pixel art style.

The ground is the packed sand road of the Bloodridge's border, and the Bloodridge's land is bound by old roots. Paint dark ash brown roots, half buried in the sand, with bark, knots and tapering ends: three to five long runs across the open ground, mostly long and fairly straight and branching a little, with at least one crossing the middle of the ground where the two squads meet. The roots are calm and quiet, low contrast against the sand, so that small fighters standing on them still read clearly. Faint wheel ruts of the caravans run along the road. The rest of the sand stays calm and even. Nothing stands on the ground.

"""
T.IDEAS = {
    1: ("FROM THE STONES", "The roots come out from under the bases of the obelisks and the wall and reach forward "
                           "into the road toward us, the longest one crossing the middle."),
    2: ("UNDER THE ROAD", "The roots run across the road from the left edge to the right edge, like veins under the "
                          "sand, partly covered by it, one of them passing through the middle."),
    3: ("FROM THE CORNERS", "The roots come in from the near left and the near right corners, under the broken pylon "
                            "block and the clay jars, and meet and cross in the middle of the ground."),
}
T.TAIL = """

Crisp pixel art in a late 16 bit console style, hard pixel edges, flat colour clusters of two to four shades per material. The roots have no glow, no outline and nothing that reads as a drawn line: they read by their own bark colour and shading against the sand. The picture has no lettering, no numbers and no people.

When the image is saved, reply with only its full file path."""


def prep():
    st = Image.open(BASE).convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    g.save(T.OUT / "guide.png")
    Image.open(BASE).convert("RGB").save(T.OUT / "style_camp.png")      # the stage itself is the style now
    for n, (_, idea) in T.IDEAS.items():
        (T.OUT / ("prompt_%d.txt" % n)).write_text(T.HEAD + idea + T.TAIL, encoding="utf-8")


if __name__ == "__main__":
    prep()
    T.paint()
    for n in T.IDEAS:
        if (T.OUT / ("paint_%d.png" % n)).exists():
            T.crop(n)
    T.sheet()
