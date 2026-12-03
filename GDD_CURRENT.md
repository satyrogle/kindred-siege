# Kindred Siege: the game as it stands

Written 11 Nov 2026 by Claude, at Jacob's request, from every line of `DESIGN_LOCKS.md` and from Jacob's words on 10 and 11 Nov.

This is one page that says what the game is today. It does not replace `DESIGN_LOCKS.md`, which stays the record. Where the two disagree, the locks win and this file is wrong.

## How to read the tags

- **LOCKED**: Jacob decided it. The number is the line in `DESIGN_LOCKS.md`.
- **BUILT**: it is in the sim. Almost nothing here has been checked in Unity.
- **SAID**: Jacob said it on 10 or 11 Nov. Not written into the locks yet.
- **OPEN**: undecided, or only somebody's proposal.

Every number in the game is a starting value.

---

## 1. The game in one page

- A funny cult of cyborg flesh beings raids the Sovereign and gets wiped out in a second. The leader and four officers survive. **LOCKED** (L79, L674)
- You take over tribes, one per tier, on the way back to her. **LOCKED** (L186, L196)
- It is a roguelike, fast paced, and simple: "go in, fight a few times, beat the chief". **LOCKED** (L17, L181)
- "ours is parry driven auto chess period". **LOCKED in the log** (HANDOFF_LOG 11835)
- The game is "staying in the fight commanding a small war party". (HANDOFF_LOG 11787)

