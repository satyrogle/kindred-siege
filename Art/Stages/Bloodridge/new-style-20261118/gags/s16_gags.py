"""Bloodridge stage 1, gags on the fight floor (the 1st layer). Jacob, 19 Nov 2026, after the three floor stories died:
"bro like a small scarab beetle going around some humourous metal slug shit etc etc", then "go" to Claude's four gags,
each reacting to the fight (Metal Slug's humour is in background details and in how things react):
  1 the scarab (his): rolls a dung ball out from behind the bottom left block; a lone mummy hand pops up and steals
    the ball; the scarab stands there, flips over and plays dead, gets up and scuttles home without it
  2 a vulture with a bandaged neck (his 31 Oct region plan, "ash vultures with bandaged necks") on the lava rock at the
    left: its head turns about the fight; when someone drops low it leans in and waits
  3 the lone hand: the locked mummy hand art without the relic's violet rim (that rim marks the cult's attack)
  4 carrion flies (his 31 Oct plan for stage 2) over the jars at the bottom right; they scatter when a fight comes near
In the game each reaction fires on a fight event (gags.json); in this mock the events are on a fixed clock.
python s16_gags.py fetch    -> gags/anim/<clip>/f0..f8.png (PixelLab PixMiniMax jobs, f0 = the still)
python s16_gags.py strips   -> gags/strips.png (every clip aligned and snapped, 8x, to check before rendering)
python s16_gags.py render   -> gags/mock/ (288 frames), gags/gags.mp4 (2x, yuv420p), gags/look.png, gags/pieces/"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s12_graves as G
import s1_takes as T
import s1_motion as MO

OUT = HERE / "gags"
W, H, FPS, N = 1376, 768, 12, 288
URL = "https://api.pixellab.ai/mcp/images/%s/download?index=%d"
JOBS = dict(roll="336c6bb3-d2a6-4d31-95fa-027997c65186", walk="ae374634-bf0e-436d-bb0e-962f9f9e99c2",
            dead="d65a629e-0ff3-4947-b622-300169887c66", vidle="05b99217-da00-4095-a052-a70a766d3883",
            vlean="5e1700d7-5e03-420a-bfbe-e2486db9b1e6")
FOOT_ALIGN = {"dead", "vlean"}          # clips whose body moves: align on the bottom rows only
BG = HERE / "cycle10" / "frames"
GY = 732                                # the scarab's ground line (feet row)
X0, XG, XH = 96, 260, 86                # scarab sprite left: start (behind the block), at the grab, home again
VX, VY = 127, 293                       # vulture sprite top left, feet on the lava rock's top at y 331
HAND = HERE / "hands_orig" / "h0"
FLY_DARK, FLY_WING = np.array([24, 16, 18]), np.array([170, 160, 165])
FLIES = [((1300, 652), 12, 5, 24), ((1300, 650), 8, 4, 32), ((1302, 655), 14, 6, 36), ((1338, 682), 9, 4, 48),
         ((1336, 684), 12, 5, 32)]     # centre, rx, ry, period (all divide 288 so the loop is seamless)
SCATTER = (60, 96)
LEAN = (168, 240)                       # 72 frames = 3 idle cycles, so the idle loop picks up where it left off
# the scarab's clock
T_GRAB, T_SNATCH, T_SUNK, T_DEAD, T_UP, T_HOME = 118, 128, 146, 150, 194, 216


def rgba(p):
    return np.asarray(Image.open(p).convert("RGBA")).astype(np.int64)


def fetch():
    for name, job in JOBS.items():
        d = OUT / "anim" / name
        d.mkdir(parents=True, exist_ok=True)
        for i in range(9):
            subprocess.run(["curl", "-sS", "-A", "curl/8", "-o", str(d / ("f%d.png" % i)), URL % (job, i)], check=True)
        print(name, "fetched")


def shift(a, dx, dy):
    out = np.zeros_like(a)
    h, w = a.shape[:2]
    ys0, ys1 = max(0, dy), min(h, h + dy)
    xs0, xs1 = max(0, dx), min(w, w + dx)
    out[ys0:ys1, xs0:xs1] = a[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    return out


def clip(name):
    """Frames 0..8 of one PixelLab clip: each moved by whole pixels onto frame 0 and snapped to frame 0's colours."""
    d = OUT / "anim" / name
    fs = [rgba(d / ("f%d.png" % i)) for i in range(9)]
    f0 = fs[0]
    pal = np.unique(f0[f0[..., 3] > 127, :3], axis=0)
    op0 = f0[..., 3] > 127
    rows = np.nonzero(op0.any(1))[0]
    ref = op0.copy()
    if name in FOOT_ALIGN:
        ref[:rows[0] + int(0.7 * (rows[-1] - rows[0] + 1))] = False
    out = []
    for k, a in enumerate(fs):
        if a.shape != f0.shape:
            a = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((f0.shape[1], f0.shape[0]), Image.NEAREST)).astype(np.int64)
        op = a[..., 3] > 127
        fr = np.zeros(a.shape, np.int64)
        if op.any():
            fr[op, :3] = G.snap(a[op, :3], pal)
        fr[op, 3] = 255
        if k:
            best, bs = (0, 0), None
            for dy in range(-3, 4):
                for dx in range(-3, 4):
                    m = shift(fr, dx, dy)[..., 3] > 0
                    if name in FOOT_ALIGN:
                        m = m.copy()
                        m[:rows[0] + int(0.7 * (rows[-1] - rows[0] + 1))] = False
                    s = int((m ^ ref).sum()) + abs(dx) + abs(dy)
                    if bs is None or s < bs:
                        best, bs = (dx, dy), s
            fr = shift(fr, *best)
        out.append(fr)
    return out


