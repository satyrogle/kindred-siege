# Crowd soldier melee attacks in shipped 2D and pixel art games (spear, pike, lance)

Label key used on every fact:
- **[DEV]** = developer confirmed (shipped game data, official docs, developer interview)
- **[FAN]** = community, fan wiki, player post, or third party tutorial
- **[OBS]** = my own reading of a video or GIF. NOTE: I could not watch any video or GIF in this pass (the tools only return text). There are no [OBS] facts in this file. Anything about how a game "looks" that is not sourced is in Gaps.

Honest summary of the pass: hard frame data exists for only ONE of the candidate crowd games, and it is not on the brief's list: Battle for Wesnoth (open source, its Spearman's attack is written out in ms in the game files). For Fire Emblem GBA Soldier, Wargroove, Kingdom Two Crowns, Kingdom Rush, Unicorn Overlord, Hero's Hour, Songs of Conquest, Warcraft 2, Advance Wars, Battle Brothers and Total War I found no published frame counts or timings for the common soldier's attack. Those are listed as gaps, not guessed.

## Which games with many small melee units are praised for attacks that read clearly, and what does the soldier's attack look like?

### Takeaway
The only crowd game where the spearman's attack is fully documented is Battle for Wesnoth: a 72 px canvas Spearman holds still for a 180 ms wind up, then the WHOLE BODY travels half a tile toward the target in 145 ms, with a separate swoosh drawing on the last 50 ms before contact, then walks back over 200 ms. The other candidates have praise or production facts on record but no published attack breakdown.

### Cited Findings

**Battle for Wesnoth, Spearman (level 1 common soldier, spear plus shield, hex grid, 3/4 top down view)**
- [DEV] Sprite canvas is 72 x 72 px, feet "around 55 pixel down from the top edge of the canvas". — [Creating Unit Art, Wesnoth wiki](https://wiki.wesnoth.org/Creating_Unit_Art)
- [DEV] Spearman spear attack, south east / south west facing (the closest match to a side on battle facing): animation starts at -325 ms, hit is at 0. Drawings and holds in order: attack-se-1 100 ms, attack-se-2 100 ms, attack-se-3 75 ms, attack-se-3 again with a separate "spearman-swoosh-se" drawing laid over it 50 ms, then back through attack-se-2 120 ms, attack-se-1 80 ms, standing frame 1 ms. That is 3 unique body drawings plus 1 swoosh overlay. — [Loyalist_Spearman.cfg, Wesnoth source](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] Same attack, body travel: offset string is "0:180,0~0.5:145,0.5~0:200". The body stays on its own tile for 180 ms, slides to the half way point toward the target's tile over 145 ms, then slides back over 200 ms. — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] Offset meaning: "0.0 will display the unit in the center of the hex it occupies", "1.0 in the center of the faced hex". — [AnimationWML, Wesnoth wiki](https://wiki.wesnoth.org/AnimationWML)
- [DEV] South facing attack: same -325 ms start and same offset string; holds 100, 100, 75, then 50 with the swoosh overlay, then 50 and 150 on the way back. — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] North east / north west attack: starts -325 ms; holds 80, 80, 75, then 90 with the swoosh overlay, then 70 and 130 back. Offset "0~-0.08:180,-0.08~0.5:145,0.5~0:200": during the 180 ms wind up the body moves BACKWARD 8 percent of a tile before going forward to 0.5. — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] North attack (newer, smoother set): 12 drawings at an even 32 ms each, start -228 ms, offset "0~0.4,0.4~0" (40 percent of a tile, no held wind up in the offset). — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] Hit and miss sounds (spear.ogg / spear-miss.ogg) fire at -100 ms on the 325 ms sets and -64 ms on the north set, so the sound starts before contact. — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] The engine's fallback for ANY melee unit with no attack drawings at all is a body lunge: standing frame with offset "0~0.6:200,0.6~0:200" (60 percent of a tile out in 200 ms, back in 200 ms). — [AnimationWML](https://wiki.wesnoth.org/AnimationWML)
- [DEV] Art guidance: attack animations "at least 4 frames, about 6 frames is optimal"; directional attack drawings are wanted for "any attack that's a straight motion, rather than a slash", spears named as the example. — [Creating Unit Art](https://wiki.wesnoth.org/Creating_Unit_Art)
- [DEV] The Spearman attacks 3 times per exchange (7 damage, 3 strikes), so this animation is built to repeat. — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)