**The fight, one picture. SAID 10 to 12 Nov, confirmed by Jacob 12 Nov ("yes write it in the gdd")**
- **Units** fight on their own in every fight, road and boss. Pairs trading blows, "like a real combat like how codex made".
- **The parry** is universal. It is always there, in every fight, timing only. It stays the big move: "risky with a lot of reward".
- **The four buttons** are redesigned and belong to your leader. Each one is his own move, with "insane cool animations".
- **Their leader causes problems. Your leader is the answer.** "chief's leader causes problems and darkseid is the answer for the problems."
- **On the road** (stages 1 to 3), the leader's buttons help the squad win.
- **At the champion and the chief** (stages 4 and 5), the buttons are how the leader answers the boss. That is where they are tested hardest. "Boss fights, everything should be different. And how you tackle that is all the gameplay." (L441)
- The leader supports. The units keep the credit.
- This joins two of Jacob's own lines into one game: "parry driven auto chess" (27 Oct) and the boss as the game (20 Oct, 11 Nov). It is one kit everywhere, not two modes.
**The leader's kit, the point. Confirmed by Jacob 12 Nov ("yes")**
- You are the advanced species. The tribes have tech too, but yours is far ahead.
- The Pals take your tech and put it into the tribes' fighters. That is the enhancing.
- The leader uses the same tech, raw, live in the fight. Time and gravity: "them having manipulation and tactics over time and gravity that actually makes sense".
- Same civilisation and same direction as the Pals' tech, but **not a clone of the Butcher**. Pull, portal and stop time were the Butcher's (L718) until 24 Nov, when his verbs were dropped for cult tech runes. The leader bends other forces: "do something else for leader same direction but not the clone" (12 Nov). Exception, 19 Nov: the leader's Portal Smack opens one portal onto the cult's home; the Butcher's portals stay doors inside the fight (DESIGN_LOCKS "Portal Smack, button 2").
- His tools are general, not made for one boss move. So there is a use for them against anything a chief throws: "it is about answer for everything kind of way". How you use them is the skill.
- **Only the parry cancels a boss attack.** A button never stops, steals or switches off a boss move: "thats not handling thts cheating". The attack still lands, the button helps you handle it. Exception, 18 Nov: tool 3 interrupts cleaves and AoE attacks.
- The tools are the same in every fight, against every tribe, and they get bigger as you go up the tiers, the way Kingdom Rush powers do (his example, not to be copied).
**Tool 1: Phase. Jacob's own design, 12 Nov ("so that's that")**
- His words: "He delays the boss attack higher tiers negate them, attacks like tank busters and casts can only be parried they cant be phased ever .. future tech cyberpunk style".
- Tier 1 delays a boss attack. Higher tiers delay it longer. The top tier negates it.
- Tank busters and casts can never be phased. Only the parry handles those. A gold flash means parry only (gold is the parry's alone, L1303).
- Delayed attacks pile up. Phase two and both land together when the delay ends, so you build your own tank buster. "i like the tank buster idea which gives more build variety".
- No new meter. The parry meter is the only meter in the fight: "We already have a meter for parry how many do you think we need to track". You track the delays by counting the rings on him.
- **The look: the orbit lock. LOCKED 12 Nov** ("yeah fine bro lock this animation", DESIGN_LOCKS "Phase, the orbit lock animation"). A thin cyan ring at his feet means phased. Each caught swing snaps one cyan ring round him, up to three, like a gyroscope. At three they crush into him and he flashes gold for the parry. The first look, a glitching hologram, was rejected: "bro so much noise".
- **Who Phase hits. LOCKED 14 Nov** ("Yes, lock it", DESIGN_LOCKS "Phase on a unit and on a boss"). At the champion and the chief it takes their attack, by the rules above. On the road it takes the enemy unit himself: he is held, can't hit or be hit, his pair breaks and our fighter goes two on one, then he slams back with one big stored hit for the leader to parry. "Phase buys time now and makes one big parry later." Take 2 of the Warden clip is his pick for the grip, not a locked animation.
- **The build up. LOCKED 14 Nov** ("yea okay", DESIGN_LOCKS "The build up"). Every button press marks the enemy who throws the string; he keeps your last two. Each button has one half string, so his string is the older half then the newer: four halves, sixteen strings. Every hit is gold and parry only; each miss hits the whole group; a clean string pays a huge squad counter. The chief throws at half health and under 30% (the biggest attack in the game), the champion a short version, and on the road their leader the shortest when half his band is down, its counter landing on his band. Expedition 33's multi parry, his reference.
- **Tiers. LOCKED 14 Nov** ("Yes, lock tiers", DESIGN_LOCKS "Phase tiers"). The same three in both fights. 1 holds one blow (a boss pile of two). 2 holds longer and stacks up to three rings. 3 sends a parried pile back into the unit or the boss: the negate goes through the parry.
- **The relic parry. LOCKED 15 Nov** ("Yes, lock it", DESIGN_LOCKS "The leader's relic parries the Phase blow"). His own relic, the one on his sprite, floats over his palm and holds the blow. He punches the relic, it bursts gold into the blow, the chief goes white and one meter sun lights in place. The relic never changes shape and there is only one.
- **OPEN:** how a tier is raised, the other three halves, every number.
- Not built.
**Tool 2: Portal Smack. Jacob's own design, 19 to 22 Nov**
- His words: "2nd spell is portal smack.. write a randomiser of various dots hots and dps spells that give some tone shift to the battle .. we open a portal and its a roulette of spells of those 3 like in astral ascent portals are everywhere", then "a portal of some very high advanced species opens up right in the middle of the screen on the left side where the leader is, like on top of him a little bit ... some kind of lore that is linked to the leader species and their planet, and it should fall under the humor category, which is the core idea of the game", and on 20 Nov "This is our game, bro. We can do whatever the fuck we want and have fun with it".
- A rift tears open a little above the leader on the left and spins like a slot machine through glimpses, then one of his twelve comes through from the cult's home or its old colonies: 5 DoTs on theirs (Pest Control, Old Grace, Old Flame, Something Large, The Four Blessings), 3 HoTs on ours (Home Air, Cat Detail, Care Package), the only heal in the game besides the Clarth Warden's Violent Howl and the Stoneveil Warden's Leeching Strikes (24 Nov), 4 hits on theirs (Firm Hand, Cold Light, Short Notice, Still Loyal).
- **LOCKED 20 Nov**, his twelve (DESIGN_LOCKS "Portal Smack, button 2"), in place of Claude's draft 3c creatures of 19 Nov.
- **The rift's look LOCKED 22 Nov**: a tall jagged tear standing on the ground behind him, about 1.6 times his height, with a bright smashed pearl glass rim and a few big shards, a dark deep inside onto home (a small far moon, a pearly sea, glassy spires), its light outlining him from behind. It stays behind him so he looks like he is spawning the things, never in the air (Jacob, 23 Nov). The mist is out (23 Nov: "beating the whole intergalactic vibe"); instead gravity goes off round it and sand and stones float up (his pick, 23 Nov). The rift's own shape is reopened (23 Nov, his two references: a very tall thin tear, a towering column of light); of nine he picked a hybrid of a thin tear with dark void tendrils, a towering column of pearl light and a narrow tear ringed with glass shards. Then his recipe: a wide column of pearl light behind him from the sky to the ground, the thin blade tear with glass shards floating in the middle of it and never touching the ground, black void tails off it, stones floating up in the light, and the low white fog back. Of nine he picked 6 ("clearly the winner ... so coherent"): its glass shards circle slowly round the tear and black tails curl round it. Pearl light only. It spawns as PANE SHATTERS (a white shape of the tear shatters into glass panes) while he flicks the relic, staying in his idle. Doctor Strange in the Multiverse of Madness is a craft reference only.
- **The rift's animation LOCKED 23 Nov** (Jacob: "5 or 6 without the pulse or 7", then "5"): on his relic flick the world darkens and is sucked in toward the spot, then it all bursts out as the panes shatter, with a big warp and a hard shake. While open it holds steady: the shards circle slowly, the tails sway, the light pours, the stones hover, no pulse. His second flick closes it as before. Film: side notes rift-20261121/rift8-three.mp4, clip 5. Not in Unity.
- **The twelve's art briefs OK'd 23 Nov** (Jacob: "Briefs OK, go"; DESIGN_LOCKS "The twelve's art briefs"): one line each with its feel and what to avoid; all twelve one cold, exact, smug family, each giving the battle its own light, never gold, cyan or white. Made one at a time, nine takes each, Pest Control first.
- **Pest Control's drone LOCKED 23 Nov** (Jacob: "4"; DESIGN_LOCKS "Pest Control's drone"): a dark metal ball with red light seams, one red eye and a gun under it, from GPT's sheet of nine designs, shrunk to a sprite. It hovers, warps in and fires straight down at random men of theirs. Picture: side notes twelve-20261123/pest_PICKED_20261123.png. Not in Unity. **Sim changed 23 Nov** (Jacob: "Yes, change it"): 4 drones hover for 4 s, each throws at a random man of theirs once a second, 4% of his health and a half second jolt. **Animation LOCKED 24 Nov** (Jacob: "sweet lock it letsgo"; DESIGN_LOCKS "Pest Control's animation"): they blink to a man, the red eye charges and fires a bolt, the drone kicks back, he gets the hit animation on contact; no tint on the battle; one take. Film: side notes twelve-20261123/pest6/pest-control.mp4.
- **Pest Control's drone REDONE and LOCKED 2 Dec, take 3** (Jacob: "Lock it i guess"; DESIGN_LOCKS "Pest Control's new drone, LOCKED"): replaces the metal ball. A floating black obsidian diamond, red light in its cracks, one red eye and three orbiting red rings (his own Higgsfield pick, design 4). Four dash in with red afterimages, charge, and fire a thick held red beam into a man's head on each of the sim's beats, with a hit stop and a screen shake; impact frames on the last volley. Film: side notes twelve-20261123/pest7/pest-control.mp4. The sim is unchanged.
- **Old Grace's look LOCKED 24 Nov** (Jacob: "Yes, lock it"; DESIGN_LOCKS "Old Grace's look"): no object; black void fire coded like a sprite shader on the three men: it erupts as it lands, licks upward for 4 s, flares each second it hurts, then peels off upward. Its light is black. Film: side notes twelve-20261123/old3/old-grace.mp4.
- **Old Flame's swings LOCKED 24 Nov** (Jacob: "yea whatever lock it"; DESIGN_LOCKS "Old Flame's swings"): five swings pour out of the rift's tear one after the other, 1.6 s apart, made of the rift's own void, rose shards and Old Flame's peach: a void twister, shard hail, void and peach light rain, heat embers, void tails with ash; each man a swing reaches flashes in its colour. The cloud being is parked; the stickers and the burst at 3 are not built. Film: side notes twelve-20261123/swing2/old-flame-swings.mp4. Sim built 24 Nov (Jacob: "Yes, change it"): five swings 1.6 s apart, each naming its men as it starts and landing 4% on them 1 s later; the twister takes half their men at random.
- **Something Large LOCKED 24 Nov** (Jacob: "Lock it"; DESIGN_LOCKS "Something Large, LOCKED"): a kaiju, kaiju 5 the octopus head, pixel art made by PixelLab from GPT's design. Its claws poke out of the tear, its hands rip it open in two rips and the rift's light widens with it to the tear's width; its head pushes out to the neck and roars; the shockwave runs along the ground in a widening cone of the rift's glass spikes at their line; each man of theirs it reaches flashes, is knocked back and stunned 1.5 s, and the quake hurts him every second for 4 s; then it sinks back, lets go and the rift closes as locked. Film: side notes twelve-20261123/large5/something-large.mp4. Sim changed 24 Nov to match (Jacob: "Yes, change it"): it roars 2.6 s after it comes through, and only then stuns the cone and lays the quake.
- **The Four Blessings LOCKED 24 Nov** (Jacob: "Lock it", after "pick something get on with it bro"; DESIGN_LOCKS "The Four Blessings, LOCKED"): design 6, the red hex family, picked by Claude on his word: hex hook rings on the weapon arm (Penance), the hand print in an octagon seal (Claimed), a hex lattice of red light cracks across the swollen body (Short Fuse), a collar of hex beads (Conversion). The seal comes out of the rift's tear four times and flies to the four men nearest our line; each flashes white as it lands. Penance bites, Short Fuse blows at 3 s and throws his own men beside him, Conversion faces his own side and swings at them, the rest go at 4 s. Film: side notes twelve-20261123/bless2/four-blessings.mp4. Sim changed 24 Nov to match (Jacob: "Yes, change it"): the four are picked as it comes through, and each curse lands when its seal does, 0.73 to 0.93 s in; Short Fuse's 3 s run from its landing.
- **Home Air LOCKED 25 Nov** (Jacob: "Lock it"; DESIGN_LOCKS "Home Air, LOCKED"): a wine purple fog like Dionysus's in Hades, his pick ("1 purple", over the brief's violet mist ban). A sealed black Type 4 ball with three purple seams is lobbed out of the rift's tear for each of our men, lands on three claws that bite into the sand, flares and becomes his mist round his legs; the fog flashes its own light once a second for the heal, our men are never tinted, and it wears away after 4 s. Film: side notes twelve-20261123/home5/home-air.mp4. Sim changed 25 Nov to match (Jacob: "Yes"): our men are picked as it comes through, and each heal starts when his ball pops, 1.43 s in for the first and 2/15 s later for each next; its 4 s run from the pop.
- **Cat Detail LOCKED 25 Nov** (Jacob: "yes my bro nice lock it"; DESIGN_LOCKS "Cat Detail, LOCKED"): two cats in the spirit of his BlazBlue Entropy Effect poster, his pick 8: the Archduke, fat and white in orange and gunmetal armour with a giant fist, and Ninth, a thin calico with a twin blade staff and a belt of nine glowing cells; their light is orange. Their super: a white flash, then the fight held dark under two slanted cut in bands, Ninth's and then the Archduke's, held together; the Archduke warps in at the middle of our line while Ninth leaps out of the tear and hits three of their front men in a six hit combo with afterimages, hit sparks and two impact frames on the finisher (his "both": a real combo on their men and the heal on ours); then the Archduke's slam, with two impact frames and a huge orange shockwave across our line, heals our men, and the men leaning on him pulse orange once a second; both warp out. Film: side notes twelve-20261123/cat7/cat-detail.mp4. Sim changed 25 Nov to match (Jacob: "Yes, change it"): Ninth's spare life still comes on all our men as it comes through; its combo cuts the three of their men nearest our line on the film's six beats, 1.93 to 3.17 s in, 2% of his health a cut and 4% for the finisher; the Archduke's heal is laid on the half of our men nearest the middle as his fist lands, 3.8 s in, and its 4 s run from the slam.
- **Care Package LOCKED 25 Nov** (Jacob: "Lock it"; DESIGN_LOCKS "Care Package, LOCKED"): no drones (his call on take 4). The living rift gathers and blasts a flare beam into the sky; three vaults in the leader's Type 4 skin drop and open, and each fires a med capsule that stabs into the sand and glows; three of our hurt men walk to them, and as each reaches his capsule it bursts: a blue ring on the ground, blue light fills him from the feet up, and a green number pops over his head; then he walks back. Three heals: the egg one big heal, the squat top a wide ring that heals every one of ours inside it, the cylinder a heal every second. Film: side notes twelve-20261123/care7/care-package.mp4. Sim changed 25 Nov to match (Jacob: "Yes, change it"): our three most hurt men each get a capsule, the most hurt the big heal (36% of his health at once), the next the ring (12% to every one of ours near him), the third the every second one (6% then and on each of the next two seconds); each man stops fighting while he walks to his capsule and back, can still be hit, and is healed as he reaches it, 5.6, 6.27 and 7.1 s in.
- **Cold Light LOCKED again 28 Nov, take 7, the eye's bursts** (Jacob: "Lock it"; DESIGN_LOCKS "Cold Light, LOCKED again"; it replaces the magenta beam locked earlier that day, reopened on Anu's notes: no beam, no pink, fire, party wide; a sweep was tried and dropped as too like Something Large's roar): the rift's rings spin up and the fight is pulled toward the tear as the dark drains in; black, and a creature's eye lying flat opens in the tear, fleshy lids, a heavy glaring upper lid, a fire iris; it looks over their men with a ring under each; it opens wider and its pupil swells black, held while the rings tighten to their feet and heat up; a flash, and every one of their men is blown up at once by a burst under his feet, five more on empty sand, none near ours; fireballs held, then dark, then smoke; the floor thrown up in 3D blocks; the pupil snaps back to a slit and the eye shuts; burnt spots stay; their six get up. Its colours are the arena's own lava and braziers. Film: side notes twelve-20261123/cold7/cold-light.mp4. **Sim matched 28 Nov** ("Yes, change it"): 2.07 s after it comes through, 15% on every one of their men standing then, all at once, as the film's bursts land.
- **Short Notice LOCKED 28 Nov, take 2** (Jacob: "Lock it"; DESIGN_LOCKS "Short Notice, LOCKED"): the two men are mini gundams, his words ("they are mini gundams"), his picks A5 and B3 ("a5 b3") from a Ragna Crimson x BlazBlue Entropy Effect round: A5 tan with a crescent axe and a lime light, B3 slim in violet robes with a floating bladed ring and an orange light, both at the leader's size. A face cut in band for each over speed lines in its own light; the tear rips open, A5 bursts out head first into a superhero landing and B3 floats after; three strikes on two of their men, bored between: A5's uppercut, spin cleave and a dive slam with impact frames, shockwaves and a crater; B3's ring grinding, splitting into three blades, then a cage of blades snapping shut; both blast back into the tear. Film: side notes twelve-20261123/short5/short-notice.mp4. **Sim matched 28 Nov** ("Yes, change it"): its two mechs strike the two healthiest of their men at 3.2, 4.2 and 5.3 s after it comes through, on the film's beats.
- **Still Loyal LOCKED 2 Dec, take 3** (Jacob: "Lock it"; DESIGN_LOCKS "Still Loyal, LOCKED"): his gory zombie replaces the two halves: the top half of the leader's right hand man crawling on his two hands, guts out, oozing dark pulses. He dives out of the tear into the middle of the fight, eats two of their men (each snatched by the head, bitten in two, legs swallowed), then screams and bursts, throwing their men near him; none of ours touched. Film: side notes twelve-20261123/loyal5/still-loyal.mp4. **Sim not matched:** it still wounds their healthiest man twice as it comes through.
- **BUILT 20 Nov in the sim**, not committed (BattleSimulation.Portal.cs, 18 tests); Pest Control redone as drones 23 Nov, Old Flame as five swings 24 Nov, Something Large's roar moved 2.6 s in 24 Nov, The Four Blessings' curses land with their seals 24 Nov, Home Air's heals start as each ball pops 25 Nov, Cat Detail's combo cuts their men and its heal lands with the slam 25 Nov, Care Package's capsules heal as each man reaches his 25 Nov, Cold Light's bursts land 2.07 s in 28 Nov, Short Notice's strikes land 3.2, 4.2 and 5.3 s in 28 Nov. Not on screen: Codex's ask is HANDOFF_LOG 16463.
- **OPEN:** the home world's name, the twelve's art and animation (Pest Control, Old Grace, Old Flame's swings, Something Large and The Four Blessings locked 24 Nov, Home Air, Cat Detail and Care Package 25 Nov, Cold Light 28 Nov as the eye's bursts, Short Notice 28 Nov as two mini gundams, Still Loyal 2 Dec as his gory zombie), its half string, how long before it can be pressed again, sound, every number.
**Tool 3: the relic's ground attack. Jacob's own design, 16 to 18 Nov**
- His words: "keep it an attack it interupts units and boss cleaves/aoe attacks from hitting ... changes terrain for 4-5 sec depenind on terrain units get buff/debuff but whatever attack does the terrain change should feel like a residue of it".
- The relic flies into the fight and that stage's ground attacks their men there. The hit interrupts their units, and at bosses it breaks cleaves and AoE attacks (his exception to the parry rule above; tank busters, casts and the build up string stay the parry's). What the attack leaves stays 4 to 5 s: a buff for ours on it, a debuff for theirs.
- **LOCKED 18 Nov** ("yes" to the play back, then "Yes, swap both", DESIGN_LOCKS "Tool 3, the relic's ground attack"). It replaces the 17 Nov grave Hex version: "i see some skulls and ground going black wtf how is that a unique game changing thing".
- The five grounds are Claude's calls: court roots (tangle; ours take less damage, theirs can't leave their duel), cave stone (rubble; ours hit harder, theirs lighter), Skullpeak ice (a sheet; ours faster, theirs can't dodge), Thundercoast coral (a reef; ours above the flood, theirs cut), Clarth sand (dust; ours dodge, theirs miss).
- **OPEN:** its name, its half string, its tiers, every number, whether it can kill, the 57's and the unnamed tribes' grounds.
- Not built.
- **OPEN, call 1:** tool 4. On the table, none picked: size, momentum, decay, sight, mind link.

- The road feeds the Pals' upgrades, and you set the Pals up at camp: "the road should feed the upgrades of pals and pals themselves should be fully customisable at camp that's the whole point of camp". **LOCKED 24 Nov** (DESIGN_LOCKS "Classes redone, the Warden, stickers and the Butcher's runes"), replacing "the build comes from the road" (L870). Four Pals each change one thing. **LOCKED** (L717)
- Tribes and rivals learn from your real fights. **LOCKED** (L69)
- Everything the player has to learn must read as "x + y = z". (HANDOFF_LOG 12819)

---

## 2. The world

- 25 tribes: 23 tribes, the Sovereign's own, and the hunters. **LOCKED** (L11)
- 7 tiers. About four tribes per tier. A run meets one per tier. **LOCKED** (L197)
- 17 classes. The slice has five: Warden, Marksman, Skirmisher, Trapper, Medic. **LOCKED** (L42, L70). Bloodridge and Skullpeak field these five in the slice too, an exception for the slice only; their rolled rows and the new classes start after 8 Dec: **LOCKED 16 Nov** (DESIGN_LOCKS "Four hooks, six talents, stagger and the slice's classes")
- Every class is a fighter. No tank, no healer: "we don't need tank and healer. We just need all out blown out units fighting each other". The Warden is a bruiser, the Medic is a mage named the Hexer (LOCKED 15 Nov). **LOCKED 14 Nov** (DESIGN_LOCKS "Every class is a fighter"). This replaces the 20 Oct rule "tank cant heal and heal cant dps" (L411). The leader's HoT rolls (Portal Smack, 19 Nov) are the only heal; no class heals. Exception, **LOCKED 24 Nov**: the Clarth Warden's Violent Howl heals the friendlies near him 5% of their max health.
- Nothing hands a class another class's spell. **LOCKED** (L411)
- Tribes designed so far: Clarth (yours from the tutorial), Bloodridge, Skullpeak (chief Arina), Stoneveil, Thundercoast. **LOCKED** (L101 to L103, L397)
- Concept art for 20 more, all from his map: his Selected Five (Stormrider, Cindermaw, Hollowbone, Silvertree, Emberwake) and 15 closed by Claude on his "you pick ... close it" (Ironhowl, Glassfang, Moonsalt, Verdant Coil, Obsidian Crest, Starforged, Skygrave, Riftborn, Veilroot, Sunspire, Red Mesa, Echo Reed, Frostfang, Ashwalker, Mireclaw). Concepts only, no sprites. Their codex synopses are locked too. **LOCKED 26 Nov** (DESIGN_LOCKS "Tribe concepts for fifteen more tribes")
- The Sovereign is a she, tier 7. **LOCKED** (L80)
- The hunters are the 25th tribe and the rival. They get harder as the game goes on. **LOCKED** (L363)
- Tone: funny everywhere. Only the Sovereign is scary, plus Bloodridge. **LOCKED** (L81)
- The 8 Dec slice is Fallen Star: one run, about 20 to 30 minutes. **LOCKED** (L70, L405)

- **The 17 rewritten. LOCKED 15 Nov** (DESIGN_LOCKS "The 17 classes rewritten"). Every class has a kind of hit and a six stat spread, so each beats some and loses to others, like Pokémon types. Armour stops blades and shots, spells beat the slow and armoured, Speed dodges spells, shots and holds catch the fast. Two new classes per tier: 1 Vanguard, Recon (moved down, 29 Nov); 2 Artillerist, Field Engineer; 3 Monk (in place of the Duelist, 26 Nov), Disruptor (moved down, 30 Nov); 4 Binder, Myrmidon (in place of the Berserker, 29 Nov); 5 Chemist, Dreadnought (in place of the Infiltrator, 30 Nov); 6 Conduit, Herald. Beat any tribe of a tier and its two unlock at camp. Class is the type, the tribe's tier is the strength. Not built.
- **Which classes each tribe fields. LOCKED 15 Nov** (DESIGN_LOCKS "Which classes each tribe fields, rolled once"). Tribes are shuffled, so no tribe fields every class. Rolled once, not every run: each of the 23 tribes fields 5 classes from those unlocked up to its tier, always one of its own tier's two, never one its lore bans, and no two tribes of a tier field the same five. Bloodridge: Skirmisher, Trapper, Hexer, Vanguard, Berserker. Stoneveil: Warden, Skirmisher, Trapper, Hexer, Berserker. Skullpeak: Skirmisher, Trapper, Hexer, Vanguard, Artillerist. Thundercoast: Skirmisher, Vanguard, Berserker, Artillerist, Field Engineer. The other 19 are slots. 115 tribe and class pairs, one rank 3 morph each. This replaces "every tribe fields the five plus its tier's two". A chief stands apart from his tribe's five: **LOCKED 15 Nov** (DESIGN_LOCKS "A chief stands apart"), so Bloodridge's chief stays a Marksman and Thundercoast's a Warden. Not built.

- **Tribes placed in tiers. LOCKED 26 Nov** (DESIGN_LOCKS "The tribes placed in tiers"): tier 1 Bloodridge, Stoneveil, Cindermaw, Starforged; tier 2 Skullpeak, Thundercoast, Emberwake, Ashwalker; tier 3 Frostfang, Hollowbone, Stormrider, Moonsalt; tier 4 Verdant Coil, Ironhowl, Skygrave, Red Mesa; tier 5 Silvertree, Sunspire, Glassfang, Obsidian Crest; tier 6 Riftborn, Veilroot, Echo Reed; tier 7 the Sovereign. Each fills a slot of the 15 Nov roll and fields that slot's classes. The Monk replaces the Duelist (26 Nov). Not built.

**OPEN**: the platform; Mireclaw, left over (20 tribes for 19 open slots); and the count: his map names 25 tribes with the Clarth, while the lock is 23 plus the Sovereign's own and the hunters.

---

## 3. Your side

**The leader**
- He is the player. Codename Darkseid, a working name only. **SAID**
- His look is locked: three eyes, clear brain, a relic over his palm. **LOCKED** (L120)
- He is on the field in every fight. **BUILT**
- He cannot be hit while any of your fighters stands. **BUILT**, rules 11 to 14 (L827)
- He does the parry for the whole squad. Big hits are pulled through a mind link onto him. **BUILT**, rules 41, Jacob's "Go" (HANDOFF_LOG 14407)
- He gets "an awesome parry animation". One parry, not several kinds. **SAID**
- He supports. The fighters keep the credit. **SAID**
- He is the button enhancer. Making his four buttons stronger is his own job, not a Pal's. **SAID 12 Nov** (this was the Shade's job)
- Driving his attacks or movement directly was withdrawn as a genre change. (HANDOFF_LOG 11787)
- Every animation of his powers and of the cult's tech is Type 4, 25th century: "nothing generic nothing shit". No ray or line lodged between two units. **LOCKED 12 Nov** (DESIGN_LOCKS "The cult's tech is Type 4 in every animation")

