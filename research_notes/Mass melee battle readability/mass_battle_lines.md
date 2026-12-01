# Mass melee battle readability: how shipped games make a crowd read as two armies with a front line

Source strength tags used on every finding:
- DEV = developer or publisher confirmed (their own blog, patch notes, interview quote)
- SECOND = second hand report of a developer statement (press write up)
- COMMENTARY = informed outside analysis
- FAN = fan wiki, modder or player post
- SNIPPET = I only saw the search result summary, the page itself was not opened (or refused the fetch). Treat as a lead, not a fact.

Overall warning for the report writer: the hard internals asked for (Total War's pairing algorithm, Bannerlord's opponent picking code, TABS targeting) are NOT publicly documented in anything I could open. No GDC talk, Game AI Pro chapter or Creative Assembly blog on line keeping or matched combat pairing turned up in about 25 searches and fetches. The firmest concrete rule sets found came from auto battlers (Legion TD 2, Mechabellum, Teamfight Tactics), which are also the closest genre match to Kindred Siege.

## 1. Total War (Warhammer II and III, Shogun 2): holding a line, matched combat, cohesion

### Takeaway
Total War reads as lines because the unit, not the soldier, is the thing that moves: soldiers are tethered to their block and cannot stray far from it, and blocks are told to stand side by side. Matched combat (two soldiers locked in one synced animation) is a presentation layer that was strongest in Shogun 2 and was cut back to heroes and monsters in Warhammer; the exact pairing rule is not published.