def flipx(fr):
    return fr[:, ::-1]


def strips():
    names = list(JOBS)
    rows = []
    for n in names:
        fs = clip(n)
        h, w = fs[0].shape[:2]
        row = np.full((h, 9 * (w + 2), 3), (190, 120, 80), np.int64)
        for k, fr in enumerate(fs):
            op = fr[..., 3] > 0
            tile = row[:, k * (w + 2):k * (w + 2) + w]
            tile[op] = fr[op, :3]
        rows.append(row)
    wmax = max(r.shape[1] for r in rows)
    sh = np.full((sum(r.shape[0] + 4 for r in rows), wmax, 3), 30, np.int64)
    y = 0
    for r in rows:
        sh[y:y + r.shape[0], :r.shape[1]] = r
        y += r.shape[0] + 4
    Image.fromarray(sh.astype(np.uint8)).resize((sh.shape[1] * 8, sh.shape[0] * 8), Image.NEAREST).save(OUT / "strips.png")
    print("strips", OUT / "strips.png", names)


def block_mask():
    v8 = np.asarray(Image.open(HERE / "pixel" / "stage1_px_v8.png").convert("RGB")).astype(np.int64)
    m = np.zeros((H, W), bool)
    sub = v8[700:H, 0:136]
    m[700:H, 0:136] = (sub[..., 0] - sub[..., 2]) < 40
    ys, xs = max(MO.components(m, 50), key=lambda c: len(c[0]))
    out = np.zeros((H, W), bool)
    out[ys, xs] = True
    return out


def low_row(fr):
    return int(np.nonzero((fr[..., 3] > 0).any(1))[0][-1])


def top_point(fr):
    op = fr[..., 3] > 0
    y = int(np.nonzero(op.any(1))[0][0])
    xs = np.nonzero(op[y:y + 3].any(0))[0]
    return int(xs.mean()), y


def lerp(a, b, t):
    return int(round(a + (b - a) * max(0.0, min(1.0, t))))