**The four Pals**
- They are the surviving officers. All four stay at camp as upgraders and never fight. **LOCKED** (L118, HANDOFF_LOG 5137)
- "Each Pal changes one thing, and no verb belongs to two Pals." **LOCKED** (L717)

| Pal | Changes | Core | State |
|---|---|---|---|
| Butcher | A class's active spell, through cult tech runes | Runes of the cult's Type 4 tech, 3 per limb and 15 in all, each drawn once and shared by every class in its limb. A rune turns a class's active spell into cult tech. Unlocked for good from his fight cards, put on a class at camp, raised green, purple, dark gold with materials at his forge. His forge also raises each limb's gear green, purple or dark gold with coloured materials from the road, kept for good (24 Nov, DESIGN_LOCKS "The Warden's last calls"). **LOCKED 24 Nov** (DESIGN_LOCKS "Classes redone, the Warden, stickers and the Butcher's runes"), replacing pull, portal, stop time and his 12 combos | The old 15 combos are BUILT, rules 15; runes are not built. What each rune is: **PARKED 24 Nov** until every class is rebuilt, and Jacob designs them |
| Glutton | A role of fighters | A talent tree of seven limbs. Three picks climb one limb to its keystone. The trees are redone after the classes and the gear are locked (24 Nov) | BUILT, rules 29 |
| Shade | Moves from spared chiefs | **SAID 12 Nov, replaces her button routes.** She holds every move taken from a chief you spare. Each move has three tiers: 1 basic, 2 mid, 3 a heavy hit plus a buff. You pay materials at her camp station to raise a tier, and it stays for good. | Her old routes are BUILT as rules 28. The new job is not built |
| Whisperer | One fighter | Your star: his spell twice, then at rank 3 the morph, more stats and his active spell's upgrade (**LOCKED 24 Nov**, in place of a second gear slot). **SAID 12 Nov:** she also hands out the old Shade routes as versions of a unit's defence and boost slots | Star is LOCKED. Routes on units not built |

