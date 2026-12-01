"""Bloodridge stage 1, gags round 2 on the fight floor. Jacob, 19 Nov 2026, on round 1 (s16_gags.py): "theyre okay
anything more ??", then "go" to Claude's three, each reacting to the fight:
  5 the dead peek: a grave lid (front right) lifts a crack, two ember eyes look out at the fight, it shuts; in the game
    it peeks when a fighter falls near it (ember eyes: the Bloodridge lock L102; sealed lids: L2204)
  6 a bronze flying scarab (his 31 Oct plan for stage 2): zips in, bonks into the right Warden's shield, lands on its
    back dizzy, rights itself and wobbles off
  7 the vulture lands (his 31 Oct plan, ash vultures): hops down off its rock beside where a body would be, leans in,
    gets shooed and flaps back up; in the game it lands by a fighter who died
Everything from round 1 stays (the scarab and the hand, the vulture's watch, the flies).
python s17_gags2.py fetch   -> gags/anim/fly/f0..f4.png
python s17_gags2.py render  -> gags/mock2/ (288 frames), gags/gags2.mp4, gags/look2.png, gags/*2.gif, gags.json"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s16_gags as S
import s12_graves as G
import s1_takes as T
import s1_motion as MO

OUT = S.OUT
W, H, FPS, N = S.W, S.H, S.FPS, S.N
S.FOOT_ALIGN.add("vflap")
FLY_JOB = "f6892b8a-9269-441f-b22d-1ad0ad88544c"
# 7 the vulture: rock perch S.VX, S.VY; the sand beside the rock; hop down, lean, flap back
VG = (190, 352)
V_DOWN, V_LEAN, V_UP = (60, 76), (100, 172), (196, 212)
# 5 the lid
LID = [(1211, 555), (1296, 555), (1333, 583), (1246, 583)]
PEEKS = [(30, 66), (200, 240)]
PIT = np.array([30, 16, 18])
EYE, EYE_DIM = np.array([255, 170, 60]), np.array([200, 90, 30])
# 6 the flyer
F_IN, F_BONK, F_LAND, F_FLIP, F_GO, F_OUT = 20, 70, 80, 110, 114, 160
SHIELD_X, FLOOR_Y = 1115, 620


def fetch():
    d = OUT / "anim" / "fly"
    d.mkdir(parents=True, exist_ok=True)
    for i in range(5):
        subprocess.run(["curl", "-sS", "-A", "curl/8", "-o", str(d / ("f%d.png" % i)), S.URL % (FLY_JOB, i)], check=True)
    print("fly fetched")


def fly_frames():
    d = OUT / "anim" / "fly"
    fs = [S.rgba(d / ("f%d.png" % i)) for i in range(5)]
    f0 = fs[0]
    pal = np.unique(f0[f0[..., 3] > 127, :3], axis=0)
    ref = f0[..., 3] > 127
    out = []
    for k, a in enumerate(fs[:4]):
        op = a[..., 3] > 127
        fr = np.zeros(a.shape, np.int64)
        if op.any():
            fr[op, :3] = G.snap(a[op, :3], pal)
        fr[op, 3] = 255
        if k:
            best = min(((dx, dy) for dy in range(-2, 3) for dx in range(-2, 3)),
                       key=lambda s: int(((S.shift(fr, *s)[..., 3] > 0) ^ ref).sum()) + abs(s[0]) + abs(s[1]))
            fr = S.shift(fr, *best)
        out.append(fr)
    return out


def lid_mask():
    im = Image.new("L", (W, H), 0)
    ImageDraw.Draw(im).polygon(LID, fill=255)
    return np.asarray(im) > 0


def peek(img, bg, P, f):
    for a, b in PEEKS:
        if not a <= f < b:
            continue
        t, dur = f - a, b - a
        L = t + 1 if t < 3 else (0 if t == dur - 1 else 2 if t == dur - 2 else 3)
        if L <= 0:
            return
        ys, xs = np.nonzero(P)
        img[ys, xs] = PIT
        img[ys - L, xs] = bg[ys, xs]
        Ps = np.zeros_like(P)
        Ps[ys - L, xs] = True
        face = Ps & ~np.roll(Ps, -1, axis=0)
        img[face] = (img[face] * 0.62).astype(np.int64)
        if L == 3:
            u = t / dur
            blink = int(0.62 * dur) <= t < int(0.62 * dur) + 2
            look = -1 if (u < 0.4 or u >= 0.7) else 0
            cx, ey = 1290 + look, 582
            if not blink:
                for ex in (cx - 4, cx + 3):
                    img[ey, ex] = EYE
                    img[ey, ex + 1] = EYE_DIM
        return


def bez(p0, c1, c2, p1, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, c1, c2, p1))


def flyer(f, fly):
    """(sprite, centre x, centre y) or None. fly frames face left."""
    if f < F_IN or f >= F_OUT:
        return None
    if f < F_BONK:
        t = (f - F_IN) / (F_BONK - F_IN)
        p0, c1, c2, p1 = (1400, 470), (1150, 420), (960, 575), (SHIELD_X - 10, 540)
        x, y = bez(p0, c1, c2, p1, t)
        xp, _ = bez(p0, c1, c2, p1, max(0.0, t - 0.02))
        fr = fly[f % 4]
        return (fr[:, ::-1] if x > xp else fr), x, y
    if f < F_LAND:
        t = f - F_BONK
        x = SHIELD_X - 10 - 2.0 * t
        y = 536 + 0.9 * t * t - 4 * t
        rot = [0, 1, 1, 2, 2, 3, 3, 0, 1, 2][t]
        fr = np.rot90(fly[0], rot)
        return fr, x, min(y, FLOOR_Y - 9)
    if f < F_FLIP:
        fr = fly[0 if (f // 4) % 2 == 0 else 2][::-1]
        jit = [0, 1, 0, -1][(f // 2) % 4]
        return fr, SHIELD_X - 30 + jit, FLOOR_Y - 9
    if f < F_GO:
        return fly[0][:, ::-1], SHIELD_X - 30, FLOOR_Y - 10
    t = (f - F_GO) / (F_OUT - F_GO)
    x = SHIELD_X - 30 + (1400 - SHIELD_X + 30) * t + 5 * math.sin(2 * math.pi * 2.5 * t)
    y = FLOOR_Y - 10 + (420 - FLOOR_Y + 10) * t + 8 * math.sin(2 * math.pi * 3.5 * t)
    return fly[f % 4][:, ::-1], x, y


def vulture(f, vidle, vlean, vflap):
    if f < V_DOWN[0] or f >= V_UP[1]:
        return vidle[(f // 3) % 8], (S.VX, S.VY)
    if f < V_DOWN[1] or f >= V_UP[0]:
        down = f < V_DOWN[1]
        a, b = ((S.VX, S.VY), VG) if down else (VG, (S.VX, S.VY))
        t = (f - (V_DOWN[0] if down else V_UP[0])) / 16
        x = a[0] + (b[0] - a[0]) * t
        y = a[1] + (b[1] - a[1]) * t - 16 * math.sin(math.pi * t)
        return vflap[min(8, 1 + int(t * 16) // 2)], (int(round(x)), int(round(y)))
    if V_LEAN[0] <= f < V_LEAN[1]:
        t = f - V_LEAN[0]
        k = min(8, t // 2) if t < 56 else max(0, 8 - (t - 56) // 2)
        return vlean[k], VG
    return vidle[(f // 3) % 8], VG


def render():
    roll = [S.flipx(f) for f in S.clip("roll")]
    dead = [S.flipx(f) for f in S.clip("dead")]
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
    vidle, vlean, vflap = S.clip("vidle"), S.clip("vlean"), S.clip("vflap")
    fly = fly_frames()
    ball_s = S.rgba(OUT / "stills" / "ball_only.png")
    ball = np.zeros((24, 32, 4), np.int64)
    ball[8:24, 4:28] = ball_s
    ball = S.flipx(ball)
    bys, bxs = np.nonzero(ball[..., 3] > 127)
    ball = ball[bys.min():bys.max() + 1, bxs.min():bxs.max() + 1]
    ball_rx = int(bxs.max())
    hand = [S.rgba(S.HAND / ("f%d.png" % i)) for i in range(9)]
    for fr in hand:
        fr[..., 3] = np.where(fr[..., 3] > 127, 255, 0)
    hh = S.low_row(hand[0]) + 1
    sy = S.GY - S.low_row(roll[0])
    hx, hy = S.XG + ball_rx - 10, S.GY + 3 - hh
    blk = S.block_mask()
    P = lid_mask()
    b, m = T.fighters()
    mock = OUT / "mock2"
    mock.mkdir(exist_ok=True)
    rng = np.random.default_rng(717)
    phases = rng.uniform(0, 2 * math.pi, len(S.FLIES))
    dirs = [rng.uniform(-2.6, -0.5) for _ in S.FLIES]
    for f in range(N):
        bg = np.asarray(Image.open(S.BG / ("f%03d.png" % f)).convert("RGB")).astype(np.int64)
        img = bg.copy()
        peek(img, bg, P, f)
        vf, (vx, vy) = vulture(f, vidle, vlean, vflap)
        G.paste(img, vf, vx, vy)
        img[m] = b[m]
        # the scarab, the hand and the ball (round 1)
        if f < S.T_GRAB:
            x, sf = S.lerp(S.X0, S.XG, f / S.T_GRAB), roll[(f // 2) % 8]
        elif f < S.T_SNATCH:
            x, sf = S.XG, roll[((S.T_GRAB - 1) // 2) % 8]
        elif f < S.T_DEAD:
            x, sf = S.XG, walk[0]
        elif f < S.T_DEAD + 8:
            x, sf = S.XG, dead[1 + f - S.T_DEAD]
        elif f < S.T_UP:
            x, sf = S.XG, dead[8 if (f // 3) % 2 == 0 else 7]
        elif f < S.T_UP + 8:
            x, sf = S.XG, dead[8 - (f - S.T_UP)]
        elif f < S.T_HOME:
            x, sf = S.XG, walk[0]
        else:
            x, sf = S.lerp(S.XG, S.XH, (f - S.T_HOME) / (N - 1 - S.T_HOME)), walk[f % 8]
        G.paste(img, sf, x, sy)
        if S.T_GRAB <= f < S.T_SUNK:
            if f < S.T_GRAB + 4:
                off, hf = S.lerp(hh, 0, (f - S.T_GRAB + 1) / 4), hand[0]
            elif f < S.T_GRAB + 20:
                off, hf = 0, hand[1 + ((f - S.T_GRAB - 4) // 2) % 8]
            else:
                off, hf = S.lerp(0, hh, (f - S.T_GRAB - 19) / 8), hand[0]
            if f >= S.T_SNATCH:
                tx, ty = S.top_point(hf)
                G.paste(img, ball, hx + tx - ball.shape[1] // 2, hy + off + ty - 2, clip_y=S.GY + 1)
            G.paste(img, hf, hx, hy + off, clip_y=S.GY + 1)
        img[blk] = bg[blk]
        # the flyer, in front of the Warden
        fl = flyer(f, fly)
        if fl is not None:
            fr, cx, cy = fl
            G.paste(img, np.ascontiguousarray(fr), int(round(cx)) - fr.shape[1] // 2, int(round(cy)) - fr.shape[0] // 2)
        # the flies (round 1)
        for i, ((fcx, fcy), rx, ry, per) in enumerate(S.FLIES):
            a = 2 * math.pi * f / per + phases[i]
            px, py = fcx + rx * math.cos(a), fcy + ry * math.sin(a) + 1.5 * math.sin(2 * math.pi * f / 12 + i)
            if S.SCATTER[0] <= f < S.SCATTER[1]:
                t = f - S.SCATTER[0]
                s = t / 5 if t < 5 else max(0.0, 1 - (t - 5) / 31) ** 2
                px += 36 * s * math.cos(dirs[i])
                py += 36 * s * math.sin(dirs[i])
            px, py = int(round(px)), int(round(py))
            if 0 <= px < W and 1 <= py < H:
                img[py, px] = S.FLY_DARK
                if (f + i) % 2 == 0:
                    img[py - 1, px] = S.FLY_WING
        Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(mock / ("f%03d.png" % f))
    outputs(mock, fly, vflap)


def outputs(mock, fly, vflap):
    ff = MO.FFMPEG
    subprocess.run([ff, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(mock / "f%03d.png"),
                    "-vf", "scale=iw*2:ih*2:flags=neighbor", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt",
                    "yuv420p", "-crf", "14", "-preset", "slow", "-tune", "animation", "-movflags", "+faststart",
                    str(OUT / "gags2.mp4")], check=True)
    pal = "split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];[b][p]paletteuse=dither=none"
    gifs = {"gags2_scarab.gif": "[0]crop=360:128:60:640,scale=iw*3:ih*3:flags=neighbor," + pal,
            "gags2_right.gif": "[0]crop=376:220:1000:420,scale=iw*3:ih*3:flags=neighbor," + pal,
            "gags2_vulture_flies.gif": "[0]split[s1][s2];[s1]crop=240:168:40:250[v];[s2]crop=146:168:1230:600[f];"
                                       "[v][f]hstack,scale=iw*3:ih*3:flags=neighbor," + pal}
    for name, fc in gifs.items():
        subprocess.run([ff, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(mock / "f%03d.png"),
                        "-filter_complex", fc, "-loop", "0", str(OUT / name)], check=True)
    font = ImageFont.truetype("arialbd.ttf", 22)
    R, V = (1000, 420, 1376, 640), (40, 250, 280, 418)
    shots = [(45, (1180, 520, 1350, 600), 4, "the dead peek"), (215, (1180, 520, 1350, 600), 4, "peek, eyes look left"),
             (50, R, 2, "flyer comes round"), (70, R, 2, "bonk"), (95, R, 2, "on its back, dizzy"),
             (140, R, 2, "wobbles off"), (68, V, 3, "vulture hops down"), (150, V, 3, "leans in by the body"),
             (204, V, 3, "shooed, flaps back")]
    tiles = []
    for f, box, k, lab in shots:
        im = Image.open(mock / ("f%03d.png" % f)).convert("RGB").crop(box)
        tiles.append((im.resize((im.width * k, im.height * k), Image.NEAREST), "%s (f%d)" % (lab, f)))
    cols = 3
    cw = max(t.width for t, _ in tiles)
    rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
    rh = [max(t.height for t, _ in r) + 34 for r in rows]
    sh = Image.new("RGB", (cols * (cw + 10), sum(rh)), (20, 20, 20))
    d = ImageDraw.Draw(sh)
    y = 0
    for r, row in enumerate(rows):
        for c, (t, lab) in enumerate(row):
            x = c * (cw + 10)
            sh.paste(t, (x, y + 32))
            d.text((x + 6, y + 4), lab, fill=(255, 230, 120), font=font)
        y += rh[r]
    sh.save(OUT / "look2.png")
    pc = OUT / "pieces"

    def strip(frs, name):
        h, w = frs[0].shape[:2]
        s = np.zeros((h, w * len(frs), 4), np.uint8)
        for i, fr in enumerate(frs):
            s[:, i * w:(i + 1) * w] = fr.clip(0, 255).astype(np.uint8)
        Image.fromarray(s).save(pc / name)
        return dict(file=name, frame=[w, h], frames=len(frs))

    man = json.loads((OUT / "gags.json").read_text(encoding="utf-8"))
    man["vulture"]["flap"] = strip(vflap, "vulture_flap.png")
    man["vulture"]["ground"] = dict(x=VG[0], y=VG[1], note="beside the body in the game; here the sand right of the rock")
    man["vulture"]["script2"] = ("on a death: flap frames 1..8 at 2 game frames each while hopping in an arc 16 px high "
                                 "to the body, lean as before, and when a fighter comes within 50 px flap back the same "
                                 "way to the rock")
    man["dead_peek"] = {"lid": LID, "eyes": "two ember pixel pairs in the gap, 7 px apart, 1 px under the lid's front",
                        "script": "lid lifts 1 px a frame to 3 px, the gap under it dark, its front edge darkened; "
                                  "eyes look toward the nearest fight, blink once at 62%, the lid drops in 2 frames",
                        "in_game_trigger": "peeks when a fighter falls within 120 px of the lid, 3 s"}
    man["flyer"] = {"fly": strip(fly, "flyer_fly.png"), "faces": "left; mirror it to fly right",
                    "script": "buzz loop 1 game frame a pose; curves in and hits a shield; tumbles in 90 degree turns "
                              "for 10 frames; on its back (the fly frames upside down) jittering 1 px for 2.5 s; rights "
                              "itself and wobbles off the screen",
                    "in_game_trigger": "once a fight or so, at a Warden whose shield is up"}
    (OUT / "gags.json").write_text(json.dumps(man, indent=1), encoding="utf-8")
    print("outputs written")


if __name__ == "__main__":
    {"fetch": fetch, "render": render}[sys.argv[1] if len(sys.argv) > 1 else "render"]()