def render():
    roll = [flipx(f) for f in clip("roll")]
    dead = [flipx(f) for f in clip("dead")]
    # PixMiniMax's walk clip shrank the beetle to a speck, so the walk home is the roll clip with the ball cut out
    yy, xx = np.mgrid[0:24, 0:32]
    ballzone = np.hypot(xx - 19.5, yy - 16.5) <= 6.8
    walk = [dead[0]]
    for fr in roll[1:8]:
        bare = fr.copy()
        lum = bare[..., :3] @ np.array([0.30, 0.59, 0.11])
        bare[ballzone & (lum >= 45)] = 0
        ys, xs = max(MO.components(bare[..., 3] > 0, 1), key=lambda c: len(c[0]))
        keep = np.zeros((24, 32), bool)
        keep[ys, xs] = True
        bare[~keep] = 0
        walk.append(bare)
    vidle, vlean = clip("vidle"), clip("vlean")
    ball_s = rgba(OUT / "stills" / "ball_only.png")
    ball = np.zeros((24, 32, 4), np.int64)
    ball[8:24, 4:28] = ball_s
    ball = flipx(ball)
    bys, bxs = np.nonzero(ball[..., 3] > 127)
    ball = ball[bys.min():bys.max() + 1, bxs.min():bxs.max() + 1]
    ball_rx = int(bxs.max())                                     # ball's leading edge inside the scarab sprite
    hand = [rgba(HAND / ("f%d.png" % i)) for i in range(9)]
    for fr in hand:
        fr[..., 3] = np.where(fr[..., 3] > 127, 255, 0)
    hh = low_row(hand[0]) + 1
    sy = GY - low_row(roll[0])
    hx = XG + ball_rx - 10                                         # the hand comes up right at the ball's leading edge
    hy = GY + 3 - hh
    blk = block_mask()
    b, m = T.fighters()
    mock = OUT / "mock"
    mock.mkdir(exist_ok=True)
    rng = np.random.default_rng(717)
    phases = rng.uniform(0, 2 * math.pi, len(FLIES))
    dirs = [rng.uniform(-2.6, -0.5) for _ in FLIES]
    log = []
    for f in range(N):
        bg = np.asarray(Image.open(BG / ("f%03d.png" % f)).convert("RGB")).astype(np.int64)
        img = bg.copy()
        # 2 the vulture, behind the fighters
        if LEAN[0] <= f < LEAN[1]:
            t = f - LEAN[0]
            k = min(8, t // 2) if t < 56 else max(0, 8 - (t - 56) // 2)
            vf = vlean[k]
        else:
            vf = vidle[(f // 3) % 8]
        G.paste(img, vf, VX, VY)
        img[m] = b[m]
        # 1 the scarab
        if f < T_GRAB:
            x, sf = lerp(X0, XG, f / T_GRAB), roll[(f // 2) % 8]
        elif f < T_SNATCH:
            x, sf = XG, roll[((T_GRAB - 1) // 2) % 8]
        elif f < T_DEAD:
            x, sf = XG, walk[0]
        elif f < T_DEAD + 8:
            x, sf = XG, dead[1 + f - T_DEAD]
        elif f < T_UP:
            x, sf = XG, dead[8 if (f // 3) % 2 == 0 else 7]
        elif f < T_UP + 8:
            x, sf = XG, dead[8 - (f - T_UP)]
        elif f < T_HOME:
            x, sf = XG, walk[0]
        else:
            x, sf = lerp(XG, XH, (f - T_HOME) / (N - 1 - T_HOME)), walk[f % 8]
        G.paste(img, sf, x, sy)
        # 3 the hand and the stolen ball
        if T_GRAB <= f < T_SUNK:
            if f < T_GRAB + 4:
                off, hf = lerp(hh, 0, (f - T_GRAB + 1) / 4), hand[0]
            elif f < T_GRAB + 20:
                off, hf = 0, hand[1 + ((f - T_GRAB - 4) // 2) % 8]
            else:
                off, hf = lerp(0, hh, (f - T_GRAB - 19) / 8), hand[0]
            if f >= T_SNATCH:
                tx, ty = top_point(hf)
                G.paste(img, ball, hx + tx - ball.shape[1] // 2, hy + off + ty - 2, clip_y=GY + 1)
            G.paste(img, hf, hx, hy + off, clip_y=GY + 1)
        img[blk] = bg[blk]
        # 4 the flies
        for i, ((cx, cy), rx, ry, per) in enumerate(FLIES):
            a = 2 * math.pi * f / per + phases[i]
            px, py = cx + rx * math.cos(a), cy + ry * math.sin(a) + 1.5 * math.sin(2 * math.pi * f / 12 + i)
            if SCATTER[0] <= f < SCATTER[1]:
                t = f - SCATTER[0]
                s = t / 5 if t < 5 else max(0.0, 1 - (t - 5) / 31) ** 2
                px += 36 * s * math.cos(dirs[i])
                py += 36 * s * math.sin(dirs[i])
            px, py = int(round(px)), int(round(py))
            if 0 <= px < W and 1 <= py < H:
                img[py, px] = FLY_DARK
                if (f + i) % 2 == 0:
                    img[py - 1, px] = FLY_WING
        Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(mock / ("f%03d.png" % f))
    mp4 = OUT / "gags.mp4"
    subprocess.run([MO.FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(mock / "f%03d.png"),
                    "-vf", "scale=iw*2:ih*2:flags=neighbor", "-c:v", "libx264", "-profile:v", "high",
                    "-pix_fmt", "yuv420p", "-crf", "14", "-preset", "slow", "-tune", "animation",
                    "-movflags", "+faststart", str(mp4)], check=True)
    log.append("mp4 %s" % mp4)
    look(mock)
    pieces(roll, walk, dead, vidle, vlean, ball, hx, hy, sy)
    print("\n".join(log))


def look(mock):
    font = ImageFont.truetype("arialbd.ttf", 22)
    shots = [(40, (60, 640, 420, 768), "scarab rolls its ball"), (124, (60, 640, 420, 768), "the hand comes up"),
             (140, (60, 640, 420, 768), "and sinks with the ball"), (176, (60, 640, 420, 768), "plays dead"),
             (250, (60, 640, 420, 768), "walks home"), (40, (80, 270, 220, 400), "vulture watching"),
             (200, (80, 270, 220, 400), "vulture leans in"), (64, (1230, 600, 1376, 768), "flies scatter")]
    k = 3
    tiles = []
    for f, (x0, y0, x1, y1), lab in shots:
        im = Image.open(mock / ("f%03d.png" % f)).convert("RGB").crop((x0, y0, x1, y1))
        im = im.resize((im.width * k, im.height * k), Image.NEAREST)
        tiles.append((im, "%s (f%d)" % (lab, f)))
    cols = 2
    cw = max(t.width for t, _ in tiles)
    rh = [max(t.height for t, _ in tiles[i:i + cols]) + 34 for i in range(0, len(tiles), cols)]
    sh = Image.new("RGB", (cols * (cw + 10), sum(rh)), (20, 20, 20))
    d = ImageDraw.Draw(sh)
    y = 0
    for r, i in enumerate(range(0, len(tiles), cols)):
        for c, (t, lab) in enumerate(tiles[i:i + cols]):
            x = c * (cw + 10)
            sh.paste(t, (x, y + 32))
            d.text((x + 6, y + 4), lab, fill=(255, 230, 120), font=font)
        y += rh[r]
    sh.save(OUT / "look.png")


def pieces(roll, walk, dead, vidle, vlean, ball, hx, hy, sy):
    pc = OUT / "pieces"
    pc.mkdir(exist_ok=True)

    def strip(frs, name):
        h, w = frs[0].shape[:2]
        s = np.zeros((h, w * len(frs), 4), np.uint8)
        for i, fr in enumerate(frs):
            s[:, i * w:(i + 1) * w] = fr.clip(0, 255).astype(np.uint8)
        Image.fromarray(s).save(pc / name)
        return dict(file=name, frame=[w, h], frames=len(frs))

    man = {
        "stage": "Bloodridge stage 1, the Tribute Gate", "fps": FPS, "size": [W, H],
        "note": "Gags on the fight floor. Every trigger and number is Claude's starting value, Jacob's to change.",
        "scarab": {"roll": strip(roll[:8], "scarab_roll.png"), "walk": strip(walk[:8], "scarab_walk.png"),
                   "dead": strip(dead, "scarab_dead.png"), "ball": strip([ball], "ball.png"),
                   "ground_y": GY, "sprite_top_y": sy, "start_x": X0, "grab_x": XG, "home_x": XH,
                   "hidden_behind": "the stone block at the bottom left; draw the block over the scarab",
                   "script": "roll out (roll loop, 2 game frames a pose, about 1.4 px a frame), the hand steals the "
                             "ball, stand 2 s, play dead (dead 1..8, then frames 7 and 8 swapping every 3 frames for "
                             "3 s, then back 8..1), stand 1 s, walk home with no ball (walk loop, 1 frame a pose, "
                             "about 2.4 px a frame), wait, repeat with a new ball",
                   "in_game_trigger": "it also plays dead (no hand) when a blow lands within 40 px of it"},
        "hand": {"frames": str(HAND), "x": hx, "y": hy, "clip_y": GY + 1,
                 "script": "rises in 4 frames clipped at the ground, grabs (frames 1..8, 2 game frames each), takes the "
                           "ball onto its fingertips, sinks in 8 frames with it",
                 "note": "the locked hand art without the relic's violet rim, so it never reads as the relic's attack"},
        "vulture": {"idle": strip(vidle[:8], "vulture_idle.png"), "lean": strip(vlean, "vulture_lean.png"),
                    "x": VX, "y": VY, "draw": "behind the fighters",
                    "script": "idle loop at 3 game frames a pose; lean 0..8 at 2 each, hold, back 8..0",
                    "in_game_trigger": "leans in while any fighter is under 25% health"},
        "flies": {"draw": "1 dark pixel each, a light wing pixel above it every other frame",
                  "orbits": [dict(centre=c, rx=rx, ry=ry, period=p) for c, rx, ry, p in FLIES],
                  "scatter": "36 px out in 5 frames, back over 31",
                  "in_game_trigger": "scatter when any fighter comes within 60 px of the jars"},
    }
    (OUT / "gags.json").write_text(json.dumps(man, indent=1), encoding="utf-8")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "render"
    {"fetch": fetch, "strips": strips, "render": render}[cmd]()