**Every Pal upgrades the same way. LOCKED 24 Nov**: three tiers, green, purple and dark gold like gear, raised with materials at camp and kept for good ("yes sweet all pals upgrade the same way"). Open: the Whisperer's ranks still go when the run ends.

**The camp**: a grove on a plateau over clouds, four stations. Not fully locked. (L698)

---

## 4. The run

- Every run starts and ends at camp. **LOCKED** (L186)
- A tribe's road is a map you see whole: 3 lanes, 3 rows of nodes, then the end. **LOCKED** (L322)
- Nodes are fights, events and hunter ambushes. **LOCKED** (L323)
- **The stages of a road. SAID**, and it matches the 8 Nov lock (L1341, L1342):
  - Stages 1 to 3 are road fights. All of theirs die, you go on.
  - Stage 4 is the champion, "like wow dungeon boss".
  - Stage 5 is the chief himself.
- Road fighters show off small versions of their chief's moves, so you learn him on the way. **BUILT**, rules 12 and 21 (L1093)
- The champion uses about 40 to 45% of the chief's kit. The rest is new in the last fight. **SAID**
- A lost fight costs one of 3 lives. Nobody is captured. **BUILT** (L827)
- Wins in a row multiply materials, up to three times. **BUILT** (L827)
- Every road fight carries a Pal. A win offers that Pal's three picks and the tribe's gear on one card. Take one thing or bank. **LOCKED** (L1051). **Changed 24 Nov:** a Pal's picks are unlocked for good, not held for one run. A Butcher fight offers three runes, usable from the next run. What the other Pals' cards offer is open. Tribes drop no gear now (24 Nov), so what the card offers in its place is open too.
- Gear: three slots on every unit. The amulet raises its active spell's damage, the tabard its passive spell (heal over time, damage over time, damage), the weapon its stats. Pieces come in one kind per Glutton limb, so the Warden and the Vanguard share Front line gear. Tiers: Pauper green, Mid purple, Princess dark gold. Never drawn on the sprite. **LOCKED 24 Nov** (DESIGN_LOCKS "Gear slots, gear tiers and rank 3"), replacing one slot per fighter (L415). **Changed 24 Nov** (DESIGN_LOCKS "The Warden's last calls"): every unit comes with its kit's three pieces, its tribe's own tech, and tribes no longer drop gear. The road drops green, purple and gold materials, and at camp the Butcher's forge spends them to raise a piece to green, purple or dark gold, kept for good. One upgrade covers the whole limb. Not built.
- Nobody joins from road fights. Spare the kneeling chief and his tribe joins, with his spell. **LOCKED** (L449)
- Execute is gone. **LOCKED** (L756)
- Beasts are rolls, 1 in 5 runs, stronger each time you beat them. **LOCKED** (L1326)
- The run's last fight is the hunt. **BUILT**, rules 6
- Kept between runs: materials, the forge, scars, the Glutton's tree, the codex, what rivals learned, and every Pal upgrade unlocked or raised. Lost: the army and chief spells; gear upgrades stay, on the limb (24 Nov). **LOCKED** (L201); the Pal upgrades **LOCKED 24 Nov** in place of "every Pal pick" lost (L870). The army reset was confirmed again on 24 Nov.

---

## 5. The fight

### Layer 1: the units fight on their own

