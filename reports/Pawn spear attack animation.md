# Make the pawn lunge, then hold

Bad news first. No source gives a number for how far a 74 px man must travel, nobody in this research watched footage of any game, and the route I recommend has not been tried on the pawn. What the sources do agree on is clear. The attack reads as a poke because the man does not go with the spear, every drawing lasts the same time, and nothing is held. The fix is **four key drawings, not more in betweens**: a wind up held 200 ms, a strike of one to three drawings at 50 ms each while the whole body moves forward, a full reach pose held 150 ms or more with the tip inside the target, then a short recovery. That is about 11 ticks, 550 ms. The body travel is a display slide done in code, so one sprite serves all 24 pawns. The best documented reference for a crowd spearman is Battle for Wesnoth, with Slynyrd's spear timing for the ticks and Fire Emblem GBA for the held contact. The three AI takes failed for reasons PixelLab's own reference predicts, so drop that route. Use PixelLab's skeleton tool on the approved pawn to get the key poses, then do timing, spear, head and smear by hand in Aseprite.

*Labels. DEV means the game's own files or the studio's own words. FAN means a tutorial, wiki, forum or player. Inference means my reasoning, not a source. Nothing here was checked in the game.*

## The rejected takes match the sourced poke list point for point

No source uses the word "poke". The list below is built from separate critiques, and it fits your rejection exactly (inference).

