# Spear thrust and lunge animation craft for a small pixel art pawn

Scope note. 74 px spearman with round shield, side on, 50 ms sim ticks. Not re-researched (already known to the team): Fire Emblem GBA General timing, Sakurai hit stop, Dead Cells pose to pose.
Source quality note. Slynyrd (Raymond Schlitter), Jonathan Cooper (Game Anim), Mariel Cartwright (Skullgirls, via an 80.lv write up), Powerhoof and Academie Duello are named practitioners. Forum posts are marked as such. Several sources the brief asked for could not be read at all; those are listed under Gaps and nothing is attributed to them.

## 1. What do pixel art and 2D animation teachers say about attack animation at small sizes?

### Takeaway
An attack is four phases (anticipation, strike, follow through, recovery) and at small sizes the easing is done with hold lengths, not with extra drawings: long hold on the wind up, 50 ms drawings through the strike, long hold on the extended pose, short recovery. The one named source with spear numbers (Slynyrd) gives 200, 50, 50, 50, 150, 50 ms over 6 frames, 550 ms total.

### Cited Findings
- Slynyrd Pixelblog 56: every attack is done in 6 frames. Spear frame times are 200, 50, 50, 50, 150, 50 ms, total 550 ms. Sword is 100, 50, 50, 50, 100, 50 (400 ms). Hammer is 250, 50, 50, 50, 300, 100 (800 ms). Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- Same post: the phases are anticipation (1 frame), strike with smear (several brief frames), follow through (1 frame), recover (1 frame). The spear's phase split is stated to be the same as the sword's; mapping it to the timings gives anticipation 200 ms, three strike frames at 50 ms, follow through 150 ms, recover 50 ms. The per frame mapping is the reader's, the article gives only the list of times. Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- Same post: the follow through is held longer to show commitment and the weapon's weight; heavier weapon means longer anticipation, follow through and recovery. Longer wind up costs input delay (matters less for an auto battler). Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- Slynyrd Pixelblog 9: weight is shown by adding frames or by holding certain frames longer. Hold the follow through "a slight moment longer" than the other frames to suggest a heavy weapon. Pixel art games "can get away with even fewer frames than my examples". Source: [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- Slynyrd Pixelblog 9: overshoot on recovery. After the recovery frame, move the stance one pixel past rest for one frame for a bounce. The faster the motion, the bigger the overshoot. Source: [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- Slynyrd Pixelblog 9: exaggerating the arm or weapon at full extension adds looseness and range. Straight pierce motions cover a narrower area than a slash so they need more precision to line up with the target. Source: [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- Powerhoof (pixel art studio): rough out the anticipation pose and the end pose first, play them back and fix timing before drawing any inbetween. "Linger on the extremes" and rush through the middle. Most inbetweens are copies of the nearer key nudged a little ("cushioning" frames); true midpoint inbetweens are rare. The transition is hinted with a big swipe instead of being fully drawn. Source: [Powerhoof](https://www.powerhoof.com/?p=850)
- Mariel Cartwright (Skullgirls lead animator, GDC 2014, as summarised by 80.lv): with few frames, pick the important moments and emphasise them. "Having even a frame of anticipation will make your move much better in terms of readability." Overshoot: hold one frame past the pose, then pull back. Distort or break limbs for power, players will not notice. "You don't have to make every frame perfect as long as your motion is readable." Source: [80.lv](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations)
- Jonathan Cooper (Game Anim): too little anticipation leaves a punch or swing without weight. Bigger attacks get longer anticipation. A weapon that swings instantly looks light, so weight is added at the end: fast in, slow out, with strong poses held in the follow through. Poses are accentuated and held longer than in reality so they read from a distant camera. Source: [Game Developer, Game Anim excerpt](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)
- Cooper: an arm recoiled then outstretched "gives a faster punch over 2 frames than it does over 5". Source: [Game Developer, Game Anim excerpt](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)
- Capcom's Street Fighter V column: an attack has three parts, startup (from the start until the hitbox appears), active frames (hitbox out), recovery. Source: [Capcom CFN column](https://game.capcom.com/cfn/sfv/column/131432)
- A pixel animation guide (low authority, commercial tool site): pixels cannot be spaced finely, so easing is controlled mainly through frame timing; draw contact poses first, then inbetweens. Source: [sprite-ai guide](https://www.sprite-ai.art/guides/animation-principles)

### Inferences
- Slynyrd's spear schedule (200, 50, 50, 50, 150, 50 ms) already lands on 50 ms ticks, so it can be used as is: 4 ticks wind up, 3 ticks strike, 3 ticks extended hold, 1 tick recover, 11 ticks total.
- The rejected take (every drawing held 50 ms) is the exact opposite of every source here. All of them make the wind up and the extended pose several times longer than the strike drawings. Ratio in Slynyrd's spear: anticipation 4x, follow through 3x the length of a strike frame.
- For many pawns on a distant camera, Cooper's "held longer than reality" and Cartwright's "emphasise the important moments" both point to fewer, stronger, longer held poses over smooth motion.

### Gaps
- Pedro Medeiros (Saint11): his tutorial index (saint11.art) only returned GIF file names (AttackSheet.gif, TopDownAttack.gif, Impact-export.gif, MotionBlur.gif, Easings.gif) with no readable text. His advice is inside the images. Not read, nothing attributed to him. Someone should open those GIFs by eye.
- Brandon James Greer, AdamCYounis, MortMort, Pixel Pete, Jason Schleifer: nothing citable found by search (their material is video). No claims attributed.
- Richard Williams, Animator's Survival Kit: no direct passage retrieved. One blog recalls the book saying anything under about 4 film frames does not read, which is second hand and unverified ([Animator Island](https://www.animatorisland.com/?p=4041)).
- No GDC talk text on Hollow Knight, Skul, Blasphemous, Owlboy or Children of Morta attack timing was retrieved.
- Fighting game frame data for a named spear thrust (Dustloop, SuperCombo) was not retrieved.

## 2. Spear and polearm specifically: real technique and how games stylise it

### Takeaway
In real spear work the order is spear first, body second, feet last, and the committed thrust is a lunge on the front foot with the rear leg driving. With a shield the thrust is one handed, goes over the shield rim, and the power comes from shoulder rotation like a punch; a strong thrust means stepping forward and opening the unshielded side. So a believable shield and spear thrust is a punch with a step, never an arm sliding a stick.

### Cited Findings
- Academie Duello (HEMA school): order of movement is spear, then body, then feet. Firm footed strike: feet planted, extend the spear, body follows. Lunge: same, then "follow with a step with the front foot". Recovery runs in reverse order (step back first, then withdraw the spear). Keep the point high enough to cover the head, especially on recovery. Source: [Academie Duello, Attacks of the Spear](https://www.academieduello.com/blog/attacks-of-the-spear)
- Academie Duello: long strike, the rear (base) hand pushes the shaft through the lead hand "until your hands meet". Passing strike: shoulders twist, back foot passes forward, body ends profiled with arms extended; a heavy spear may drop its point on recovery. (Two handed, so only the body order carries over to a shield pawn.) Source: [Academie Duello](https://www.academieduello.com/blog/attacks-of-the-spear)
- HEMA lunge mechanics, via search summary of three fencing sources: weapon arm deploys first, then the rear leg straightens and the front knee bends, carrying hips and torso forward to the end of the lunge. Sources: [David Biggs, The lunge and its mechanics](https://davidbiggs.substack.com/p/the-lunge-and-its-mechanics-part), [Guy Windsor, Max Your Lunge](https://guywindsor.net/2022/04/max-your-lunge/), [Long Edge Fencing wiki](https://wiki.longedgefencing.com/lep_basic_thrust_actions). These were read as search snippets only, not full pages.
- One handed spear with shield, underarm grip: spear lies along the underside of the forearm, thumb on top, roughly parallel to the ground at about shoulder height, butt under the elbow. It thrusts over the shield rim without moving the shield. Power comes from shoulder rotation and a "boxing-style punch". Targets switch quickly between face or throat and lower legs. Reported as the least tiring grip, with over 83% of strikes on target in the cited test (Matthew). Source: [Tastes of History, The Spear part two](https://www.tastesofhistory.co.uk/post/about-history-the-spear-part-two)
- One handed spear with shield, overarm grip: gripped near the centre of the haft, forearm vertical, upper arm about parallel to the ground ("icepick grip"). The thrust arcs downward at chest and abdomen. The forearm can hit the shield rim and shorten the thrust. Powerful thrusts involve stepping forward with weight on the front foot, which exposes the unshielded side. Tiring to hold. Source: [Tastes of History](https://www.tastesofhistory.co.uk/post/about-history-the-spear-part-two)
- Popular history sites say hoplites usually opened with an overarm thrust over the shield at face or neck, then jabbed above and below the shield. Source: [World History Encyclopedia, Hoplite](https://www.worldhistory.org/Hoplite/). Which grip was normal is contested between sources ([Tastes of History](https://www.tastesofhistory.co.uk/post/about-history-the-spear-part-two) argues for underarm).
- Forum claim (non scholarly, contested in its own thread): to put any force into the spear a hoplite has to turn sideways on, which puts him behind the middle of his shield. Source: [RomanArmyTalk](https://romanarmytalk.com/rat/printthread.php?tid=18729)
- Game stylisation, Slynyrd: the spear's underhand idle grip is carried into the attack, weapon stays in the same hand in every direction. Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- Game stylisation, practice guide: a lunge or thrust commits forward momentum, and the character should physically move forward during the animation. Source: [MoCap Online melee guide](https://mocaponline.com/blogs/mocap-news/sword-melee-animation-guide) (vendor blog, read as a search snippet).
- Polycount forum critique of a stepping stab (search snippet): leading with the opposite leg in a lunge makes it look weak; dip lower and let the tip trace an arc. Source: [Polycount](https://polycount.com/discussion/comment/2515350/)
- Aseprite community critique of a 32 px spear thrust: the spear "should draw back before thrusting forward", like a real jab or punch, for most power at impact (vegeta897); increase the preparation and use a smear to convey velocity (Ethan_Buttazzi). The author's fix was lifting the spear up and back before the thrust. Source: [Aseprite community thread](https://community.aseprite.org/t/first-32x32-attack-animations/10492)

### Inferences
- Pose recipe for a shield and spear thrust, built from the above: (a) wind up: spear hand drawn back to the rear hip or shoulder, torso rotated away so the shield shoulder leads, weight on the rear leg, shield forward; (b) extension: rear leg straight, front foot stepped forward and knee bent, hips ahead of the rear foot, spear shoulder rotated forward past the shield, arm fully out; (c) recovery in reverse order: foot back first, then the spear.
- The real order (spear tip starts moving a beat before the body) suggests the first strike drawing can already show the point leaving while the foot is still lifting. That gives the tip the lead and keeps the body mass arriving on the contact drawing.
- The underarm grip is the better pick for a side on read: the shaft stays horizontal and points straight at the target, and it clears the shield rim. Overarm arcs downward and the forearm fights the shield rim.
- Opposite leg warning (Polycount) plus the Academie Duello lunge both say: the front foot that steps is the lead foot under the shield side, and the body drops lower as it goes.

### Gaps
- No source gives lunge distance as a number (body lengths or pixels). How far a 74 px pawn should travel is not sourced. The owner's rejection of an 8 px lean is the only data point.
- No reliable historical source on hoplite footwork was found; the footwork above is from later two handed spear and fencing lunge material.
- No named game (Hollow Knight, Dead Cells spear, Fire Emblem lance, Dark Souls spear) was broken down frame by frame for the thrust.

## 3. How many unique drawings does a readable attack need at 32 to 80 px, how are they held, and which matter most?

### Takeaway
Six drawings is the named standard (Slynyrd), and the two that carry the read are the wind up and the fully extended pose; they get the long holds. The middle is one to three fast drawings, often a smear, and inbetweens are mostly nudged copies of the keys.

### Cited Findings
- 6 frames for every weapon attack, split 1 anticipation, 3 strike, 1 follow through, 1 recover. Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- Pixel art can use even fewer frames than Slynyrd's examples. Source: [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- The anticipation pose and the end pose are the keys to draw first; linger on those extremes, rush the middle. Source: [Powerhoof](https://www.powerhoof.com/?p=850)
- Most inbetweens are copies of the nearer key, adjusted; some are cushioning frames (anticipation pose nudged slightly toward the next frame); some overshoot the pose. Source: [Powerhoof](https://www.powerhoof.com/?p=850)
- Even one frame of anticipation makes the move read much better. Source: [80.lv on Cartwright](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations)
- Hold lengths from the one numeric source: spear anticipation 200 ms, each strike drawing 50 ms, follow through 150 ms, recover 50 ms. Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- A solo developer's own 25 frame attack sheet (single project, not a rule): anticipation frames 1 to 4, active hit 6 to 8, hold after the hit to frame 13, recovery to 25. So recovery plus hold is about two thirds of the move. Source: [developer frame data doc](https://docs.google.com/document/d/1i2zTU-0btjdDaTJMucGcmAPAEwuJm_siPdPVMY1zgGY/export?format=pdf) (seen as a search snippet only)

### Inferences
- Minimum set for the pawn: 1 ready (the idle), 2 wind up, 3 strike or smear, 4 extended contact, 5 settle or overshoot, 6 recover. Drawings 2 and 4 are the ones to draw by hand and get right; 3, 5 and 6 can be nudged copies or a smear.
- A 50 ms tick schedule in Slynyrd's proportions: wind up 200 ms (4 ticks), strike drawings 50 ms each (1 to 3 ticks), extended pose 150 ms or more (3 plus ticks, longer if the game adds hit stop on top), recover 50 to 100 ms (1 to 2 ticks). This is 9 to 12 ticks, 450 to 600 ms.
- AI inbetweened takes fail on two counts by these sources: they make true midpoint inbetweens (Powerhoof says these are rare) and they hold everything the same length (every source varies holds).

### Gaps
- No source ties drawing count to sprite height (32 vs 48 vs 80 px). The 6 frame figure is from Slynyrd's top down assets, whose size the post does not state.
- How Fire Emblem style long contact holds combine with Slynyrd's shorter 150 ms follow through was not researched (the team already has the Fire Emblem numbers).

## 4. Smear or speed lines, and how the strike should connect with the target

### Takeaway
Use one smear, at most three 50 ms drawings, only during the forward strike, never on the wind up or recovery. Contact is sold by the extended pose being held (the weapon visibly stopped out at full reach), with optional freeze, flash and knock on the target; the hit must be timed to that drawing.

### Cited Findings
- A single smear frame is usually enough; smears should be "few and fast" and follow the natural path from stance to follow through. Colour gradation inside the smear adds smoothness without extra frames. Source: [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- Do not put smear effects on the anticipation or recover frames; there they "noisily distract" from the forward striking movement. Smears belong in the strike frames. Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- "A good smear can sell your motion and fill in the gaps if you have too much space." A smear can show the starting pose, the motion and the final state in one drawing. Mixing an overshoot frame with a smear balances the move. Source: [80.lv on Cartwright](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations)
- GDQuest: weapon pulls back for about one frame, the smear sprite shows only while the weapon moves forward, the weapon slows at the end, the whole swing is "only a couple of frames". The smear makes the attack feel faster than it is. Source: [GDQuest, Juicing up your game attacks](https://gdquest.com/library/juicy_attack)
- GDQuest: the hitbox is switched on in the animation so it matches the moment of impact. Target reaction is a brief white flash, a rotation with uneven spacing, and knockback that starts fast and decays (their demo: strength 300, lerped to zero at delta x 10). Hit stop in practice: one to several frames, or reserved for crits and special events. Source: [GDQuest](https://gdquest.com/library/juicy_attack)
- Freeze on impact: hold a pose a few extra frames on anticipation poses and sometimes on strong collision frames; keep it subtle, for exaggerated actions only. Source: [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- Exaggerate the arm or weapon at full extension for range. Source: [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- Dead Cells community wiki: the weapon's hit frame is a separate thing from the visual animation, so they can drift apart if not aligned on purpose. Source: [Dead Cells wiki, Mechanics](https://deadcells.wiki.gg/wiki/Mechanics)
- Motion Twin drew their hit feedback from fighting games and used particles, stop frames and slowdowns for weight. Source: [Game Developer, Dead Cells weapons](https://www.gamedeveloper.com/design/designing-each-of-the-50-weapons-in-i-dead-cells-i-to-feel-distinctive) (search snippet)

### Inferences
- For a thrust the smear is a straight streak along the shaft line from the wind up hand position to the extended tip, 1 drawing at 50 ms (or up to 3 per Slynyrd), with the body already drawn in or near the extended pose. Speed lines were not recommended by any source read; every source says smear.
- With many pawns on screen, Slynyrd's "noisy" warning argues for the smallest smear that reads: one drawing, one or two colours, no trails on wind up or recovery.
- Sim alignment: the damage tick should be the first tick of the extended drawing, since the wiki and GDQuest both treat hit frame and picture as things that must be lined up by hand.
- The spear should overlap the target on the contact drawing (stretched reach is endorsed by Slynyrd and Cartwright) and then stay there for the hold; a tip that stops short of the body, or leaves on the next tick, is what reads as a poke.

### Gaps
- No source read states in words that the weapon should be drawn stopped inside the target, or how many pixels of overlap. That is an inference from the hold and exaggeration rules.
- No source compared smear against speed lines directly.
- Saint11's MotionBlur and Impact tutorials likely cover this but could not be read.

## 5. What is the "poke" failure and how do animators fix it?

### Takeaway
A poke is an attack with no stored energy and no commitment: no draw back, the body and feet stay put while only the arm or weapon moves, every drawing held the same, and nothing held after full reach. The fixes are a held wind up, a body that travels with a step, a fast middle, a held extension, and a small overshoot on recovery.

### Cited Findings
- No draw back. Fix: the spear draws back before the thrust like a real jab or punch; more preparation; add a smear for velocity. Source: [Aseprite community thread](https://community.aseprite.org/t/first-32x32-attack-animations/10492)
- Too little anticipation leaves a punch or swing "without weight". Source: [Game Developer, Game Anim excerpt (Cooper)](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)
- A weapon that goes out instantly with nothing after it looks light. Fix: fast in, slow out, weight added at the end by holding strong follow through poses. Source: [Game Developer, Game Anim excerpt (Cooper)](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)
- Even timing. Fix: linger on the extremes, rush the middle; inbetweens hug the keys instead of sitting at the midpoint. Source: [Powerhoof](https://www.powerhoof.com/?p=850)
- No commitment shown. Fix: hold the follow through longer to show commitment and weight (spear 150 ms against 50 ms strike frames). Source: [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- Body does not travel. Fix: a lunge or thrust should physically move the character forward. Source: [MoCap Online melee guide](https://mocaponline.com/blogs/mocap-news/sword-melee-animation-guide) (search snippet)
- Wrong or absent leg work. Fix: leading with the opposite leg in a lunge looks weak; dip lower, let the tip trace an arc. Source: [Polycount](https://polycount.com/discussion/comment/2515350/) (forum, search snippet)
- Real mechanics confirm the body must follow the weapon: spear, then body, then a front foot step, rear leg driving. Source: [Academie Duello](https://www.academieduello.com/blog/attacks-of-the-spear)
- One handed thrust power comes from shoulder rotation, a "boxing-style punch", not from the arm alone. Source: [Tastes of History](https://www.tastesofhistory.co.uk/post/about-history-the-spear-part-two)
- Stiff poses. Fix: exaggerate, stretch or break limbs at full extension; one overshoot frame then settle. Sources: [80.lv on Cartwright](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations), [Slynyrd Pixelblog 9](https://www.slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks)
- Weak silhouette. Fix: emphasise key elements so the attack pose stays clear on fast characters. Source: [80.lv on Cartwright](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations)

### Inferences
- The owner's rejected take matches the sourced poke list point for point: 8 px lean (body does not travel, no step), only the spear slides (arm only, no shoulder rotation), all drawings 50 ms (even timing, no holds).
- Checklist to test any new take against, each line traceable to a source above:
  1. Is there a wind up drawing where the spear hand is behind the body, held 150 to 250 ms?
  2. Does the front foot leave the ground and land further forward on the extended drawing?
  3. Is the hip ahead of the rear foot and the rear leg straight on the extended drawing?
  4. Has the spear shoulder rotated forward past the shield?
  5. Are the strike drawings 50 ms each and no more than three?
  6. Is the extended drawing held at least 150 ms with the tip overlapping the target?
  7. Does the hit land on the first tick of that drawing?
  8. Is there a 1 px or larger overshoot or settle before the idle?
  9. Smear only on the strike drawings?
  10. Does the silhouette at wind up differ clearly from the silhouette at extension when both are filled black?

### Gaps
- The word "poke" as a named failure was not found in any source; the failure list is assembled from separate critiques.
- No source gives a threshold for how far the body must travel before it stops reading as a lean. Needs a by eye test on the pawn (for example three travel distances side by side).
- Richard Williams and Jason Schleifer on weight shift in attacks were not retrieved.