- Five fighters and your leader against their band and their leader. **LOCKED**, **SAID**
- They fight on their own: "these are great as long as they re code and what player has not to worry" (HANDOFF_LOG 11533). Every class is a fighter, no tank and no healer. **LOCKED 14 Nov**
- **Every class is being redone. LOCKED 24 Nov** (DESIGN_LOCKS "Classes redone, the Warden, stickers and the Butcher's runes"): "bro we redesigning every class so fkc all the locks we have about classes okay ?" The class kits, marks, Butcher combos, stat spreads and the Glutton talents aimed at old moves in the lines below are void until each class comes back. The Warden is first: see the slot table below.
- **Void 24 Nov.** Each class has its auto attack and one spell only it has: Warden heavy bash (the man staggers, loses his next swing and is left with an Opening), Marksman Aimed Shot, Skirmisher melee strike, Trapper Snare, the mage's blast (bursts on her target and splashes the men next to him). **LOCKED** (L412, the Warden and the mage changed 14 Nov)
- Parked 14 Nov because each was built on guarding or healing, then settled on 15 Nov: Self Patch and Stim were replaced. The Glutton's Healers limb became **Casters: LOCKED 15 Nov** (Matter Printer, Rewind Wound, Half Life or Entropy Purge, Recompile; DESIGN_LOCKS "The Glutton's Healers limb becomes Casters"), not built. Bodyguard, Rescuer, Triage, Front First and Mend and Hold are **PARKED 15 Nov** until Codex's unit combat settles, since habits and pairs pick targets and his brains do that now; Covered Treatment is dropped (DESIGN_LOCKS "The habits and the Mend and Hold pair are parked"). Mercy Well, Evac, Rewind and Wrong Door became Curse Well, Split Hex, Old Wounds and a new Wrong Door: **LOCKED 15 Nov** (DESIGN_LOCKS "The four parked Butcher combos"). Not built. Only Split Hex survives the 16 Nov cut to 12 (DESIGN_LOCKS "The Butcher's combos cut to 12").
- **Replaced 24 Nov by the stickers below.** Four marks: Snare, Bleed, Opening, Hex. One class lays a mark and another cashes it. **LOCKED** (L414). The Hex replaced the Guard mark: **LOCKED 15 Nov** (DESIGN_LOCKS "The Hex replaces the Guard mark"). The Hexer's blast curses her target and the splashed men, and the Warden's bash on a cursed man lands double and uses up the curse. Not built.
- **Replaced 24 Nov by the stickers below.** The 12 new classes' marks: **LOCKED 15 Nov** (DESIGN_LOCKS "The 12 new classes' marks"). Each new class's attack lays or cashes one mark, one of each per tier, and a cash lands double. Snare: only the Trapper lays it; the Marksman, Artillerist and Chemist cash it. Bleed: the Trapper, Field Engineer and Infiltrator lay it; the Skirmisher and Berserker cash it. Opening: the Warden, Marksman, Vanguard and Recon lay it; the Skirmisher, Duelist and Binder cash it. Hex: the Hexer, Disruptor and Herald lay it; the Warden and Conduit cash it. Not built. Stagger stays a plain status, not a mark, with no cash word: **LOCKED 16 Nov**; the sim needs one timer Bloodrush can read. The Hex's cash word is HEXED: **LOCKED 16 Nov** (DESIGN_LOCKS "The Hex's cash word"). HEXED is black with a bone edge, and every cash word is drawn at pixel size 2: **LOCKED 16 Nov**. Not in Unity yet.
- **Stickers. LOCKED 24 Nov**: one status effect per limb, with the four marks merged in: Front line Stagger, Strikers Bleed, Shooters Breach (renamed from Opening 1 Dec), Control Snare, Casters Hex. A fighter's weapon carries his limb's sticker (Claude's reading). Three different stickers on one man burst into a big hit; one man can't hold two of one kind ("stickers can stack not numbers wise", 24 Nov). Levels raised with materials at the Butcher's forge lay 1, 2 or 3 per hit; what that means now is open. Stagger before it bursts: the staggered man's hits on the Warden and the Vanguard land 20% lighter, and nobody loses a swing (24 Nov). Bleed before it bursts: it hurts the man over time, as the sim already does (25 Nov, the Skirmisher). What the other three do before they burst is open. Not built.
- A blow rolls once: dodge, parry, block, crit or hit. Six stats. No chance is ever shown, only damage and MISS. **BUILT**, rules 42. **LOCKED** (L291)
- Wardens hold the middle and stop melee blows by their Defence. **BUILT**, rules 43 (L1343). Replaced 14 Nov: the bruiser has no blocking job. The sim still plays it.
- Each side stands on its own 3 by 3 panels, and each class reaches a set shape. **BUILT in the sim**, rules 44 (HANDOFF_LOG 14757). Shapes **LOCKED** (L1366). The Warden's and the Hexer's are open: their 9 Nov bases guard and heal, and Claude's 15 Nov call was **PARKED** the same day, because Codex owns the unit combat and his duel mocks have no grid (DESIGN_LOCKS "The Warden's and the Hexer's grid shapes, PARKED"). The sim still plays Guard the cross and Touch.
- **Locked pairs. LOCKED 9 Nov, not built** (L1376 to L1383):
  - One opponent each, kept until one falls or an order breaks the pair.
  - They trade: the faster swings, the other answers, then swings back.
  - A shooter fires on his lane partner's swing.
  - Everyone pairs, the Warden and the mage too. **LOCKED 14 Nov**. The 9 Nov line kept them out (L1379).
  - Every pair fights at once.
- This is the fight Jacob means by "like a real combat like how codex made". **SAID**. It exists only in Codex's browser mock, not in the sim.
- Your fighters never run. They only die. **LOCKED**

**Three slots per unit. SAID 12 Nov, confirmed by Jacob ("yes write it in the gdd")**
- Every unit carries exactly three slots and nothing outside them. This cuts the noise of too many layers on every fighter.
- It is Jacob's own idea from 25 Oct: "3 attacks/defensekit/magic boost etc to each unit that they use in proper intervals of time" (HANDOFF_LOG 11151).

| Slot | What it is | Warden example (**LOCKED 24 Nov**) | What changes it |
|---|---|---|---|
| 1. Attack | His class attack | His bash, which staggers | Whisperer: rank 2 hits twice |
| 2. Active spell | Fires every time its cooldown is up (was Defence until 24 Nov) | Thunderstomp: thunder bolts on every enemy around him, low damage, can't miss, no debuff; in a duel just the one man, for less. More bolts by amulet colour (1 Dec, was tribe tier), more Defence from tier 3. On a global cooldown, 1 min to start (24 Nov) | The Butcher's rune, the amulet, and rank 3: Thunder Strikes, each bolt jumps to one more enemy |
| 3. Passive spell | One per tribe that fields him (was Boost until 24 Nov) | Violent Howl for the Clarth: each enemy he staggers is a stack, and at 5 an outburst hurts the enemies around him and rallies his friendlies (more damage for 2 s, 4 s with a dark gold tabard, and 5% of max health back). Leeching Strikes for Stoneveil: every sword hit and bash takes 3% of the hurt man's max health off him and gives it to the Warden (24 Nov). The four unnamed tribes' passives wait for their names | The tabard, raised at the Butcher's forge |

- **The Vanguard, LOCKED 24 Nov** (DESIGN_LOCKS "The Vanguard, the second class redone"). Slot 1, Berserker's Rage: he throws his melee weapons at three men and they stagger, 2 s with the plain weapon, 4 s with dark gold. Slot 2, Charge Smash: he rams one man so hard he flies like a cannonball into the next man, who flies into the next, and every man in the chain staggers. Slot 3 changes his next throw when its cooldown is up: Bloodridge's Dark Moon (a Hex on top, and 20% more damage taken for 3 s, 5 s with a dark gold tabard), Skullpeak's Mirror Image (copies of the axe at extra men, one with the plain tabard, four at dark gold), Thundercoast's Deep End (a pool opens under each man and a bushwhacker stabs him with a harpoon, laying a Bleed). The other eleven passives wait for names. Weak to magic, like the Warden. Stats 240, 240, 180, 120, 60, 60 fresh at tier 1. Rank 3, the Templar: Charge Smash becomes Barbaric Charge, a war machine charge where every man in the chain is stunned for 1 s and a hammer slams on him 4 s later (2 s with a dark gold amulet) for 10% of his max health. Open: every other number. Not built.
- **The class checklist. LOCKED 24 Nov** (DESIGN_LOCKS "The class checklist"): every class gets the same frame (limb, three moves, the gear he comes with, rank 3, the 600 stats, stickers) and the same seven questions in order: active spell, everyday hit, tribe passives, rank 3 upgrade, weakness, stats adding up to 900, and for a new limb what its sticker does before it bursts. The Strikers are next.
- **The Skirmisher, LOCKED 25 Nov** (DESIGN_LOCKS "The Skirmisher, the third class redone"), Jacob's own design. Slot 2, Cold Blooded Killer: he vanishes and appears behind three of their fighters one after another, and each backstab does some damage and lays a Bleed; not a finisher. While their pawns are alive the classes can't attack each other, and he is the one exception. The amulet raises the Bleed. Slot 1, Cut and Run: every few seconds he darts in, cuts once for a Bleed and springs back out; the weapon raises it. Slot 3, raised by the tabard: Clarth's Lethal Strike (the backstabs get 10% more chance to crit, 20% with dark gold), Bloodridge's Doom Blade (the Bleed does 25% more damage and lasts 6 s, 8 s with dark gold), Stoneveil's Blood's Adept (he pays his own health to throw leeches with Cut and Run, and they drain harder at each colour), Skullpeak's Quick and Easy (a sentry gun before every blink and Cut and Run, lasting longer at each colour), Thundercoast's Maelstrom (a small copy of him runs wild on every enemy, out longer at each colour). Each passive has a brutal look locked with it. The other seven passives wait for names. Rank 3, the Zealot, with a concealed pistol and a dagger and a Wild West vibe: Cold Blooded Killer becomes Sinister Strike, a pistol shot then a dagger strike at each fighter, three of them, five with a dark gold amulet. Weak to shots. Stats 120, 240, 180, 240, 60, 60 fresh at tier 1. Open: every other number. Not built.
- **The Monk, LOCKED 28 Nov** (DESIGN_LOCKS "The Monk, the fourth class redone"), Jacob's own design, in the Duelist's place. Slot 2, Control your body: he goes into the Ox stance, grows many Asura arms and throws a flurry of punches at one man, laying a Bleed for 3 s, 5 s with a dark gold amulet; more punches at each amulet colour. Slot 1, Tiger Clash: from his default Tiger stance, one devastating palm that lays a Bleed. Slot 3 changes his flurry, raised by the tabard: Hollowbone's Mind Surge (berserk mind links, harder punches and Stagger), Stormrider's Stance Overload (he turns elusive and his punches can resonate), Moonsalt's Dematerialise (circling boulders hit his man), Obsidian Crest's Diffusion Surge (10 stored hits come out as needles, harder for every hit held), Echo Reed's Neither Did I (a wave hurts everyone round him and the flurry gets 10% more crit, 25% with dark gold), Riftborn's Surprise Surprise (every punch also comes out of rifts at 3 other men, 5 with dark gold). Every passive hangs on the flurry, never the palm. Rank 3, the Mystic: Control your body becomes Mind over Matter, see-through arms of mind force in his tribe's glow, every punch 25% harder, 50% with dark gold, same flurry in a new colour. Weak to casters. Stats 180, 240, 180, 180, 60, 60 fresh at tier 1. Starting numbers set by Claude, 28 Nov (DESIGN_LOCKS "The Monk"), to tune after play: flurry every 20 s, 6, 8 or 10 punches at 40% Attack each, passives every 40 s. Open: the Mystic morph's look, which waits for a Monk sprite. Not built.
- **The Myrmidon, in the Berserker's place, LOCKED 30 Nov** (DESIGN_LOCKS "The Myrmidon takes the Berserker's place"). A tier 4 Striker now, swapping tiers with the Recon (tier 1). Dark armoured fencers with a long rapier, Ares' vibe, motto "What you give is what you get!". Slot 2, What You Give, **LOCKED 29 Nov**: a dark glow comes down on him for 6 s, a mist hurts men near him, every hit on him comes back at the hitter as a bleeding cut (10, 20, 30% by amulet), his thrusts hit harder on anyone who hit him, and every thrust flicks a black crescent at a man further off, bigger at each amulet colour. Slot 1, Dark Embrace: a thrust that lays the Bleed and stores soul pieces in his blade, which feed What You Give. Slot 3, raised by the tabard: Skygrave's Phantasmal Winds (crescents become whirlwinds hitting every man in their path, bigger each colour), Red Mesa's Drill Lance (the rapier becomes a siege drill whose thrusts keep grinding, 1, 2 or 3 extra hits), Obsidian Crest's Shatter Shock (a crescent roots the man and grows a glass crystal that cuts him in many hits, harder per soul piece). Rank 3, the Reaper (a name only): What You Give becomes Paid in Full, a fast combo of 3 big dark slashes, 5 with dark gold, bigger for every hit he took in the glow, BlazBlue Entropy Effect feel. Weak to Stagger and the Snare: a Snare stuns him and a Stagger fizzles his crescents and cancels the combo. Stats 150, 180, 150, 210, 150, 60 fresh at tier 1. **LOCKED 30 Nov.** Open: every other number. Not built.
- **The Dreadnought, in the Infiltrator's place, LOCKED 1 Dec** (DESIGN_LOCKS "The Dreadnought takes the Infiltrator's place" and "The rest of the Dreadnought"). A very tough tier 5 Striker whose kit is all damage, no tanking. The Disruptor drops to tier 3 and takes the Infiltrator's rows; Sunspire, Glassfang and Veilroot field the Dreadnought; Obsidian Crest gets the Chemist. Men sealed for life in salvaged ancient war power armour, deadpan Ironhide lines. Active, Hell's Bells: a jet fighter wing in a jet engine sheath on his back; he revs three times standing still, quickdraws the man in front, sheathes, turns his back, and three cuts open on him with Bleed. Everyday, Smashing Siegemaker: a piston fist smash into the pawns in front, Bleed, no knockback, each landed smash stores a rev, three stored skip the rev standstill. Passives: Sunspire's Discordant Ascendance (orbital sun strike), Glassfang's Draconic Legacy (glass wyrms drop molten glass), Veilroot's Fury of the Nature (druid nature burst with his slashes). Rank 3, the Splinter: the tiny madman out of the suit with a small MacGyvered revving sword; Hell's Bells becomes Bell Tolls for Me, its cuts opening on every pawn carrying his Bleed, 3 cuts, 4 with dark gold. Weak to Hex: revs take twice as long; a landed smash burns it off. Stats 270, 240, 210, 60, 60, 60 fresh at tier 1. Look: a big cyborg man of his tribe with the madman hidden inside, Men in Black style; at rank 3 the armour breaks apart and the pawn sized Splinter crawls out of the wreck. Not built.
- **The last eleven classes, LOCKED 1 Dec** (DESIGN_LOCKS "The last eleven classes"): 3 Shooters, 3 Casters, 3 Hybrids and 2 Control, still 17 classes in all. The Hybrids are three new classes that cross two limbs, like a reverse paladin. Each class is made fresh in its turn and the old names are placeholders; which Shooter and which two Casters make room is open. A Hybrid limb is a sixth limb, so its sticker, gear kind, Glutton limb and runes are open. The Marksman is next (Claude's reading). Not built.
- **The Marksman, LOCKED 1 Dec** (DESIGN_LOCKS "The Marksman, the seventh class redone"), the first Shooter. Precise gun maniacs, never snipers, archers or casters; one gun, many ammo; grapples pull him away, never in. The Shooters' sticker is now Breach (the Shade's shove trick becomes Undertow). Active, Ballista Shot: one heavy round braced on his shoulder that bounces man to man, bending sharply in the air, leaving a red trail that breaks like glass; every man it hit gets a Breach; more bounces per amulet colour. Everyday, Piercing Shot: an aimed round through the armour that always crits and leaves a glowing red crack; Ballista hunts cracked men first and crits them. Passives power Ballista, raised by the tabard: Clarth's Hourglass (spine barbs rip back out, Bleed and Breach), Cindermaw's Sluggish Shot (burning slag pools), Starforged's Stardust Shot (star mist that hurts), Ashwalker's Ash Wake (ash trail, men crusted stiff like Pompeii), Frostfang's Icy Veins (frozen in place, ice shatters into icicles), Skygrave's Tomb Fall (tomb chunks drop on the hit men), Sunspire's Divine Toll (white halo roots them in a Snare and burns), Glassfang's Ambush Strike (a wyrm rider out of the sun spears the marked men), Riftborn's Excuse Me (the bullet jumps through rifts, men spat out elsewhere). Rank 3, the Deadeye: a hooded executioner in black with a tribe piece; Ballista becomes Mercy Shot, growing heavier each bounce and ending in the lowest health man's head (the weakest pawn while pawns live), never a sure kill. Weak to armour: plain white numbers only, though Breach still sticks. Stats 120, 270, 60, 210, 60, 180 fresh at tier 1. Thunderstomp now goes by the amulet. Stickers as combos (a pair first, then a third bursts) is SAID and parked until combat. Open: the Deadeye's look and tribe pieces. Not built.
- **The War Archer, LOCKED 2 Dec** (DESIGN_LOCKS "The War Archer takes the Recon's place"), the second Shooter, tier 1 in the Recon's slot. Short tempered bow men who despise Marksmen and hate being called hunters; a long bow for the active, a short bow for the everyday hit. Active, Bad Weather: a long bow volley up into the clouds that falls screaming on their gun men first, then the men round them; every man hit gets a Breach; Pincushion, each stuck arrow lowers Defence 3 s, 5 s with a dark gold amulet. No timer: it goes up after all four Four Seasons arrows. Everyday, Four Seasons: a shuffled quiver of four arrows, each laying a Breach: Black Arrow (weakest man; dark gold Thrill of the Hunt), the nature arrow (their shooters; dark gold Rapacious Hunter hawk), the Snare arrow (whoever runs at him; dark gold Bramble Shot), and the tribe arrow. Tribe arrows, raised by the tabard: Bloodridge Plagueshot, Stoneveil Blood Moon's Grace, Starforged Starfall Assault, Thundercoast Depth Charge, Emberwake Kraken Slap, Frostfang Frostbite, Hollowbone Hivecall. Rank 3 splits for good, by materials: the Shadow Ranger (Bad Weather becomes Black Rain) or the Sentinel with a crossbow (Bad Weather becomes Grudge). Weak to melee and shield men. Stats 180, 270, 60, 270, 60, 60 fresh at tier 1. Every everyday hit feeding its active is SAID, with links for the first four later. Open: the three looks, the sticker pairs. Not built.

- **Void 24 Nov.** The Hexer's three: her blast, which lays the Hex; Evil Eye, the melee man whose blow lands on her gets the Hex; Bad Blood, a bleeding man's bleed jumps to the men next to him. **LOCKED 15 Nov** (DESIGN_LOCKS "The Warden's slot 3 and the Hexer's slots 2 and 3"). Not built.
- **Void 24 Nov.** The 12 new classes' defence and boost moves: **LOCKED 15 Nov** (DESIGN_LOCKS "The 12 new classes' defence and boost moves"). Vanguard Headbutt, Crack Armour. Berserker Blood Rage, Bloodrush. Artillerist Point Blank, Concussion Shell. Field Engineer Cover Fire, Redeploy. Duelist Riposte, Disarm. Infiltrator Smoke Bomb, Ambush. Binder Lash, Gauntlet. Recon Scramble, Range Finder. Chemist Cracked Vial, Accelerant. Disruptor Static, Jam. Conduit Ground Out, Overchannel. Herald Bellow, Dread Horn. Not built.
- **Void 24 Nov.** The 12 new classes' Butcher combos: three each were **LOCKED 15 Nov** (DESIGN_LOCKS "The 12 new classes' Butcher combos"), then every Butcher combo was cut to one per effect: **LOCKED 16 Nov** (DESIGN_LOCKS "The Butcher's combos cut to 12"). The 12 in all: Vanguard Wrecking Ball, Skirmisher Collapse, Binder Heavy Hook and Long Hook, Chemist Vent, Hexer Split Hex, Trapper Doorway, Duelist Private Door, Berserker Falling Door (new, in place of Scent Door), Warden Still Wall, Marksman Stopped Bullets (its first form), Field Engineer Stopwatch Sentry. The Artillerist, Infiltrator, Recon, Disruptor, Conduit and Herald have none. Hooks on four: Wrecking Ball cashes the Snare, Doorway lays an Opening, Private Door lays a Bleed, Stopped Bullets cashes the Bleed; the other eight have none: **LOCKED 16 Nov**. The six Glutton talents that lost their target have new ones: Gravity Mesh (more hits spring Doorway's trap), Time Lock (a Snare takes two cashes), Crawl Field (Heavy Hook crushes twice as hard), Stasis Wind Up (the Butcher's stacks burst at 2 on a held man), Light Stake (Stopwatch Sentry slows to a quarter), Rewind Wound (Vent's cloud twice as wide): **LOCKED 16 Nov** (DESIGN_LOCKS "Four hooks, six talents, stagger and the slice's classes"). Then the whole tree: 18 talents moved to new pieces, overlap meaning the same property of the same piece, and Fold Trap on the Binder's Gauntlet: **LOCKED 16 Nov** (DESIGN_LOCKS "The Glutton's whole tree retargeted"). Six talents are dead in the 8 Dec slice. **BUILT** as campaign rules 46 where the piece is in the sim; the talents on Shield Pin, the Hex, Bad Blood and the new classes wait for the class build (HANDOFF_LOG 15848).