**Dota 2 melee lane creep (3D, but the standard for "crowd fodder whose hit moment must be readable")**
- [FAN, from game data tables] Melee creep attack point 0.467 s, backswing 0.533 s, total 1.0 s, matching its base attack time of 1. An older value for the Dire melee creep was 0.44 s. — [Liquipedia Attack Animation](https://liquipedia.net/dota2/Attack_backswing) (page itself returned 403 to me; numbers are from the search engine's read of it and of [the Gamepedia mirror](https://dota2.gamepedia.com/Attack_backswing))

**Age of Empires 2 Spearman (sprite era isometric, large crowds)**
- [FAN] A player describing the April 2025 attack animation changes says the spearman's attack animation is 1.0 s long and the first hit lands at the 0.5 s mark. Unverified against game data. — [r/aoe2 comment mirror](https://pol1.lr.ggtyler.dev/r/aoe2/comments/1k1a6ox/the_new_attack_animation_changes_actually_nerf/mnmgaah/?context=3)
- [FAN] In AoE2 the damage moment is a data field ("frame delay") counted in frames of the attack animation, scaled by "Frames per Angle" and "Anim Duration". — [AoE forum, frame delay thread](https://forums.ageofempires.com/t/foot-archers-increase-frame-delay-hear-me-out/106104?page=3); [AoEZone post](https://aoezone.net/goto/post?id=642555)

**Fire Emblem GBA (battle screen, side on, the size reference closest to Kindred Siege's style)**
- [FAN] Standard figure height is 32 px for women and 34 px for men on a 248 x 160 frame; the enemy stands roughly 60 px away. — [How to make GBA Fire Emblem battle animations](https://fe-battle-animations.neocities.org)
- [FAN] Timing unit is 1/60 s. Movement frames typically last 2 to 7 frames (33 to 117 ms). Pauses "between raising a weapon and striking" last about 10 to 30 frames (167 to 500 ms). Bulkier units hold each frame slightly longer. Few frames other than standing are shown for just 1 frame. — [same](https://fe-battle-animations.neocities.org)
- [FAN] After the hit command the script stops on the contact pose and waits until the enemy's HP bar has finished draining (C04 ... C01), so the contact hold is as long as the damage, not a fixed count. — [same](https://fe-battle-animations.neocities.org)
- [FAN] Lances: the guide warns against reusing sword motions for a lance because "the motions will look awkward". No lance timing is given. — [same](https://fe-battle-animations.neocities.org)
- [FAN] Screen shake commands exist for heavy steps and landings (C14 heavy, C15 slight). — [same](https://fe-battle-animations.neocities.org)

**Wargroove (Chucklefish)**
- [DEV] "Each of the 30,000+ sprite stills were hand drawn by our small art team and took over 3 years". — [IGF entry](https://igf.com/wargroove)
- [DEV] Each faction's units were entirely re-animated, not reskinned; pixel art needs so many hand drawn frames it is slow and expensive. — [Game Developer interview](https://gamedeveloper.com/design/an-inside-look-at-i-wargroove-s-i-wicked-design-choices)
- No attack frame data found for the Soldier or Pikeman.

**Unicorn Overlord (Vanillaware)**
- [DEV] Because battles play out automatically, the team "paid particular attention to captivating animation". — [Inverse interview with the producer](https://www.inverse.com/gaming/unicorn-overlord-interview-vanillaware)
- [FAN, press] Praised for obsessive detail in character animation. — [Automaton](https://automaton-media.com/en/news/unicorn-overlords-2d-animation-shocks-with-obsessive-attention-to-detail-and-sexiness/)
- No frame data found for Soldier or Hoplite. Note it is high resolution painted art, not small pixel art.

**Kingdom Rush (Ironhide)**
- [DEV] Art and animation were made in Flash, concept and stages in Photoshop. — [Ironhide interview](https://sites.google.com/view/brookspweaver/other-projects/interviews/kingdom-rush-by-ironhide-game-studio)
- No soldier attack frame data found. No Ironhide animation talk found.

**Songs of Conquest (Lavapotion)**
- [DEV] All pixel art made in Aseprite; every animated environment item must have 8 frames at the same frame rate. This is about the environment, not unit attacks. — [80.lv](https://80.lv/articles/mixing-2d-billboards-and-3d-environments-in-a-game/)

**Hero's Hour**
- [FAN] Review notes the game uses asset packs for art. — [RPG Codex review](https://rpgcodex.net/content.php?id=12660). No animation data found.

### Inferences
- Wesnoth timeline, south east facing, worked out from the two strings above (my arithmetic): -325 to -145 ms the man stands on his spot and plays the first drawing and most of the second (wind up, 180 ms, no travel). -145 to 0 ms the body crosses half a tile while the pose goes from drawing 2 to the full thrust drawing 3. The swoosh overlay shows from -50 to 0 ms, so it is only on screen for the last 50 ms before contact. 0 to +200 ms he slides home while the pose reverses (120, 80).
- If a Wesnoth tile is 72 px (the canvas is 72 px and the wiki says the canvas fits a hex; the tile size itself was not on the pages I read), half a tile is about 36 px of BODY travel on a figure about 50 px tall. That is roughly 70 percent of the figure's own height. Kindred Siege's rejected attack moved the body 8 px on a 74 px figure, about 11 percent.
- Wesnoth's engine default for a unit with no attack art at all is a 60 percent tile body lunge. So in that game body travel is the baseline that makes something an attack, and drawn poses are the extra. The rejected Kindred Siege attack had it the other way round (pose only, almost no travel).
- Wesnoth's older hand timed sets (100, 100, 75, 50, 120, 80) are uneven on purpose: long holds on the wind up, shortest hold on the strike, medium on recovery. The newer north set is 12 even 32 ms frames, but its even spacing rides on a body offset that does the accelerating. Even pose spacing with no travel (the three AI in-betweened takes at even 50 ms) has neither.
- Wind up to contact is 325 ms in Wesnoth, 467 ms for a Dota melee creep, about 500 ms for an AoE2 spearman (unverified). Crowd fodder in shipped games takes a third to half a second to deliver a hit. In 50 ms ticks that is 6 to 10 ticks before contact.

### Gaps
- Fire Emblem GBA Soldier, Knight, Cavalier lance attacks: no script or frame count found. The scripts exist as text files in the community FE-Repo on GitHub and on Emblem Anims, but the GitHub listing came back truncated and I could not open a Soldier script. Whether the Soldier steps or hops forward is not sourced here.
- Wargroove Soldier and Pikeman, Kingdom Two Crowns pikemen and knights, Kingdom Rush soldiers, Hero's Hour, Songs of Conquest, Warcraft 2 grunt/footman, Advance Wars infantry, Battle Brothers, sprite era Total War: no frame counts, holds, or pose descriptions found in any text source. The Spriters Resource sheets were not reachable as countable data through the tools I had.
- League of Legends melee minion wind up in seconds: not found (the wiki gives wind up as a percent of attack time, minion value not reached).
- No source found that names any of these games as "praised for clear soldier attacks" specifically. Praise on record is general (Unicorn Overlord, Wargroove art).
- Nobody watched footage in this pass. A frame by frame look at real captures (Wargroove pikeman, FE Soldier, Kingdom Two Crowns pikeman) is still needed and would be the [OBS] column.

## At sprite heights of roughly 32 to 80 px, what do the good ones do to make a thrust readable?

### Takeaway
The documented answers are: move the whole body (Wesnoth, half a tile), hold a wind up several times longer than the strike, put the smear or swoosh only on the strike, and hold the full extension. No source supports reading a thrust from the arm and weapon alone.

### Cited Findings
- [DEV] Body travel: Wesnoth Spearman travels to offset 0.5 (half way to the target's tile) in 145 ms after a 180 ms stationary wind up. — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] Pull back before going forward: the north east facing set moves the body to -0.08 (backward) during the wind up. — [same](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] A swoosh is a separate overlay drawing shown only on the final 50 ms (90 ms on the north east set) before contact, not baked across the whole motion. — [same](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] Thrusts get their own drawing per facing because a straight motion does not read from a reused angle. — [Creating Unit Art](https://wiki.wesnoth.org/Creating_Unit_Art)
- [FAN, professional pixel artist tutorial, not a shipped crowd game] Raymond Schlitter's attack recipe is always 6 frames: 1 anticipation frame with a variable delay, several brief smear frames that carry "the largest jump in motion", 1 follow through frame at full extension held longer, 1 recover frame. — [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- [FAN] Same source: no smear on the anticipation or recover frames, because it distracts from the forward strike. The follow through pushes the weapon "1 more pixel" into the target. The spear holds longer than the sword on both anticipation and follow through. — [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- [FAN] Aseprite forum: a user's 32 x 32 spear thrust did not read; the advice given was more preparation, the spear lifted up and back before the thrust. — [Aseprite community thread](https://community.aseprite.org/t/first-32x32-attack-animations/10492/6)
- [FAN] FE GBA guide: a held pause of 10 to 30 frames between raising the weapon and striking; smears "only display for a fraction of a second" and are drawn by overlaying the frame before and the frame after. — [fe-battle-animations](https://fe-battle-animations.neocities.org)
- [FAN] Tutorial advice that every attack needs at least one anticipation frame for weight. — [itch.io topic, imonk slash tutorial](https://itch.io/post/7564165/view-in-topic)

### Inferences
- The levers, ranked by how well the sources back them: (1) whole body travel of a large fraction of the figure's size, (2) a held wind up 2 to 4 times longer than the strike, (3) the strike itself very short (50 ms smear frames, or 145 ms of travel), (4) a hold at full extension, (5) a swoosh or smear confined to the strike.
- The owner's word "poking" matches what you get with lever 1 missing: the spear arrives but the man does not. Wesnoth solves it with engine side travel on top of only 3 drawings, which matters for Kindred Siege because one shared sprite serves 24 pawns: travel is code, not art.
- A small backward shift in the wind up (Wesnoth's -0.08, about 6 px on a 72 px tile) makes the forward travel bigger without the man ending further forward.

### Gaps
- Exaggerated spear length: no source found that states a shipped game lengthens the spear on the strike frame.
- A step in drawn in the legs (as opposed to sliding the sprite): Wesnoth slides; whether FE GBA Soldier or Wargroove Pikeman draw a foot plant is not sourced.
- Lunge distance in pixels for any game other than Wesnoth: not found.

## What frame counts and holds do they use for wind up, strike, contact and recovery (in ms)?

### Takeaway
Documented timings cluster tightly: wind up 180 to 200 ms held, strike 50 to 150 ms, hold at extension 50 to 150 ms, recovery 50 to 200 ms, whole attack 525 to 550 ms with only 3 to 6 drawings. Spacing is never even.

### Cited Findings
| Source | Label | Drawings | Wind up | Strike | Contact / extension hold | Recovery | Total |
|---|---|---|---|---|---|---|---|
| Wesnoth Spearman, SE facing | DEV | 3 body + 1 swoosh | 100 + 100 ms (2 drawings), body still for 180 ms | 75 ms thrust drawing + 50 ms same drawing with swoosh; body travels 145 ms | hit at end of swoosh frame, no extra hold | 120 + 80 ms, body returns over 200 ms | 525 ms |
| Wesnoth Spearman, S facing | DEV | 3 body + 1 swoosh | 100 + 100 | 75 + 50 (swoosh) | 50 ms on the thrust drawing after the hit | 150 | 525 ms |
| Wesnoth Spearman, NE facing | DEV | 4 body + 1 swoosh | 80 + 80, body backs up 8% | 75 + 90 (swoosh) | hit lands inside the 90 ms swoosh frame | 70 + 130 | 525 ms |
| Wesnoth Spearman, N facing | DEV | 12 | even 32 ms each, hit about frame 7 (start -228 ms) | | | | 384 ms |
| Slynyrd spear (tutorial) | FAN | 6 | 200 | 50, 50, 50 | 150 | 50 | 550 ms |
| Slynyrd sword (tutorial) | FAN | 6 | 100 | 50, 50, 50 | 100 | 50 | 400 ms |
| Slynyrd hammer (tutorial) | FAN | 6 | 250 | 50, 50, 50 | 300 | 100 | 800 ms |
| FE GBA general rule | FAN | n/a | pause 10 to 30 frames = 167 to 500 ms | movement frames 2 to 7 frames = 33 to 117 ms each | holds until HP drain ends | example script: 3 frames (50 ms) per pose | n/a |
| Dota 2 melee creep | FAN (game data) | 3D | 467 ms to damage | | | 533 ms backswing | 1000 ms |
| AoE2 spearman | FAN, unverified | not found | about 500 ms to damage | | | about 500 ms | about 1000 ms |

Sources for the table: [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg); [AnimationWML](https://wiki.wesnoth.org/AnimationWML); [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation); [fe-battle-animations](https://fe-battle-animations.neocities.org); [Liquipedia Attack Animation](https://liquipedia.net/dota2/Attack_backswing); [r/aoe2 comment mirror](https://pol1.lr.ggtyler.dev/r/aoe2/comments/1k1a6ox/the_new_attack_animation_changes_actually_nerf/mnmgaah/?context=3)

- [FAN] Slynyrd does not map each ms value to a named phase on the page; the mapping in the table (first value = anticipation, three 50s = smear, fifth = follow through, sixth = recover) follows the phase order he lists. — [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- [FAN] FE GBA example melee script in the guide: wind up drawings attack01 to 03, post hit drawings 04 to 06, return drawings 07 to 09, each at 3 frames (50 ms). 9 drawings. — [fe-battle-animations](https://fe-battle-animations.neocities.org)

### Inferences
- On a 50 ms tick, the Slynyrd spear maps exactly: 4 ticks wind up hold, 3 ticks of strike (one drawing per tick), 3 ticks held at extension, 1 tick recover = 11 ticks. The Wesnoth SE set rounds to 4 ticks wind up (2 drawings, 2 ticks each), 2 to 3 ticks strike with travel, 4 ticks recovery = about 10 to 11 ticks.
- Both documented spear attacks spend more time NOT moving (wind up hold plus extension hold or recovery) than moving. In Slynyrd's spear 350 of 550 ms are holds; the strike is 150 ms. In Wesnoth 180 ms is a stationary wind up and travel is 145 ms.
- Drawing count is low everywhere: 3 body drawings (Wesnoth), 6 (Slynyrd), 9 (FE guide example). More in-betweens was not how any of them got the read; Wesnoth's 12 frame north set is the exception and it still rides on a 40 percent tile lunge.

### Gaps
- Real frame data for FE GBA Soldier/Knight lance, Wargroove, Kingdom Two Crowns, Kingdom Rush, Advance Wars infantry, Warcraft 2: not found.
- AoE2 spearman frames per angle and frame delay from the data files: not found (fandom wiki returned an error, Liquipedia page was empty).
- Whether Wesnoth's 325 ms is typical of all its melee units or specific to the Spearman was not checked.

## How does the man hit react in these crowd games?

### Takeaway
Documented reactions are small and cheap: Wesnoth plays a 2 drawing defend pose plus a 100 ms red tint, with no knockback travel. FE GBA holds the attacker on contact while the HP bar drains. No source found describes knockback for common soldiers in a crowd.

### Cited Findings
- [DEV] Wesnoth Spearman's defend animation is 2 drawings (defend-2, then defend) with a hit sound; separate drawings for north facings. — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [DEV] Wesnoth art guidance: defense animations are "usually 2 frames long not including the base frame". — [Creating Unit Art](https://wiki.wesnoth.org/Creating_Unit_Art)
- [DEV] On a hit the engine's defend shorthand tints the victim red: blend_color 255,0,0 at ratio "0.5:50,0.0:50", which is 50 percent red for 50 ms then back to normal over the next 50 ms. The flash is skipped when damage is 0. — [AnimationWML](https://wiki.wesnoth.org/AnimationWML)
- [DEV] Attacker and victim animations share one clock with the hit at time 0; the victim's hit sound is typically placed slightly before, around -25 ms. — [AnimationWML](https://wiki.wesnoth.org/AnimationWML)
- [DEV] Wesnoth plays different sounds for hit and miss on the attacker's side (spear.ogg vs spear-miss.ogg). — [Loyalist_Spearman.cfg](https://raw.githubusercontent.com/wesnoth/wesnoth/master/data/core/units/humans/Loyalist_Spearman.cfg)
- [FAN] FE GBA: after the hit command the attacker's animation pauses until the defender's HP finishes depleting, then returns to standing. A dodge is a 3 drawing move: transition 3 frames, dodged pose, transition back 3 frames. — [fe-battle-animations](https://fe-battle-animations.neocities.org)

### Inferences
- In Wesnoth the victim's whole reaction costs 2 drawings and a tint and lasts on the order of 100 to 200 ms. The read of "he got hit" comes from the attacker's body arriving at the half way point plus the flash, not from the victim being thrown.
- For a crowd of up to 32 fighters, a pose swap plus a 100 ms tint per victim is the documented low noise option. Kindred Siege's own fight-feel stack already covers flash and freeze, so this finding only confirms that crowd games keep the victim's reaction small.

### Gaps
- Knockback distances for crowd soldiers in any game: not found.
- What the victim does in Wargroove, Kingdom Two Crowns, Kingdom Rush, Hero's Hour, Unicorn Overlord (flinch, flash, nothing): not found in text sources, needs footage.
- Whether Dota or League creeps play any flinch when hit: not found.
