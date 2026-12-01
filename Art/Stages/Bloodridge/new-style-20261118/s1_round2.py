"""Bloodridge stage 1, round 2 (18 Nov 2026). Jacob on round 1: "need more world building", then "go" to three ways,
all from Bloodridge's own locks: 1 THE FRONT LINE (31 Oct region plan: the war on Skullpeak and the Clarth runs
through their land; the Clarth jaw gate, regions.py), 2 THE LAND OF THE DEAD (the tomb guardians' dead, the Hex,
DESIGN_LOCKS line 2142), 3 THE SKY TELLS IT (the chief's Eclipse, lines 386 and 390; sun boats and the pyramid from
the 31 Oct plan). The base is round 1's take 1 (the 31 Oct layout with the gate), the ridge is rock, not dunes
(31 Oct: "No dunes, no red sand, no giant head or sword").
python s1_round2.py -> round2/take_<n>.png, take_<n>_fight.png, sheet.png, paint_log.txt"""
import shutil
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s1_takes as T

BASE = HERE / "takes" / "take_1.png"
T.OUT = HERE / "round2"
T.OUT.mkdir(exist_ok=True)

T.HEAD = T.HEAD.replace(
    "Cool low dawn light from the left, soft violet shadows.",
    "The long ridge far away is jagged blood red rock, cliffs and crags, never sand dunes; there is no red sand "
    "anywhere. Cool low dawn light from the left, soft violet shadows.")
T.HEAD = T.HEAD.replace("Image 1 is the layout of this stage:",
                        "Image 1 is the layout of this stage and its pieces:")
T.IDEAS = {
    1: ("THE FRONT LINE", "This border is a front line: their war with the Clarth and with Skullpeak runs through it. Put "
                          "the war along the far edge and the middle terrace only: the burnt wreck of a Clarth siege "
                          "engine of bone and red hide lying broken against the wall; huge shark jaw trophies taken "
                          "from the Clarth nailed over the gate and along the wall; two Bloodridge catapults of bronze "
                          "and black wood standing behind the wall; captured Clarth banners of red hide stuck upside "
                          "down on spears; thin black smoke rising from fires far off on the ridge."),
    2: ("THE LAND OF THE DEAD", "This border is where their dead keep watch. Along the far edge and the middle terrace "
                               "only: tomb doors cut into the red rock cliffs of the ridge with ember light inside; on "
                               "the middle terrace, long rows of their dead standing upright and still as guards, "
                               "faceless, wrapped in burial bandages and sepia rags; burial poles hung with ram skulls "
                               "and bandages; a small sun temple with a bronze sun disc on its roof; ember cracks "
                               "glowing in the rock. No giant head, face or statue anywhere."),
    3: ("THE SKY TELLS IT", "The sky shows where this road ends, at their chief's court: his eclipse is already creeping "
                           "across the rising sun, a black disc biting into it with a thin red ring of fire round the "
                           "edge; the dawn sky around it turns from blue to a bruised red; the dark stepped pyramid on "
                           "the ridge points up at it; three of their sun boats, long bronze barges with sun disc "
                           "sails, patrol high in the sky; a few falling stars streak down. Everything along the far "
                           "edge of the ground stays where image 1 puts it."),
}
T.TAIL = T.TAIL.replace("no numbers and no people.", "no numbers and no living people.")


def prep():
    st = Image.open(BASE).convert("RGB").resize((T.GW, T.BAND), Image.LANCZOS)
    g = Image.new("RGB", (T.GW, T.GH), (0, 0, 0))
    g.paste(st, (0, T.TOP))
    g.save(T.OUT / "guide.png")
    shutil.copy(T.CAMP, T.OUT / "style_camp.png")
    for n, (_, idea) in T.IDEAS.items():
        (T.OUT / ("prompt_%d.txt" % n)).write_text(T.HEAD + idea + T.TAIL, encoding="utf-8")


if __name__ == "__main__":
    prep()
    T.paint()
    for n in T.IDEAS:
        if (T.OUT / ("paint_%d.png" % n)).exists():
            T.crop(n)
    T.sheet()