- The **Glutton** makes any slot bigger, longer or faster. He never adds a fourth thing (his locked rule, L1064).
- The **Shade's old routes** stop being their own layer. Each becomes a version of a unit's slot 2 or 3, handed out by the Whisperer. Echo is dropped, it does not fit a unit.
- Claude's first mapping of the routes, not approved yet:
  - Warden: Sanctuary, Mirror
  - Medic: Last Refuge (once a fight, stops one fighter dying)
  - Skirmisher: Backstab, Breach
  - Trapper: Rift Mine
  - Marksman: Rupture, Fear
- **Marks and chains** ride inside slot 1. They are not separate layers. The marks became the stickers on 24 Nov.
- **Habits** stay as how a unit picks targets. They are never shown.
- The sim has slots 2 and 3 today (rules 11 defence moves, rules 12 boosts), but not a hard limit of three. Not built.

**Unit stats. SAID 12 Nov**
- Six stats, like Pokémon: Health, Attack, Defence, Speed, Spirit, Will. **BUILT**, rules 42, but fixed per class only, and nothing reads Spirit or Will yet.
- **The tribe sets the base.** Each tribe's fighters have their own spread, and higher tiers have better ones. "this what it makes to go up the tiers to get better pokemon logic." **LOCKED 15 Nov** as part of the 17 rewrite: class is the type, the tier is the strength. Not built.
- **Raw stats up to 600. LOCKED 24 Nov** (DESIGN_LOCKS "The Warden's last calls"). Tier 1 sits between 60 and 300: very low 60, low 120, mid 180, high 240, very high 300. Every stat gets +40 per tribe tier above 1, +40 at rank 3, and +20, +40 or +60 for a green, purple or dark gold weapon. Nothing passes 600. The attack table's steps triple, so every chance stays the same. The Warden: 240, 180, 240, 60, 120, 60 fresh at tier 1; 540, 480, 540, 360, 420, 360 at tier 6 with rank 3 and a dark gold weapon. Not built.
- **Each kind of hit meets one stopping stat. LOCKED 15 Nov.** Blades: Defence. Shots: can't be dodged, Defence and a shield. Shells: no shield, Speed escapes. Spells: Speed dodges, Will softens. Gas: Speed and Will. Sound: Will only. Holds take Speed. Not built; the sim still rolls one dodge from Speed against every blow.
- **The Whisperer raises them.** When she ranks a fighter up, his stats go up with it. Not built.
- **Ranks. LOCKED 15 Nov** (DESIGN_LOCKS "Ranks for the Warden and the Hexer"). Rank 2: the class spell happens one more time, a plain hit, so the Warden bashes twice and the Hexer casts twice. Rank 3: the morph, more stats and his active spell's upgrade, with his promoted name (**LOCKED 24 Nov**, DESIGN_LOCKS "Gear slots, gear tiers and rank 3"; this replaces the second slot and "same moves"). At rank 3 the fighter morphs into a new unique sprite, one per tribe and class pair, 115 in all: **LOCKED 15 Nov** (DESIGN_LOCKS "Rank 3 morphs the fighter"), replacing the Whisperer's regalia over his own sprite. Rank 2 shows nothing on the sprite: **LOCKED 15 Nov** (DESIGN_LOCKS "Rank 2 shows nothing"), so no rank wears regalia. Every rank goes when the run ends. The 17 names: **LOCKED 15 Nov**, Bulwark, Canon, Zealot, Jawsetter, Crone, Templar, Flagellant, Bombardier, Siegewright, Bladesaint, Confessor, Exorcist, Pathfinder, Plaguewright, Heretic, Martyr, Cantor (DESIGN_LOCKS "The 17 promoted names"). Not built.
- Talent trees are not stat boosters: "talent trees are unique they are not stat boosters bro". The Glutton stays out of stats.