### Cited Findings
- Soldiers "cannot push too far from the rest of their unit". A few soldiers caught on the edge of a block stop the whole block from pushing through a gap. The author calls this sticking "a necessary response" that stops cavalry slipping between infantry to reach the archers. COMMENTARY (historian's analysis of the shipped behaviour). Source: [ACOUP, Total War's Missing Infantry Type](https://acoup.blog/2022/04/01/collection-total-wars-missing-infantry-type/)
- Every Total War unit is one troop type with identical kit. Mixed units (shields in front, bows behind inside one block) do not exist; the line is built by placing separate blocks. Missile units can auto retreat from contact but cannot retreat into a friendly pike block. COMMENTARY. Source: [ACOUP, Total War's Missing Infantry Type](https://acoup.blog/2022/04/01/collection-total-wars-missing-infantry-type/)
- In Warhammer, gun units "are just permitted to fire through other members of their unit" whatever the depth or width. Rank depth is not modelled for shooting. COMMENTARY. Source: [ACOUP, Total War's Missing Infantry Type](https://acoup.blog/2022/04/01/collection-total-wars-missing-infantry-type/)
- Matched combat files "define synchronized combat animations between units": which animation files, what conditions must be met, and the participants per entry. So pairing is data driven by conditions, per animation pair. FAN (modding tool documentation), SNIPPET. Source: [RPFM matched_combat docs](https://frodo45127.github.io/rpfm/api/rpfm_lib/files/matched_combat/index.html)
- A modder's description: with matched combat "the soldiers face the enemy while fighting" and clash in synced animation "when possible"; without it soldiers strike air in the general direction of the enemy and enemies die without being visibly hit. FAN, SNIPPET (the quote came back from Steam workshop comment pages; which of the three pages holds it was not confirmed). Sources: [Steam workshop, 3K mod comments](https://steamcommunity.com/sharedfiles/filedetails/comments/2040616468); [Steam workshop, Thrones mod comments](https://steamcommunity.com/sharedfiles/filedetails/comments/2550483605); [Steam workshop, WH3 mod discussion](https://steamcommunity.com/workshop/filedetails/discussion/2895227844/4361248897894034042)
- Same modder: Shogun 2 has the fullest matched combat of the series; Warhammer 1 and 2, Troy and Three Kingdoms keep it only for heroes and big monsters, not rank and file. FAN, SNIPPET. Sources as above.
- The cost of full matched combat in Shogun 2 and Rome 2 era games, as a player remembers it: "20 dudes surrounding one enemy but they'd only attack one at a time because they'd have to get into animation to do anything". FAN, SNIPPET. Source: [r/totalwar comment](https://redlib.belloworld.it/r/totalwar/comments/1d7oqf1/its_all_about_that_peacefull_ocupation/l71eigm/?context=3)
- Shogun 2's samurai "occasionally broke off into brief animated duels", which Rome 2 expanded. SECOND, SNIPPET. Source: [PC Gamer, Rome 2 preview](https://www.pcgamer.com/au/total-war-rome-2-preview-every-detail-about-the-new-engine-naval-combat-multiplayer-and-mods)
- Locked groups (Ctrl+G) keep their relative formation while moving. One guide says a locked group given an attack order picks targets by each unit's position in the formation, where an unlocked group all converges on the one target and blobs. A Steam thread reports different behaviour (locked army charges anything in range). The two disagree; may differ by game or patch. FAN, SNIPPET (the guide page refused the fetch). Sources: [Prima, Formation Control Guide](https://primagames.com/featured/total-war-warhammer-formation-control-guide-tips); contradicted by [Steam discussion, Warhammer II](https://steamcommunity.com/app/594570/discussions/0/1735465524719365015/?ctp=2)
- Creative Assembly's own tutorial advice is a solid line with unit sides touching so the enemy cannot get behind it. DEV (Total War Academy), SNIPPET. Source: [Total War Academy, Basic Tactics](https://academy.totalwar.com/battle-basic-tactics/)
- Cohesion in Total War is a morale number, not a spacing rule. Factors: unit casualties, army casualties, rate of loss, friends routing, fatigue, friends on the flanks, strong enemies near. Example penalties the author measured in Warhammer: rear charge about -14, stronger enemy -4, allies routing -6, general dead -10, against a 36 leadership peasant mob that still held. COMMENTARY. Source: [ACOUP, Morale and Cohesion](https://acoup.blog/2022/07/01/collections-total-generalship-commanding-pre-modern-armies-part-iiic-morale-and-cohesion/)
- Splash attacks: patch 6.0.0 of Warhammer III capped how many targets a splash attack can hit by a weapon strength ratio, then partly reverted it. Shows that "how many men one swing can hit" is a tuned rule. DEV (hotfix notes), SNIPPET via press. Source: [Bell of Lost Souls on the WH3 hotfix](https://belloflostsouls.net/?p=558757)

### Inferences
- The line comes from three stacked rules, none of them clever: (a) the block has a slot for every soldier and soldiers are pulled back to their slot, (b) blocks are placed edge to edge, (c) an attack order maps each block to the enemy block opposite it, not to the nearest or weakest. Remove (c) and you get the blob the guides warn about.
- Matched combat is expensive for flow: a paired man is busy, so bystanders wait. Creative Assembly dropping it for rank and file in Warhammer suggests it reads well up close but stalls crowd damage. For a 32 fighter fixed screen, pairing is affordable, but the "others wait" cost must be designed for (for example pawns may gang up, only heroes get true one on one).
- For Kindred Siege: hero plus 3 pawns is already a Total War "unit". Tethering each pawn to a slot near its hero, and matching squad to opposing squad by position (class on class), copies rules (a) and (c).

### Gaps
- The real pairing algorithm (who pairs with whom, when a pair forms, percentages) is not public in anything I found. No Creative Assembly blog, GDC talk or Game AI Pro chapter on it surfaced.
- Whether only front rank entities attack in Warhammer, and entity spacing numbers, were not found. The fan wiki page on Break (routing numbers) returned HTTP 402.
- An AIIDE paper, "Learning Combat Outcomes in Creative Assembly's Total War", exists ([link](https://ojs.aaai.org/index.php/AIIDE/article/view/36830)) but was not opened; it is about predicting outcomes, probably not line keeping.

## 2. Mount and Blade II Bannerlord: formations, opponent picking, how lines break

### Takeaway
Bannerlord runs three AI layers: an army plan, a formation that hands out orders, and an individual agent that picks its own target and swings. The line holds only while the formation order is "hold" or "shield wall"; the charge order explicitly lets everyone go "in no particular order", which is where the scrum comes from.

### Cited Findings
- "Each individual agent in a battle is controlled by its own AI", which handles movement, target selection, attacking and defending. DEV (TaleWorlds dev blog, read via mirror). Source: [Bannerlord dev blog, Combat AI](https://www.gamebanshee.com/k4h4h)
- Formation AI sits one level up and decides the behaviour per formation: "attack, defend, flank, retreat, etc." It issues orders; individuals interpret them. It uses the same commands the player has ("our combat AI doesn't cheat!"). DEV. Source: [Bannerlord dev blog, Combat AI](https://www.gamebanshee.com/k4h4h)
- Tactic layer: reads terrain and both armies' makeup; cautious lords "seize the high ground before setting up in a defensive formation", aggressive ones attack early. Formations "will try to stick to the plan" unless there is urgent need. DEV. Source: [Bannerlord dev blog, Combat AI](https://www.gamebanshee.com/k4h4h)
- The 2020 melee overhaul made individual AI give "greater consideration to the orders issued to it by the formation AI"; the worked example is a bot holding a shield wall who changes attack direction when his opponent is blocking the right way. DEV, SNIPPET. Sources: [Bannerlord dev blog, AI Melee Combat Overhaul](https://gamebanshee.com/3ua66); [AltChar report](https://www.altchar.com/game-news/mount-blade-2-bannerlord-dev-shows-off-ai-melee-combat-overhaul-aFJSl3w4fuLj)
- Arrangements available: Circle, Column, Line, Loose, Scatter, ShieldWall, Skein, Square, with a width setting. FAN (mod page listing the game's arrangement names), SNIPPET. Source: [Nexus, Army Formations Made Easy](https://www.nexusmods.com/mountandblade2bannerlord/mods/1531)
- The charge order (F3) has units charge enemy forces "in no particular order". FAN, SNIPPET. Source: [GamerGuides, Bannerlord tactics](https://gamerguides.com/mount-and-blade-ii-bannerlord/guide/introduction/useful-gameplay-tips/tactics)
- Lines break late: in one logged Bannerlord battle the loser broke at 96.3 percent casualties (472 killed, 503 wounded, 37 left). COMMENTARY. Source: [ACOUP, Morale and Cohesion](https://acoup.blog/2022/07/01/collections-total-generalship-commanding-pre-modern-armies-part-iiic-morale-and-cohesion/)

### Inferences
- Bannerlord shows the failure mode Kindred Siege has: once agents pick targets freely (charge), the formation dissolves. The fix in the shipped game is not smarter target picking, it is keeping a formation order active above the agent.
- A two layer split fits a deterministic integer sim well: squad layer decides where the squad stands and which enemy squad it faces; fighter layer only picks among targets inside that assignment.

### Gaps
- No source states how an agent scores opponents (distance, facing, threat). TaleWorlds' blog says only that the individual layer does it. The code names (FormationAI, BehaviorCharge and so on) were not confirmed by any page I opened.
- No numbers for unit spacing, ranks or file depth.

## 3. 2D side view and small squad games: how fighters are placed so the melee reads

### Takeaway
The 2D games that read well fix the ranks by role and never let them mix: shield or melee bodies in front, shooters behind them, and the front body leads the move. Grid squad games (Ogre Battle, Unicorn Overlord) go further and make the front row physically block melee from reaching the back row in the same column.

### Cited Findings
- Kingdom Two Crowns: a squad is one squire or knight plus archers assigned to him. The squire "moves out first as the vanguard and shields the archers while they shoot". If he loses his shield the squad stops being a squad and the archers revert. Squad size reported as 3 to 5 archers (source itself marks this uncertain). Squads are sent for 4 coins each. FAN, SNIPPET. Sources: [yekbot, Squires](https://www.yekbot.com/kingdom-two-crowns-squires/); [Dot Esports, destroying portals](https://dotesports.com/indies/news/how-to-destroy-portals-in-kingdom-two-crowns)
- Stick War (Order empire): the standard formation is a Spearton phalanx in front protecting Archidons who shoot from behind. An App Store update note for Legacy mentions "improved unit formations". FAN (fan written, and partly about Stick Empires not Legacy), SNIPPET. Sources: [Stick War Wiki, Order](https://stick-war.fandom.com/wiki/Order); [App Store listing](https://apps.apple.com/bt/app/id1001780528?l=en-gb)
- Unicorn Overlord: every unit has a front row and a back row. Front is for sturdy classes (Hoplite, Knight, Fighter, also dodge heavy Thief); back is for Witch, Wizard, Hunter, Priestess, Arbalist. Some attacks pierce a column and hit both rows. FAN (strategy guides), SNIPPET. Sources: [Prima, best unit formations](https://primagames.com/gaming/unicorn-overlord-best-unit-formations); [Dot Esports, composition and formation](https://dotesports.com/unicorn-overlord/news/best-unit-composition-and-formation-in-unicorn-overlord)
- Ogre Battle 64: units of up to five on a 3 by 3 grid. Row changes what a class does (a Paladin gets 3 melee attacks in front, heals from the back). A fan FAQ says if someone stands in front of you in your column, melee has to go through them first. A critical hit pushes the target back a row if the space is free. Left column fighters can only reach the enemy's left and centre columns (player forum claim, weaker). FAN, SNIPPET. Sources: [LP Archive, Ogre Battle 64](https://lparchive.org/Ogre-Battle-64/Update%2002); [Nintendo Life forum guide](https://www.nintendolife.com/forums/wii/ogre_battle_64_guide); [Hardcore Gaming 101](https://www.hardcoregaming101.net/ogre-battle-64-person-of-lordly-caliber/)
- Legion TD 2 (auto battler, top down but the firmest rule set found), read in full: FAN (the game's wiki.gg). Source for all bullets below: [Legion TD 2 wiki, Pathing and Targeting](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
  - If a target is in attack range, attack it. If none is in attack range but one is in acquisition range, walk to it and allow a switch to a better target on the way. If neither, walk to the destination.
  - Acquisition range is larger than attack range, more so for melee. No numbers given.
  - Tie break among targets in attack range: higher missing flat health first (flat, not percent, so tanks get focused, not squishies); then closer target, for ranged only; melee skip the distance step.
  - No run around rule: a unit never walks past a valid target in front of it to reach a preferred one further back.
  - Movement uses boids (steering, alignment, cohesion, goal, avoidance) and units may walk through each other for smoothness.
  - Placement advice that follows from the rules: tank one column nearer the centre so it has the shorter path and is met first.
- Mechabellum: "Units will generally target or move towards that which is closest"; facing matters a little; the player cannot touch anything once the battle phase starts, so all readability comes from deployment. FAN (community wiki). Source: [Mechabellum wiki, Targeting](https://mbwiki.dreamhaven.com/mechanics/targeting)

### Inferences
- The shared rule across Kingdom, Stick War, Unicorn Overlord and Ogre Battle: rank is a property of class, set before the fight, and the front rank is a wall the enemy melee must go through. Kindred Siege's "hero cannot be hurt until his 3 pawns die" is the same rule; making it visible means the pawns must stand between the enemy and the hero, not beside or behind him.
- Legion TD 2's no run around rule is the single most transferable line keeping rule for a deterministic sim: it costs one integer check and it is what stops fighters threading through the front to chase a preferred target.
- Kingdom's squad (one shield body leading, shooters trailing at fixed offsets) is a direct model for a hero with pawns on a side view screen: the leader moves first, the rest keep their offsets.

### Gaps
- Nothing usable found for Age of War, Swords and Souls, Advance Wars battle scenes or Hammerwatch. Not searched deeply; no claims made.
- Stick War Legacy's actual formation code or spacing: not found. The Stick War material is fan strategy writing, partly about a different game in the series.
- Unicorn Overlord's exact rule for when melee can reach the back row was not stated in any source I saw. The Ogre Battle column blocking rule is from a fan FAQ excerpt that cut off before the ranged case.

## 4. TABS, UEBS, Ancestors Legacy, Dawn of War: what makes two units visibly fight each other

### Takeaway
Dawn of War is the clearest case: the fight reads because two models are locked into one shared animation. The 2004 game did it only on the killing blow; Dawn of War 4 does it for all melee with a "Combat Director" that keeps deciding who is near, who damages whom and how. The exact pairing rules are not published for any of these games.

### Cited Findings
- Dawn of War (2004): every unit has its own sync kills that trigger on the killing blow; otherwise units trade the same attack animations until one dies. SECOND, SNIPPET. Source: [PC Gamer, Dawn of War deserves a remaster](https://www.pcgamer.com/warhammer-40000-dawn-of-war-deserves-a-remaster)
- Relic's design director Philippe Boulle on melee's job in Dawn of War: it is "more of a tactical play about tying down units and preventing them from firing". DEV (interview), SNIPPET. Source: [Warhammer Community interview](https://www.warhammer-community.com/articles/ju2lidts/interview-with-design-director-of-dawn-of-war-definitive-edition)
- Dawn of War 4 Combat Director, read in full: it continually assesses each fight (who is nearby, who the enemy is, who should damage whom and how) and stitches animation snippets to fit. Sync kills are defined as when units "stop fighting with generic animations and engage in a one-on-one fight to the death". The team's question was "Why only sync the last few attacks? Why not sync everything?" It claims "many thousands of permutations". DEV (publisher post by King Art). Source: [Deep Silver, Combat Director](https://www.deepsilver.com/games/dawn-of-war-iv/news/take-a-closer-look-at-dawn-of-war-iv-s-brutally-satisfying-combat-director)
- Dawn of War 4 playtesters asked for longer fights so they could watch the synced combat. SECOND, SNIPPET. Source: [PC Gamer](https://www.pcgamer.com/games/rts/dawn-of-war-4-playtesters-want-the-combat-to-take-longer-because-of-how-much-they-enjoy-watching-it/)
- The developers' early worry about full synced melee was responsiveness ("is this not responsive enough"). SECOND, SNIPPET. Source: [TechRadar](https://techradar.com/gaming/warhammer-40-000-dawn-of-war-4-creative-director-says-the-games-advanced-animation-system-is-an-evolution-of-the-melee-system-that-initially-sounded-pretty-much-impossible-our-big-concern-was-is-this-not-responsive-enough)
- GamesRadar notes sync kills were tried "to some success" in Total War: Warhammer "but were often inconsistent". SECOND, SNIPPET. Source: [GamesRadar](https://www.gamesradar.com/games/real-time-strategy/help-me-warhammer-40k-dawn-of-war-4-is-so-good-ive-been-replaying-the-same-mission-for-3-hours-and-pestering-its-devs-who-have-been-studying-the-blade-and-bolter)
- TABS: a community mod ("Tactics") adds a rule the base game lacks: melee units re pick targets preferring enemies that fewer allies are already attacking, to cut dogpiling. That it had to be modded in implies the base game does not spread targets. FAN (mod page), SNIPPET. Source: [Thunderstore, TABS Tactics mod](https://thunderstore.io/c/totally-accurate-battle-simulator/p/wnunnuns/Tactics/)
- Ancestors Legacy: once two squads connect, the player loses fine control; retreat gives a few seconds of melee invulnerability and a speed boost, then no control for a while; higher morale means a shorter retreat. One player saw a flanked squad in a corridor with no figure actually fighting, the men "cheering on" the other squad. FAN (player posts), SNIPPET. Sources: [Steam discussion 1](https://steamcommunity.com/app/620590/discussions/0/1697175413683951346); [Steam discussion 2](https://steamcommunity.com/app/720380/discussions/0/1692662484257934528)

### Inferences
- Two visible layers of "these two are fighting": squad lock (Ancestors Legacy, Dawn of War tie up: once squads touch they are committed to each other) and model lock (sync animation between two bodies). Kindred Siege's class on class squads are the squad lock; a short paired animation on kills or parries is the cheap model lock, as Dawn of War 2004 did it (kills only).
- Dawn of War 4's finding that watchers want longer fights when the pairing is visible matters for a watched, not controlled, game.
- The TABS mod's rule (prefer enemies with fewer attackers on them) is a cheap integer rule that spreads a crowd into pairs along a line without any animation work.

### Gaps
- TABS base game targeting: no developer source found. A search summary claimed a wiki line about melee units closing to weapon range and ranged units not backing off, but the page it pointed to did not contain it when opened. Unverified. A second summary claim (AI targets the highest current health) came from a Steam page for a different game and was thrown out.
- Ultimate Epic Battle Simulator: nothing found, not searched in depth.
- Whether models are invulnerable during a Dawn of War sync kill: not confirmed by any source found.
- Ancestors Legacy has no developer source here, only player posts.

## 5. Where ranged units and casters stand, and whether they move or hold

### Takeaway
Everywhere checked, shooters stand behind a melee body and the melee body is what the enemy must meet first. They either hold a fixed offset behind their shield (Kingdom, grid games) or advance only until something is in range and then stop (auto battlers).

### Cited Findings
- Kingdom Two Crowns: archers trail a squire who goes first and shields them; without the shield bearer there is no squad. FAN, SNIPPET. Source: [yekbot, Squires](https://www.yekbot.com/kingdom-two-crowns-squires/)
- Unicorn Overlord: casters, archers and healers go in the back row; tanks in front. FAN, SNIPPET. Source: [Prima, best unit formations](https://primagames.com/gaming/unicorn-overlord-best-unit-formations)
- Ogre Battle 64: melee classes front, ranged and magic back; same class changes its action by row. FAN, SNIPPET. Source: [LP Archive, Ogre Battle 64](https://lparchive.org/Ogre-Battle-64/Update%2002)
- Legion TD 2: any unit stops and attacks as soon as a target is in attack range, so long range units halt further back by rule, with no special "stay back" logic. Ranged units break ties by closest target; melee do not. FAN. Source: [Legion TD 2 wiki, Pathing and Targeting](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- Total War: missile units can auto retreat from contact (skirmish), but cannot fall back into a friendly block; in Warhammer they shoot through their own unit's ranks. COMMENTARY. Source: [ACOUP, Total War's Missing Infantry Type](https://acoup.blog/2022/04/01/collection-total-wars-missing-infantry-type/)
- Total War's block sticking exists largely to stop enemy cavalry passing through the melee line to the shooters behind. COMMENTARY. Source: [ACOUP, Total War's Missing Infantry Type](https://acoup.blog/2022/04/01/collection-total-wars-missing-infantry-type/)
- Dawn of War: melee's job is to tie shooters down so they stop firing. DEV, SNIPPET. Source: [Warhammer Community interview](https://www.warhammer-community.com/articles/ju2lidts/interview-with-design-director-of-dawn-of-war-definitive-edition)

### Inferences
- Simplest shipped rule: "walk until a target is in range, then stand". With range as an integer per class this sorts a squad into ranks by itself, melee in front, shooters a range length behind. Add the no run around rule and shooters cannot be reached until the bodies in front are dead.
- For Kindred Siege's hero with 3 pawns: if a caster hero's pawns are his screen, the caster should hold his offset behind them and not advance when they engage (the Kingdom squad pattern).

### Gaps
- No source gave a number for the gap between the melee line and the shooter line in any game.
- Whether casters reposition after their screen dies was not covered anywhere.

## 6. Avoiding the long empty tail where a few survivors wander far apart

### Takeaway
Shipped games end the fight by rule before it thins out: Total War breaks the whole losing army once losses pass a threshold, and auto battlers switch on an overtime buff that ramps damage every second. Both are blunt, global and timed, not smart.

### Cited Findings
- Teamfight Tactics, patch 9.16 (2019): 30 seconds into every battle overtime starts for 15 seconds: 300 percent attack speed, 200 percent ability damage, 66 percent shorter crowd control, 66 percent less healing. Aim: fewer draws. FAN wiki copy of DEV patch notes, SNIPPET. Source: [LoL Wiki, V9.16 TFT](https://leagueoflegends.fandom.com/wiki/V9.16_(Teamfight_Tactics))
- Teamfight Tactics, patch 13.22 rework: a buff that stacks every second: 10 percent more damage, 10 percent more attack speed, 10 percent less healing and shielding (cap 70 percent), 10 percent less crowd control duration (cap 70 percent). Stated aim: fights that end "quickly, but not suddenly". DEV (Riot patch notes), SNIPPET. Source: [TFT patch 13.22 notes](https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/teamfight-tactics-patch-13-22-notes/)
- Total War "army losses": a morale penalty that becomes very large once the army's losses are severe. It is the backstop that makes even high leadership units run, and it "stops low-leadership units from fighting on after their army has been destroyed". COMMENTARY. Source: [ACOUP, Morale and Cohesion](https://acoup.blog/2022/07/01/collections-total-generalship-commanding-pre-modern-armies-part-iiic-morale-and-cohesion/)
- Measured: Empire Swordsmen broke at about 50 percent army casualties (1,168 killed, 1,113 left); Bretonnian peasants at about one third. Real pre modern armies broke at or before about 10 percent. COMMENTARY. Source: [ACOUP, Morale and Cohesion](https://acoup.blog/2022/07/01/collections-total-generalship-commanding-pre-modern-armies-part-iiic-morale-and-cohesion/)
- Warhammer: when an army has lost many units every unit wavers and routs regardless of leadership, except Unbreakable ones; a unit can rout three times and shatters on the next break; shattered units cannot rally. Players describe a sudden "mass break" near the end. FAN wiki and player post, SNIPPET (page returned HTTP 402 when opened). Sources: [Total War Warhammer wiki, Break](https://totalwarwarhammer.fandom.com/Break); [Steam discussion, WH3](https://steamcommunity.com/app/1142710/discussions/0/3832045251554048659)
- Legion TD 2: when no target is in acquisition range a unit walks to its destination waypoint, so survivors keep converging on one point; they do not idle or wander. The page gives no anti stall timer. FAN. Source: [Legion TD 2 wiki, Pathing and Targeting](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)

### Inferences
- Three shipped tools against the tail, all cheap in integer code: (1) a loss threshold that ends or collapses the losing side (Total War, about half the army); (2) a per second stacking damage ramp after a fixed time (TFT, 10 percent a second); (3) a shared destination so leftover fighters converge (Legion TD 2 waypoint).
- Kindred Siege already has an overtime rule from the unit combat study (memory says it cut endings to 8 s). The Total War answer is the missing piece: when a side is down to a set fraction, the survivors break or the survivors regroup on one point so the last fight happens in one place, not across the screen.
- Squad level version of the Legion rule: a squad with no enemy squad opposite it walks to the nearest live fight (the centre line), which closes gaps in the line as squads die.

### Gaps
- No exact army losses percentage from Creative Assembly; the 50 percent figure is one commentator's test and varies by difficulty.
- Whether TFT overtime still starts at 30 seconds after the 13.22 rework was not confirmed.
- No source on how 2D side view games (Stick War, Age of War) handle the last survivors.