**No stored energy.** A pixel artist posted a 32 px spear thrust that did not read. The advice was that the spear "should draw back before thrusting forward", like a real jab, and the fix was lifting the spear up and back first (FAN, [Aseprite community](https://community.aseprite.org/t/first-32x32-attack-animations/10492)). Jonathan Cooper says too little anticipation leaves a strike "without weight" (DEV, [Game Developer](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)). Skullgirls' lead animator says even one frame of anticipation makes a move read much better (FAN summary of a GDC talk, [80.lv](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations)).

**The man does not go.** An 8 px lean on a 74 px man is about 11 percent of his height. In Wesnoth the spearman's body slides half a tile, which is roughly 70 percent of his height if a tile is 72 px (inference, the tile size was not on the pages read). Wesnoth's engine gives any melee unit with no attack art at all a body lunge of 60 percent of a tile, out in 200 ms and back in 200 ms (DEV, [Wesnoth AnimationWML](https://wiki.wesnoth.org/AnimationWML)). In that game travel is what makes something an attack, and drawn poses are the extra. The rejected pawn had it the other way round (inference).

**Even timing.** Powerhoof's rule is "linger on the extremes" and rush the middle (DEV, [Powerhoof](https://www.powerhoof.com/?p=850)). Slynyrd's spear holds the wind up four times as long as a strike drawing, and the full reach three times as long (FAN, [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)). Every drawing at 50 ms is the opposite of every source read.

**Nothing held after the reach.** Cooper says a weapon that goes out with nothing after it looks light, and that weight is added at the end with strong held poses (DEV, [Game Developer](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)). Slynyrd holds the follow through longer "to show commitment" (FAN, [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)).

**Morphing in betweens.** Powerhoof says true midpoint in betweens are rare. Most are copies of the nearer key nudged a little (DEV, [Powerhoof](https://www.powerhoof.com/?p=850)). Dead Cells keys attacks pose to pose and lets effects carry the motion (DEV, [Game Developer](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-)). An AI that paints a smooth middle is automating the one part good attacks leave out (inference).

## Four key drawings: a punch with a step

Real spear work with a shield is a punch, not an arm sliding a stick. With the underarm grip the shaft lies along the forearm, level with the ground, and goes over the shield rim. Power comes from turning the shoulder, like a boxer's punch (FAN, [Tastes of History](https://www.tastesofhistory.co.uk/post/about-history-the-spear-part-two)). A fencing school gives the order: **spear first, body second, feet last**, and the lunge ends with a step of the front foot. Recovery runs backwards, foot first, then the spear (FAN, [Academie Duello](https://www.academieduello.com/blog/attacks-of-the-spear)). The underarm grip is the better pick for a side view, because the shaft stays level and points at the target (inference).

From that, the poses (inference, built from the sources above):

| Drawing | What the body does | Why |
|---|---|---|
| 1. Ready | The approved idle | Already exists |
| 2. Wind up | Spear hand pulled back behind the body. Chest turned away so the shield shoulder leads. Weight on the back leg. Body a few pixels back | Draw back before the thrust (Aseprite thread). Wesnoth backs the body up 8 percent of a tile here |
| 3. Strike | The tip leaves first. One smear streak along the shaft. Front foot off the ground | Spear, then body, then feet |
| 4. Full reach | Back leg straight. Front foot landed further forward, knee bent. Hips ahead of the back foot. Spear shoulder turned past the shield. Arm fully out, body lower | The lunge. Leading with the wrong leg looks weak (FAN, [Polycount](https://polycount.com/discussion/comment/2515350/)) |
| 5. Settle and recover | Foot comes back first, then the spear. One frame a pixel past rest, then idle | Overshoot bounce (FAN, [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)) |

Drawings 2 and 4 carry the read. Get those two right by hand. The rest are nudged copies or a smear. Six drawings is Slynyrd's standard for every weapon, and he says pixel art can get away with fewer. Wesnoth's spearman uses **three body drawings plus one swoosh** (DEV, [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)). PixelLab's own reference says the same thing for small sprites: "pose bigger than life" ([PixelLab docs](https://www.pixellab.ai/docs)). Stretching the arm or spear at full reach is fine, players do not notice (FAN, [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks); [80.lv](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations)).

A quick test for any new take: fill the wind up and the full reach with black. If the two shapes do not look clearly different, it will poke (inference).

## Eleven ticks: hold, snap, hold

The two documented spear attacks land almost on top of each other, and both fit 50 ms ticks.

| Source | Label | Drawings | Wind up | Strike | Hold at reach | Recovery | Total |
|---|---|---|---|---|---|---|---|
| Wesnoth Spearman, south east facing | DEV | 3 body, 1 swoosh | 100 + 100 ms, body still for 180 ms | 75 ms, then 50 ms with the swoosh. Body travels for 145 ms | Hit lands at the end of the swoosh frame | 120 + 80 ms, body slides home over 200 ms | 525 ms |
| Slynyrd spear | FAN | 6 | 200 ms | 50, 50, 50 ms | 150 ms | 50 ms | 550 ms |
| Fire Emblem GBA, general rule | FAN | varies | Pause of 167 to 500 ms before the strike | 33 to 117 ms per drawing | Held until the health bar stops falling | about 50 ms per pose | not given |

Sources: [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg), [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation), [Fire Emblem GBA animation guide](https://fe-battle-animations.neocities.org).

Both spear attacks spend more time still than moving. In Slynyrd's, 350 of 550 ms are holds. Spacing is never even.

**My schedule for the pawn (inference):**

| Ticks | Time | Drawing | Body |
|---|---|---|---|
| 4 | 200 ms | Wind up, held | Slides back a few pixels |
| 2 to 3 | 100 to 150 ms | Strike, smear on the last one or two | Slides forward the full distance |
| 3 or more | 150 ms or more | Full reach, held. **The damage tick is the first tick of this drawing** | Stopped. Tip inside the target |
| 2 to 4 | 100 to 200 ms | Settle, then recover | Slides home, foot first |

This agrees with the earlier research. A telegraph needs about 5 ticks for a viewer watching many fighters (second hand, [4Gamer](https://www.4gamer.net/games/364/G036471/20210722007/)). A community frame count of Fire Emblem found contact held **8 frames or more**, about 133 ms, and a fan clip with even holds looked floaty (FAN, [Lost Worlds blog](https://lost-worlds.neocities.org/blog/2024/10/20/fire-emblem-animation/)). Other crowd games take a third to half a second to deliver a hit: 325 ms in Wesnoth, 467 ms for a Dota 2 melee creep (FAN from game data, [Liquipedia](https://liquipedia.net/dota2/Attack_backswing)).

**Body travel.** Wesnoth is the only game with a number, and it is big: half a tile in 145 ms after 180 ms of standing still. The travel is in the engine, not the art. That suits one sprite shared by 24 pawns (inference). The slide is a display offset. The sim position does not change. A small step back in the wind up makes the forward move bigger without ending further forward. **How many pixels on our pawn: no source says.** Your 8 px rejection is the only data point. The honest way to settle it is three distances side by side, for example 16, 28 and 40 px, and you pick (those three numbers are my guess).

**Sound.** Wesnoth starts the spear sound 100 ms before contact (DEV, same file).

## The spear stops in him, and he barely moves

**Contact is sold by the hold.** The tip overlaps the target on the reach drawing and stays there. Slynyrd pushes the weapon "1 more pixel" into the target on the follow through (FAN, [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)). A tip that stops short, or leaves on the next tick, is the poke (inference). No source says how many pixels of overlap.

**The hit must be lined up by hand.** The Dead Cells wiki notes the hit frame is separate from the picture and can drift (FAN, [Dead Cells wiki](https://deadcells.wiki.gg/wiki/Mechanics)). GDQuest switches the hitbox on inside the animation so it matches the impact (FAN, [GDQuest](https://gdquest.com/library/juicy_attack)).

**One smear, strike only.** Slynyrd: smears are "few and fast", one is usually enough, and never on the wind up or recovery, where they "noisily distract" (FAN, [Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks), [Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)). Wesnoth's swoosh is a **separate overlay drawing** shown only for the last 50 ms before contact (DEV, [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)). That is the answer to baked effects: the streak and the spark live on their own layer, never in the body frames. With 24 pawns, one drawing in one or two colours is enough (inference). No source read recommends speed lines.

**The man hit reacts small.** Wesnoth's victim plays a two drawing defend pose and gets a red tint, 50 percent for 50 ms, fading over the next 50 ms. No knockback (DEV, [AnimationWML](https://wiki.wesnoth.org/AnimationWML), [Creating Unit Art](https://wiki.wesnoth.org/Creating_Unit_Art)). GDQuest adds a white flash and a knock that starts fast and dies away (FAN, [GDQuest](https://gdquest.com/library/juicy_attack)). Sakurai's rule is that attacker and victim freeze for the same time, bigger damage freezes longer, and he keeps it short when many fight at once (DEV via translation, [Source Gaming](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/)). For a pawn, which is the lightest hitter: a flinch pose, a 100 ms flash, a jolt of 1 or 2 px, little or no freeze. Save freeze and shake for heavy blows (inference). No source gives knockback distances for crowd soldiers.

## Which reference to take

**Battle for Wesnoth's Spearman for the motion.** It is the only crowd spearman whose attack is written out in full, in the game's own files. It is a spear and shield man on a 72 px canvas, close to our 74 px. It gives the travel, the stationary wind up, the swoosh as an overlay and the small victim reaction. Its camera is top down three quarter, not side on, so take the numbers, not the look.

**Slynyrd's spear for the ticks.** His 200, 50, 50, 50, 150, 50 ms already sits on 50 ms steps. It is a tutorial, not a shipped crowd game.

**Fire Emblem GBA for the held contact and the style.** It is already the art reference, and it is side on. But the bad news stands: **no frame data for the Soldier or any lance user was found.** The guide only warns that reusing sword motions for a lance "will look awkward". Whether the Soldier steps forward is not sourced.

Wargroove, Kingdom Two Crowns, Kingdom Rush, Unicorn Overlord, Hero's Hour, Songs of Conquest, Warcraft 2, Advance Wars and Battle Brothers: no attack frame counts or pose descriptions were found for any of them. No source names any game as praised for clear soldier attacks in particular.

## Why the AI takes failed, and the route that fits

Each failure is documented behaviour, not bad luck (all from the [PixelLab reference](https://www.pixellab.ai/docs) as returned by its own help tool on 20 Nov).

| What you rejected | Why it happened |
|---|---|
| Morphing in betweens | Pinning a first and last frame is called "interpolation". The end frame is "a TARGET, not a frame", so the strike pose is not even guaranteed to appear |
| Changing head | A free image edit has no identity lock. PixelLab's help agent says pinned endpoints "do not guarantee identical character details between frames" |
| Baked effects, melting spear | There is "no weapon field". The docs warn that weapons and shields can vanish or melt. The agent's advice was to keep the spear on a separate layer. Nothing documented on baked trails |
| Even timing | These tools return evenly spaced frames. Timing is always a hand job afterwards (inference) |

Outside tests say the same. In a knight walk "a weapon changes thickness between frames", and the verdict was "80% there instantly, 20% manual" (FAN, [techsy.io](https://techsy.io/en/blog/meshy-vs-higgsfield-vs-pixellab)). There are no weapon templates at all. Every humanoid template is a punch, kick, walk or fall.

**The route (inference, untested on the pawn):**

Make only the key poses with the skeleton tool, from the approved pawn frame. PixelLab says of `animate_with_skeleton_v3`: "Every frame is drawn from the one reference image, so the character keeps its identity while the pose is exactly what you send." It takes 3 to 15 frames and costs 2 to 4 generations. It has a built in `stab` move and an energy setting. Ask for 3 to 5 poses, not a full clip. Pass the pawn's exact palette so every frame uses only those colours.

Then finish by hand in Aseprite. Copy the approved head and helmet pixels onto every frame, moved by whole pixels only. In a thrust the head does not change shape, so this removes the changing head for good. On the website, "fixed head: always" does the same job and "works best when the head doesn't need to move much" ([PixelLab docs](https://www.pixellab.ai/docs/tools/animate-with-skeleton)). Draw the spear yourself as one straight sprite at two or three angles and place it per frame. Never let the model draw it. Put the smear on its own layer. Set the frame times to the table above. If one limb is wrong, freeze the other frames and repaint only that limb. Check each frame against the idle with onion skin for height and foot position. The pawn's existing hit and death clips are also a pose bank and may give a start for the wind up.

The forward slide goes in code, not in the art.

**Routes to drop.** Pinned frame interpolation, for the reasons above. Image to video then pixelate: smooth motion is the wrong goal, and this project already rejected it twice. Templates: no spear. A cutout rig for the body: turning limbs breaks the pixel grid at this size ([Spine forum](https://ko.esotericsoftware.com/forum/d/16842-how-to-keep-pixels-straight-when-animating-pixel-art)). It is fine for the spear alone, since that is a rigid stick moved by whole pixels.

**A route for later.** Dead Cells was made by one artist with 3D models rendered small, and retiming took minutes (DEV, [Game Developer](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-)). It pays off across many units and many attacks. It is too much setup for one clip, and matching it to the existing pawn is untested.

**What is thin here.** The skeleton tool is marked beta, and its identity claim is the seller's own. No user report was found on how it holds a helmet at 74 px, or how it compares with pinned frames for weapon attacks. No source gives hours per animation for any route. One mode of PixelLab returns a bigger canvas with no way to keep the size, so the frames may need lining up again on the feet.

## What no source covered

How far the body should travel in pixels. How many pixels the tip should sink into the target. Whether the body drop in the lunge reads at 74 px. Any frame data for the Fire Emblem Soldier or the other crowd games on the list. Saint11's attack tutorials, whose advice sits inside images that could not be read. Any pixel animator on record about AI in betweens for combat. Any rule tying drawing count to sprite height. Real footage of any game, which nobody watched.

## Conclusion

The research moves the problem out of the frames. The three AI takes tried to fix a poke by adding drawings between the poses. The sources say the read comes from three things that are not in between drawings at all: the body slide, the hold lengths and the stopped contact. Two of those are numbers in code. So the art job shrinks to two drawings that must be right, the wind up and the full reach, and the tools only have to make those two without changing the man.

That also gives a cheap way to find out before any new art. Take the approved idle and the best existing strike frame, add the slide and the hold schedule in code, and look at three travel distances side by side. If the attack already reads as committed with poor poses, the route above is safe to spend on. If it still pokes, the missing piece is the pose, and the black fill test on the wind up and full reach says which one.

Verdict: LIKELY. The timing and the travel rule rest on one shipped game and one tutorial that agree. The pixel distance and the production route are untested.