### Layer 2: their leader causes problems

- Their leader cannot be hit while any of his fighters stands. He still fights and casts. **BUILT**, rules 43 (L1340)
- Chiefs do party wide attacks, and "busters that require 100% parry". **SAID**
- Jacob's own list of chief moves, 27 Oct (HANDOFF_LOG 11837):
  - a tank buster: parry it fully or the whole party takes it
  - a cast that strikes only your leader
  - a second cast that puts a damage over time on you
  - a Cleave now and then
  - a main attack like the Eclipse
- Each chief has five moves, and every move has more than one answer. **BUILT**, rules 3, 5 and 7 (L443)

| Chief | His five moves |
|---|---|
| Bloodridge | Cleave, Brand, Eclipse, Burning Ring, Sun Mantle |
| Skullpeak | Steel Storm, Hook, Rifle Line, Iron Advance, Overclock |
| Stoneveil | Blood Call, Basin, Leeches, Open Veins, Transfusion |
| Thundercoast | Tide, Sluice Gate, Riptide, Tidal Bore, Storm Surge |

- You see a chief's next move 6 seconds early. **BUILT**, rules 5
- "One big moment at a time." **LOCKED** (L445)

### Layer 3: your leader answers

**The parry. LOCKED and BUILT**, rules 26 (L1220 to L1224)
- The window is the last 0.2 s before a big blow lands.
- The cue is on the attacker: a gold rim while it winds up, then his whole body flashes gold. Nothing on the HUD. (L1290)
- A parry cancels the move, staggers him 2 s, fills one bar, and hits him back.
- A missed Hold is a whiff: the blow lands in full and your squad takes 50% more for 1 s.
- Normal blows are never parried. "Nothing big is unparryable."
- "parry is the ultimate move ... you cant make it a side mechanic bro". (L573)

**The parry meter. LOCKED and BUILT**, rules 22 (L1139 to L1141)
- Three bars. Every parry fills one. A miss takes none.
- Each bar you hold makes combos and cash ins 10% stronger.
- Three bars cast your chief spell, and that spends all three.

**The buttons today. LOCKED**
- Hold (the parry), Fall Back (the safe dodge), Focus Fire (all on one enemy), Unleash (the nerve attack), and a 5th button for a chief's spell. (L68, L386)
- In Jacob's saved fights he pressed Unleash and Focus Fire, and never Hold or Fall Back. (HANDOFF_LOG 13535)

**The buttons are being redrawn. SAID**
- "I don't want these four buttons to be exactly what they are right now." "These four actually make no sense."
- The four buttons become the leader's own kit. He counters the other leader's moves while the units fight.
- Jacob said the same on 26 Oct: the buttons are "not a ceiling". (HANDOFF_LOG 11789)
- His first rule for the buttons, 2 Oct: they refill so the player stays busy, and they are "signature moves taken from broken tribes". **LOCKED** (L85)

**What the new buttons are. OPEN. This is call 1, where we are now.**
- One proposal is on the table, Claude's, not approved. Jacob said "go deeper", not "lock it":
  - A parried move fills a bar with that move's own icon.
  - Pressing the bar spends the move, thrown by one of your fighters.
  - A held move can answer a different problem.
  - Three bars still buy the chief's big move.
- Jacob's test for any button: it must not be a stat with a timer. It has to solve a real problem in our own fights.

---

## 6. Champion and chief

- **The champion, stage 4.** The tribe's duel champion with a chief's power. He stands in the front row and can be hit from the start. He winds up the tribe's spell for your leader to parry. Kill him and the band breaks. **BUILT**, rules 43 (L1341)
- **The chief, stage 5.** Fought alone, in three phases: learn him, his change at half health, his desperation under 30%. Only Bloodridge's phases are built. **LOCKED** (L1342)
- "Boss fights, everything should be different. And how you tackle that is all the gameplay." **LOCKED** (L441)
- When his nerve runs out he kneels, with no timer. Hold spares him. **LOCKED** (L449)

**What rivals learn**
- A chief learns only from fights against him, one lesson per fight, on one move. **BUILT**, rules 9 (L661)
- Whatever he learned to answer, the same button now baits him into an opening. **LOCKED** (L600)
- A hunter who beats you learns one trait against your most used button. **LOCKED** (L376)

---

## 7. Presentation locks

- 2.5D battle screen. Three quarter view fighters. **LOCKED** (L20, L114)
- Parry gold belongs to the parry alone. **LOCKED** (L1303)
- One short word per cash, never a sentence. **LOCKED** (L1302)
- Gear is never drawn on the fighter. **LOCKED** (L416)
- The "three tit rule": every character and region has one look you get in one second. **LOCKED** (L82)
- No riding monsters, no mutations, never a copy of one source. **LOCKED**
- The nine cult soldiers (18 Oct) are the prologue army and the shape templates for nine classes. They never join a squad. **LOCKED 15 Nov** (DESIGN_LOCKS "The nine cult soldiers are class templates")
- All UI art follows the leader's sprite: his plum and copper with the Pal screens' navy, astral cyan and gold, their kit at pixel size 2, painted scenes cut to 48 colours. **LOCKED 19 Nov** (DESIGN_LOCKS "All UI art follows the leader")
- The War Roll (the squad screen at the start of a run, Skullpeak first), a moving screen at 1440 x 900, one painting kept at 1x like the camp, its new colours from ramps of locked colours: the owl brow platform and the doorway tear with Skullpeak's skull fortress filling it, no stairs; an obsidian sky with the gold old god on the right, his eyes blinking, and the cult's pearl home world; a fleet of every kind of ship flying left; the moonlit world below turning along the horizon under a silver blue haze, Skullpeak's range and turquoise lights on the left, Bloodridge's ash and lava on the right, the Thundercoast sea far left, the war in turquoise and ember, the beast walking out and back, lightning on her place under the Sovereign's red storm; the mothership and the rival watching; Vessa walks out of the gate and back in; the gold circle and gold dust glow. A code clip from painted and PixelLab parts, not in Unity. **LOCKED 24 Nov, clip 244 locked 25 Nov** (DESIGN_LOCKS "The War Roll, locked as a moving screen")

---

## 8. What the sim has, by rules number

| Rules | What | Jacob's verdict |
|---|---|---|
| 26 | The 0.2 s parry | Locked |
| 38 | The Pit | "they are just lunging forward thats it" |
| 40 | One blow at a time | "an eyesore" |
| 41 | Units brawl at once, leader is the parry circle | His "Go" |
| 42 | The attack table and six stats | Built on his "Go, build it" |
| 43 | Leaders, champion, Wardens in the middle | Locked |
| 44 | Grid and class shapes | Built on "Build it". Not picked over the mocks |
| not built | Locked pairs | Locked 9 Nov |

Rules 44 is not committed and not in Unity.

---

## 9. The open calls, in order

One at a time. On 14 Nov Jacob opened the classes, so we are on that one now.

0. **The classes.** Every class is a fighter, the Warden a bruiser and the Medic a mage: **LOCKED 14 Nov**. The 17 rewritten with a who beats who chart and two new per tier: **LOCKED 15 Nov**. The mage is the **Hexer: LOCKED 15 Nov**. The Guard mark became the **Hex: LOCKED 15 Nov**. Their other slots, Shield Pin, Evil Eye and Bad Blood: **LOCKED 15 Nov**. Their grid shapes: **PARKED 15 Nov** until Codex's unit combat settles. Their Butcher combos, Curse Well, Split Hex, Old Wounds and Wrong Door: **LOCKED 15 Nov**. Their habits and pair: **PARKED 15 Nov**, Covered Treatment dropped. The Healers limb became **Casters: LOCKED 15 Nov**. Ranks, rank 2 hits twice and rank 3 promotes by name: **LOCKED 15 Nov**. The 17 promoted names: **LOCKED 15 Nov**. Every piece the class change parked is settled, or parked behind Codex's unit combat. The 12 new classes' defence and boost moves: **LOCKED 15 Nov**. Their 36 Butcher combos: **LOCKED 15 Nov**, then every Butcher combo cut to 12, one per effect: **LOCKED 16 Nov**. Their marks: **LOCKED 15 Nov**. Which classes each tribe fields, rolled once: **LOCKED 15 Nov**. Chiefs stand apart from their tribe's five: **LOCKED 15 Nov**. Rank 3 morphs the fighter into a new sprite per tribe and class, and rank 2 shows nothing, so no rank wears regalia: **LOCKED 15 Nov**. Hooks on four of the 12, new targets for six Glutton talents, stagger as a plain status, and the slice keeping the old five: **LOCKED 16 Nov**. The whole Glutton tree retargeted: **LOCKED 16 Nov**. The Hex's cash word, HEXED, black with a bone edge, and every cash word at pixel size 2: **LOCKED 16 Nov**. Which classes each Glutton limb covers, by role (big guys, melee, ranged, holders, curse guys): **LOCKED 16 Nov**. Left: the morphs' looks, every number, and building it, which is Codex's job (HANDOFF_LOG 15562). **23 Nov, the order from here (SAID, not locked):** each class first, then its own gear, then how that gear tiers, then how it morphs at rank 3; after that the Butcher augments that gear, since he is the gear provider. Jacob calls it step 1 of making builds, combos and talent trees fit together. The Glutton tree gets checked again later, "But not now". The Bulwark morph pilot (fur mantle, eight moves) is made but not locked (HANDOFF_LOG 16510). *We are here.*
1. **The leader's buttons.** What the four are. Phase, Portal Smack (in place of Tectonic Shift, 19 Nov) and tool 3 are locked; tool 4 is open.
2. **Where the Shade goes.** Her tricks sit on the old four buttons.
3. **How a road fight ends.** "All die, next stage" (**SAID**) against nerve breaks (the locks).
4. **The kit split.** Which chief moves the road and the champion show, and which are saved for the chief.
5. **The other tribes' roads.** Only Bloodridge's fighters carry their chief's moves.
6. **The look of the unit fight.** Pairs are locked but not in the sim. Codex's mocks: blocks read but dead, free fighters became one ball, pairs lost the bands. Grouping pairs by band was ordered on 10 Nov (HANDOFF_LOG 15077).
7. **Bands of bodies and tribe against tribe.** Jacob called tribe against tribe "actually great". Not locked.
8. **The leader's clips.** The parry and each button.

---

## 10. Things in the locks that disagree

These need a call each. They are not settled by this file.

- **A missed Hold.** The 1 Nov whiff says the blow lands in full. Older lines still let a Hold soak a swing. (L1223 against L1089)
- **Hitting the chief.** He cannot be hit while his band stands, but many locked answers are "Focus Fire on him". (L1340)
- **Captures.** Nobody is captured since rules 11, but Grudge and a rank rule still mention captures. (L827 against L316, L1129)
- **Execute.** Deleted, but older chief sections still show it. (L756 against L449)
- **Nerve.** No one line says how a road fight ends on nerve now.
- **Road length.** Three rows then the chief, but also a fourth row. (L322 against L1348)
- **Grid.** One line says not built, a later one says built. The sim has it. (L1360 against L1379)
- **Not written in the locks at all:** The Pit, one blow at a time, the attack table and its stats, rules 41, the Pal duos, Jacob's 25 Oct calls.

---

## 11. Rejected. Do not pitch these again

**Standing, from the locks and the log**
- A game centred on studying a learning enemy and pressing Hold over and over. (HANDOFF_LOG 10868)
- Chiefs using your own buttons back at you: "copy paste of the same formula". (L441)
- A boss you can only kill in one fixed order. (L441)
- Four buttons that are pure benefits: they "make the game easier". (HANDOFF_LOG 11893)
- Number rank tables: "generic". (HANDOFF_LOG 11939)
- Gear slots like an RPG: "we already lost". (HANDOFF_LOG 11766) **Reversed by Jacob 24 Nov:** three gear slots per unit are LOCKED (DESIGN_LOCKS "Gear slots, gear tiers and rank 3").
- Three layers of combos at once.
- Pal picks that are number tweaks: "these are not combos". (L893)
- Too much text: "its like a encyclopaedia". (HANDOFF_LOG 12819)
- Free targeting: "wahts the point of having traits when unis can behave how ever thy want". (L1355)
- Deck builders, a collector loop, hit chances on screen.

**From 10 and 11 Nov**
- A stripped five against five: "what is player doing then??"
- Five against waves.
- The leader as Batman: "he's taking all the credit and the units are again left".
- The leader as a Hades character: "by far the worst".
- Four kinds of parry: too heavy.
- Ward, Cleanse, Call, Burst: "generic as shit".
- Copying Kingdom Rush's three buttons. It was an example of a kit that fits its own game.
- Convert: "speed runners will run convert runs and kill my game".
- Tug of war, a shield wall parry, one spotlight duel, a gang as a health bar, three small fights.
- Formation calls, retiring buttons, the mind link carrying burns: "dogshit".

**From 12 Nov**
- Any button that counters one kind of boss move. Gaze, Seize, Graft, Decree, then Silence, Devour, Invert, Ordain: "they counter a problem again which gives radical advantage over the chief speedrunners will know wht to use and break my game".
- A kit that reads like a boss's small kit. It has to look like a species that runs the universe.
- Buttons designed with no chief fights under them. The kit has to hold across every tribe's boss fight.
- Talent trees as stat boosters.

**From 14 Nov**
- Tank and healer classes: "we don't need tank and healer". Codex's duel and support mocks: "WTF is happening here ?"
- Claude's first fix, a Warden whose blocks load a slam and a Medic who finishes the most hurt enemy: "Change it".
- Adding Fire Emblem classes on top of the 17: "Not actually integrating fire random classes into it".
