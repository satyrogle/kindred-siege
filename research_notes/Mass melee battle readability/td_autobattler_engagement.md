# Tower defense and auto battler engagement rules (20 to 40 units on screen)

Source strength tags used below:
- DEV = developer confirmed (official patch notes, developer interview, developer run wiki)
- WIKI = fan or community wiki with stated mechanics
- COMMENTARY = design analysis or guide by a third party
- SNIPPET = seen only in a search result summary, the page itself was not opened (several wikis blocked the fetch)
- MEMORY = my own recall, no source opened this session. These sit in Gaps only, never in Cited Findings.

Fetch failures to know about: kingdomrushtd.fandom.com (402), medium.com Bad North interview (403), supercheats.com (403), mobalytics.gg (403). Nothing from those pages is quoted except where a search summary surfaced a line, and those are tagged SNIPPET.

## Kingdom Rush (Ironhide): how barracks soldiers and heroes pick and block enemies, rally point, extra enemies, ranged targeting

### Takeaway
Kingdom Rush runs a strict one blocker per enemy rule: a barracks fields 3 soldiers, each soldier holds at most one enemy, spare soldiers pile onto an already blocked enemy but only the blocker takes damage, and any enemy beyond the soldier count walks past. Soldiers stand at a player set rally point inside a fixed radius of the barracks, wait there, charge only when an enemy comes near, and heal only when out of combat.

### Cited Findings
- A level 1 barracks "sends out 3 soldiers who block enemies." COMMENTARY. [Game Developer, Kingdom Rush campaign level design](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- "Each soldier stops only one enemy tops." COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- When soldiers outnumber the enemies, "multiple soldiers will attack the same enemy with only one of them getting hurt." So the enemy has one melee target (its blocker) while being hit by up to 3. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Melee engagement "forces them to stop". The block is the whole point: a blocked enemy stands still and fights. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- The melee lock breaks in four listed cases: the enemies outnumber the soldiers (the extras are not held), the enemy's HP hits 0, the soldier's HP hits 0, or the barracks rally point is moved. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Extra enemies: when a group is larger than the blockers, "the frontliners will not be stopped themselves", meaning unblocked enemies keep walking down the path. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Rally point: "A given Barracks building places its 3 soldiers around a location along the path". The location "can only be set within the Rally Range of a Barracks", described as roughly the average attack range of the other towers. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Soldiers wait at the rally point until enemies draw near, then charge. SNIPPET (search summary of the same article). [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Respawn: dead barracks soldiers respawn, "but it takes 10 seconds that the enemies can take advantage of to slip by." Paladins take 4 more seconds. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Idle healing: "Soldiers do, however, recover HP gradually if they're outside battle for long, but only then." COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Teaching by matched counts: wave 1 of level 1 is 3 goblins against the 3 soldiers of one barracks, so the first fight the player sees is three clean one on one pairs. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Reinforcements spell: 10 second recharge, drops 2 farmers anywhere on the path, each 30 HP, 1 to 2 attack, no armour. Fodder blockers are cheap and frequent. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Scale of a big late wave: one wave in level 8 is 18 Dark Knights plus 12 Shadow Archers (30 enemies). COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- HP gap between fodder and elite: a farmer has 30 HP, the hireable Sasquatch has 2500 HP (about 83 times). COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Barracks soldiers cannot block flying enemies. SNIPPET. [Kingdom Rush wiki, Barbarian Mead Hall](https://kingdomrushtd.fandom.com/wiki/Barbarian_Mead_Hall)
- Upgrades in later games raise rally point range by 20 percent and, in Frontiers, idle healing rate by 20 percent per second. SNIPPET. [Kingdom Rush wiki, Upgrades](https://kingdomrushtd.fandom.com/wiki/Upgrades)
- In Frontiers, soldiers of a disabled barracks keep fighting and blocking. SNIPPET. [Kingdom Rush wiki, Upgrades](https://kingdomrushtd.fandom.com/wiki/Upgrades)
- Upgrading a melee tower immediately respawns its soldiers. COMMENTARY. [gameplay.tips guide](https://gameplay.tips/guides/kingdom-rush-complete-overview-strategy-and-tips.html)
- Ranged tower targeting, the one stated case: Big Bertha's Dragonbreath missile "will always aim for the enemy closest to the exit." COMMENTARY. [gameplay.tips guide](https://gameplay.tips/guides/kingdom-rush-complete-overview-strategy-and-tips.html)
- Heroes fight in the same melee: Gerald Lightseeker buffs allies when 2 or more ground units are nearby and in melee (heal 15 percent of max health, plus 5 to 15 percent armour). Ignus's dash makes him "jump erratically between enemies", which the guide calls unreliable for stalling. So a hero that hops targets is seen as worse at holding a line. COMMENTARY. [gameplay.tips guide](https://gameplay.tips/guides/kingdom-rush-complete-overview-strategy-and-tips.html)
- Ranged enemies should not be allowed to pile up because they wear soldiers down; the advice is to pull soldiers out of their range with the rally point and send them back in. COMMENTARY. [gameplay.tips guide](https://gameplay.tips/guides/kingdom-rush-complete-overview-strategy-and-tips.html)

### Inferences
- The readable unit of a Kingdom Rush melee is the pair. Because an enemy can only be blocked by one soldier and only hurts that soldier, every fight on screen resolves into fixed two body pairs standing still, with any spare soldiers visibly helping one pair. That is a hard cap of 1 defender taking damage per enemy, and at most 3 attackers per enemy from one barracks.
- "Extra enemies walk past" is the anti pile rule seen from the other side. Enemies never queue or mob a blocker. An unblocked enemy has a job (walk the path), so nothing stands idle.
- The rally point gives every soldier a home. Leash radius (rally range) plus "wait until an enemy is near" means soldiers never chase across the screen, and after a fight they walk back to the same three spots. This is the direct answer to stragglers.
- For Kindred Siege: a hero with 3 pawns is nearly a Kingdom Rush barracks. The KR rule set (3 bodies around an anchor, one blocker per enemy, spare bodies assist one pair, walk home when clear) maps straight onto integer deterministic code.

### Gaps
- Not confirmed from a source this session: the exact rally range in pixels, the engage radius around the rally point, and whether a soldier returns to its exact slot. The fan wiki pages that would hold them returned HTTP 402.
- A search summary said "a soldier whose target dies will search for any new targets to engage" but did not pin which page said it. Treat as SNIPPET, page unknown.
- Hero blocking rules (does a hero block exactly one enemy like a soldier) were not found in any opened source. MEMORY: heroes block one enemy at a time like soldiers and return to their flag point when idle. Unverified.
- General ranged tower target rule was not found beyond the Big Bertha case. MEMORY: towers target the enemy furthest along the path within range. Unverified.
- No Ironhide developer talk or postmortem on barracks or readability was found. All KR facts above are third party analysis or wiki, none DEV.

## Legion TD 2, Mechabellum, Teamfight Tactics, Dota Underlords, Super Auto Pets, Despot's Game, Bad North, Clash Royale: target choice, front lines, anti pile rules

### Takeaway
The default everywhere is "attack what is in range, else walk to the closest". The games differ in the tiebreak and in how sticky the target is: Legion TD 2 states its rules most fully (two ranges, missing health tiebreak, a no run around rule, flocking with overlap allowed), while the grid games (TFT, Underlords) get their anti pile rule for free from one unit per cell. No game here was found to use a numeric cap on attackers per target outside Kingdom Rush and Super Auto Pets.

### Cited Findings

Legion TD 2 (AutoAttack Games)
- Every unit has two ranges: acquisition range and attack range. Acquisition range is usually a bit larger, "especially for melee units". Attack range is the number shown in game. WIKI (official wiki on wiki.gg). [Legion TD 2 wiki, Pathing and Targeting](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- Acquisition order: (1) a target inside attack range is attacked at once; (2) nothing in attack range but something in acquisition range, the unit walks to it and may switch to a better target on the way; (3) nothing in either range, the unit walks toward its destination, normally the next waypoint. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- Tiebreak among targets inside attack range, in order: higher missing flat health (flat, not percent, so tanks are not skipped); then closer position, for ranged units only, melee units skip this step; then the tower placed further forward, when a wave or mercenary is attacking a fighter. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- If several targets are in acquisition range and none in attack range, the unit picks the closest. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- "No run around" rule: a unit will not walk around a valid target to reach a preferred one further away. It switches to the valid one in front of it. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- Movement uses a Boids flocking model (steering, alignment, cohesion, goal seeking, obstacle avoidance) and the game "is configured to prioritize smoothness, even if it means having some units walk through each other sometimes." So overlap is allowed on purpose. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- Per unit priority overrides exist: some power mercenaries are targeted later, some units (Great Boar, Red Eyes, units that revive or split on death) are flagged to be targeted quickly. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- The King uses a separate rule based on the target's threat level and the number of hits needed to kill it. No numbers given. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)

Mechabellum (Game River, Dreamhaven wiki)
- Default rule: "Units will generally target or move towards that which is closest." Facing matters "somewhat as well". WIKI (publisher hosted wiki). [Mechabellum wiki, Targeting](https://mbwiki.dreamhaven.com/mechanics/targeting)
- The battle phase cannot be touched once it starts, so all control is in placement. WIKI, SNIPPET for this line. [Mechabellum wiki, Targeting](https://mbwiki.dreamhaven.com/mechanics/targeting)
- Stated spread rules for multi weapon units: Wraith "will always try to target as many units as it has guns in range"; Melting Point with Energy Diffraction "will always try to target 5 different enemies if possible". These are explicit anti overkill rules. WIKI. [Mechabellum wiki, Targeting](https://mbwiki.dreamhaven.com/mechanics/targeting)
- Aerial Specialization treats airborne units as 30 m closer, unless only ground units are within base range. A distance bias is how the game expresses target preference. WIKI. [Mechabellum wiki, Targeting](https://mbwiki.dreamhaven.com/mechanics/targeting)
- At the start of each deployment phase units reset and face the nearest enemy units and structures; players exploit facing to make units pick a further target. COMMENTARY. [gamepretty, Mechabellum how to switch targets](https://gamepretty.com/mechabellum-how-to-switch-targets/)

Teamfight Tactics (Riot)
- A streamer's explanation reported by Kotaku: if a melee unit has no path to its target, it does not pick a second target until the first is killed. Second hand, and the piece is old. SNIPPET. [Kotaku AU](https://www.kotaku.com.au/?p=914205)
- Closest enemy is the working default in player guides: a Set 13 positioning guide says Morgana and Swain target the nearest enemies, so carries are placed further away. COMMENTARY, SNIPPET. [Tacter Set 13 positioning guide](https://www.tacter.com/tft/guides/positioning-guide-set-13-cf0cae49)
- Projectile retarget rule from patch notes: Zoe's missile retargets to the nearest living enemy if its target dies in flight. DEV for that one ability, SNIPPET. [Mobafire, TFT 14.20](https://www.mobafire.com/league-of-legends/news/tft-14-20)

Dota Underlords (Valve)
- Melee units have an attack range of 1 cell. A unit starts a primary attack whenever its mana is not full and an enemy is within its attack range. WIKI, SNIPPET. [Dota Underlords wiki, Attacks](https://dotaunderlords.fandom.com/wiki/Attacks)
- Targeting "appears to use different logic depending on the range of the attacker". The wiki's own wording shows this is observed, not stated by Valve. WIKI, SNIPPET. [Dota Underlords wiki, Attacks](https://dotaunderlords.fandom.com/wiki/Attacks)
- Assassins: with no enemy in attack range at fight start, they leap to the furthest enemy. The 30 August 2019 patch made the left or right choice of the furthest target more random. WIKI, SNIPPET. [Dota Underlords wiki, 30 Aug 2019 patch](https://dotaunderlords.fandom.com/wiki/August_30,_2019_Patch)

Super Auto Pets (Team Wood Games)
- Five team slots. The player's rightmost pet attacks the opponent's leftmost pet, and the two attack each other at the same time. WIKI. [Super Auto Pets wiki, The Basics](https://superautopets.wiki.gg/wiki/The_Basics)
- Start of Battle abilities fire before any attack. A pet at 0 health is removed, the next pet in line moves forward, and this repeats until at least one team is empty. Both empty is a draw. WIKI. [Super Auto Pets wiki, The Basics](https://superautopets.wiki.gg/wiki/The_Basics)

Despot's Game (Konfa Games)
- Only source found is one player's strategy post: the enemy army's behaviour is steered by your front row. One tank in front draws a narrow central attack; a split front of two targetable units spreads enemy attacks (and can send traffic at your hero); a triple front of tough units gives a wider, less narrow attack. Ranged units follow their own target rules, not described. COMMENTARY, SNIPPET. [Medium post](https://medium.com/p/4b597db779ef)

Bad North (Plausible Concept)
- The player only places squads on a grid; "each of the units in that squad decide how/when to attack from there." DEV (developer interview). [Nintendo UK interview, April 2018](https://www.nintendo.com/en-gb/News/2018/April/Interview-Taking-on-hordes-of-invading-Vikings-in-Bad-North-1368315.html)
- Grid placement is a readability choice: "It's much easier to understand and predict the outcome of your positioning if you have a discrete possibility space." DEV. [Nintendo UK interview](https://www.nintendo.com/en-gb/News/2018/April/Interview-Taking-on-hordes-of-invading-Vikings-in-Bad-North-1368315.html)
- A squad dies for good only if its commander dies; ordinary soldiers under him can die and that is fine long term. DEV. [Nintendo UK interview](https://www.nintendo.com/en-gb/News/2018/April/Interview-Taking-on-hordes-of-invading-Vikings-in-Bad-North-1368315.html)
- Stålberg wanted the ebb and flow of a melee, with units tossed around and having to keep re-evaluating their formation. DEV, SNIPPET. [80.lv interview](https://80.lv/articles/bad-north-cure-minimalistic-rts-with-vikings)
- The game starts with two heroes leading two squads of about eight soldiers each. COMMENTARY, SNIPPET. [PC Gamer](https://pcgamer.com/bad-north-is-easy-to-pick-up-but-its-a-fiendish-strategy-game)

Clash Royale (Supercell)
- Sight range is a real per card stat that Supercell balances in patch notes, in tiles: example, Hero Tombstone sight range 5.5 to 7 tiles (+27 percent). DEV, SNIPPET. [Supercell, final August balance changes](https://supercell.com/en/games/clashroyale/blog/news/final-august-balance-changes-826/)
- Reported changes: Battle Ram sight range 5.5 to 6.5 tiles, Golem 7 to 7.5 tiles. COMMENTARY, SNIPPET. [allthings.how balance summary](https://allthings.how/clash-royale-balance-changes-every-nerf-buff-and-rework/)
- The fan wiki says aggro range varies per troop, is not shown in the card stats, and once engaged a troop "will automatically follow and attack that target as long as possible". So targets are sticky. WIKI, SNIPPET. [Clash Royale wiki, battle basics](https://clashroyale.fandom.com/zh/wiki/%E5%AF%B9%E6%88%98%E5%9F%BA%E7%A1%80)
- Player report: when its target dies a troop picks the closest target; a unit dropped after it has locked on does not pull it off. Unofficial. SNIPPET. [Reddit mirror](https://lr.sudovanilla.org/r/ClashRoyale/comments/vn1pf9/whats_the_most_forgetful_thing_about_a_card)
- A third party simulator models building targeting troops as always walking to the nearest building or tower, and calls a building's sight range its "pull radius". COMMENTARY, SNIPPET. [TrophyCoach arena simulator](https://trophycoach.com/tools/arena-simulator)

### Inferences
- Three families of anti pile rule show up. (a) Hard pairing: Kingdom Rush (one blocker per enemy) and Super Auto Pets (only the two front pets fight). (b) Space limits: TFT and Underlords put one unit per cell with melee range 1, so the number of melee attackers on a target is capped by its free neighbour cells (6 on a hex grid, fewer at an edge or beside allies). This is my reading of the grid, not a stated rule. (c) Soft rules: Legion TD 2's "no run around" plus "melee ignore distance tiebreak, hit the most hurt" makes a melee unit fight whatever is in front of it, so the line forms where the two fronts meet; Mechabellum spreads multi gun units across different targets.
- Sticky targets are the norm. TFT (second hand), Clash Royale (wiki) and Kingdom Rush all hold a target until it dies or becomes unreachable. Only Legion TD 2 states that a walking unit may switch on the way in. No retarget timer (re-evaluate every N seconds) was found stated for any of these games.
- The Legion TD 2 two range model is the cleanest fit for a free combat sim: attack range decides who can hit, a larger acquisition range decides who to walk to, and a third fallback (walk to waypoint) covers "nothing in range".
- Legion TD 2's missing flat health tiebreak means units inside one range band focus the same hurt target, which shortens fights and makes kills come one after another instead of all at once. That is a readability gain (deaths are serial) bought with some overkill.
- Front lines come from placement, not from AI, in every game here: rows on a grid (TFT, Underlords, Despot's Game), deployment zones (Mechabellum), lanes (Legion TD 2). The fight AI only ever says "closest".

### Gaps
- No numeric acquisition or attack range values, and no retarget interval, were found for Legion TD 2. The wiki gives rules only.
- TFT: no Riot written rule set for basic attack target choice or melee pathing was found. MEMORY, unverified: units target the closest enemy at combat start, hold that target until it dies or leaves range, and melee units path to a free adjacent hex. Riot developer posts on this exist but were not located this session.
- Underlords: the wiki's targeting section was cut off in the snippet and the fandom page could not be fetched. No statement on mid fight retargeting found.
- Mechabellum: the wiki does not cover when a unit drops a target, melee unit behaviour (Fangs, Crawlers, Rhinos), or overkill for single weapon units.
- Despot's Game: no mechanics reference found at all. One player's post only.
- Bad North: the Medium interview where Richard Meredith explains unit behaviours returned HTTP 403. The detail of how soldiers pick opponents and re-form is in there and was not read.
- Clash Royale: no official statement on collision or how swarm units spread around a target was found. A claim that a tank's mass pushes a Miner off its target came from a low quality page and is left out.

## How do these games stop a fight ending in a tail of lone units standing apart? What do units with no enemy in reach do?

### Takeaway
Every game gives an idle unit a standing job so it never just stands: walk to the next waypoint (Legion TD 2), walk to the closest enemy anywhere (Mechabellum), walk home to the rally point and heal (Kingdom Rush), or step forward into the empty front slot (Super Auto Pets). TFT also forces an ending with an overtime buff that ramps damage every second.

### Cited Findings
- Legion TD 2: with no target in attack or acquisition range, a unit moves toward its destination, usually the next waypoint. Idle is not a state. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)
- Mechabellum: units "target or move towards that which is closest", with no range limit stated on the move. WIKI. [Mechabellum wiki](https://mbwiki.dreamhaven.com/mechanics/targeting)
- Kingdom Rush: soldiers stand around the rally point and only charge when an enemy comes near; out of battle they slowly recover HP. Unblocked enemies keep walking the path. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Super Auto Pets: when a front pet faints the next pet in line moves forward into its place. There is never a gap between the two teams. WIKI. [Super Auto Pets wiki](https://superautopets.wiki.gg/wiki/The_Basics)
- TFT overtime, original form (patch 9.16, as reported in a search summary): overtime starts 30 seconds into a round and lasts 15 seconds, giving 300 percent attack speed, 200 percent ability damage, 66 percent shorter crowd control and 66 percent healing reduction. Riot's stated aim was fewer draws. SNIPPET, the exact page was not pinned; likely [Millenium](https://us.millenium.gg/news/3720.html?page=3). Treat the numbers as second hand.
- TFT overtime, patch 13.22 form: a stacking buff, each second adds 10 percent damage and attack speed and cuts healing, shielding and crowd control duration by 10 percent, capped at 70 percent. DEV. [Riot, TFT patch 13.22 notes](https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/teamfight-tactics-patch-13-22-notes/)
- One fan site says Set 9 moved the start of overtime in player combat from 30 seconds to 20 seconds. Single source, unverified. SNIPPET. [Millenium](https://us.millenium.gg/news/3720.html?page=3)
- TFT failure case worth knowing: a melee unit with no path to its target reportedly stands and waits, not picking a new one until the first dies. This is exactly the lone idle unit problem, in a shipped game. SNIPPET, second hand. [Kotaku AU](https://www.kotaku.com.au/?p=914205)
- Legion TD 2's "no run around" rule also prevents the opposite failure, a unit jogging around the melee for a far target. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)

### Inferences
- The shared pattern is a fallback chain that never ends in "do nothing": in range, attack; in acquisition range, close in; otherwise a global goal (waypoint, nearest enemy on the whole field, or home point). For a fixed one screen fight the global goal can simply be "nearest living enemy anywhere", which is Mechabellum's rule.
- The tail of a fight is handled two ways: make survivors converge (global nearest target) and make the last seconds faster (TFT overtime ramp of 10 percent per second). Kindred Siege's own overtime rule (unit combat study v9, endings cut to 8 s) is the same lever as TFT's.
- Kingdom Rush solves stragglers on the defending side with a home point and on the attacking side with the path. Neither side ever has to search.
- A sticky target with no reachability check produces the idle unit (the TFT report). A deterministic sim should drop a target that has been unreachable for N ticks.

### Gaps
- No source states what TFT or Underlords units do in the frames between a target dying and the next being picked, or any re-acquire delay.
- No source found on Despot's Game, Bad North or Clash Royale idle behaviour. MEMORY, unverified: Clash Royale troops with no target in sight range walk down their lane toward the nearest enemy tower.
- No developer statement was found, for any of these games, that names "lone stragglers at the end of a fight" as a problem they designed against. The TFT draw reduction aim is the closest.

## How long does a typical fight or wave engagement last, and how fast do fodder units die compared with heroes?

### Takeaway
Hard numbers are thin. The only sourced fight clock is TFT's: a round runs about 30 seconds before overtime (one source says 20 in later sets) and overtime ends it within seconds. Kingdom Rush gives a fodder to elite HP gap of about 83 times (30 HP farmer against a 2500 HP Sasquatch) and a 10 second soldier respawn.

### Cited Findings
- TFT: overtime began 30 seconds into a round and lasted 15 seconds in its first form, so a round was capped near 45 seconds. SNIPPET, second hand. [Millenium](https://us.millenium.gg/news/3720.html?page=3)
- TFT patch 13.22: the overtime buff stacks 10 percent per second up to 70 percent, that is 7 seconds to full ramp. DEV. [Riot patch 13.22 notes](https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/teamfight-tactics-patch-13-22-notes/)
- Kingdom Rush: Reinforcement farmers have 30 HP and 1 to 2 attack and can be recast every 10 seconds, so fodder is replaced on a 10 second beat. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Kingdom Rush: barracks soldiers respawn 10 seconds after death; Paladins 14 seconds. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Kingdom Rush: the hireable Sasquatch has 2500 HP; some special allies (elves, the level 6 Paladins) do not respawn at all, which marks them as the units that matter. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Bad North: commander death removes the squad and its upgrades for good, soldier deaths do not. Fodder loss is cheap, leader loss is permanent. DEV. [Nintendo UK interview](https://www.nintendo.com/en-gb/News/2018/April/Interview-Taking-on-hordes-of-invading-Vikings-in-Bad-North-1368315.html)
- Super Auto Pets: a battle has no clock, it runs until one side has no pets; with 5 slots a side that bounds it at a small number of paired exchanges. WIKI. [Super Auto Pets wiki](https://superautopets.wiki.gg/wiki/The_Basics)

### Inferences
- Auto battlers with around 10 to 20 units a side aim for a fight of roughly half a minute and add a hard closer. Kindred Siege's 8 second overtime endings sit in the same range as TFT's 7 second ramp.
- Two tier life is common: fodder that dies fast and comes back or does not matter (KR farmers and soldiers, Bad North soldiers) and a leader whose death is the real event (KR hero or special ally, Bad North commander). Kindred Siege's "hero cannot be hurt until his 3 pawns die" is a stricter form of the same idea, and it guarantees the order of deaths, which helps the eye.
- Staggered death is a design tool: KR's 10 second respawn and TFT's per second ramp both put deaths on a rhythm instead of all at once.

### Gaps
- No sourced figure for the length of a Legion TD 2 wave, a Mechabellum round, an Underlords round, a Despot's Game room or a Clash Royale push. MEMORY, unverified: Clash Royale matches are 3 minutes plus overtime; Mechabellum battle rounds run on the order of a minute or more with a timer that ends the round.
- No sourced time to kill for fodder against heroes in any of these games (for example seconds for a KR soldier to die to a goblin). Would need wiki stat tables (blocked) or frame counting from video.
- No sourced HP for a standard KR barracks soldier or hero this session.

## Readability when both sides use similar looking units (team colour, facing, formation side)

### Takeaway
I found almost nothing sourced on team colour or mirrored units. What is sourced: Bad North's team treats readability as the core art value and uses sound as a second channel; Mechabellum and Super Auto Pets tie facing and side to the rules (units face the nearest enemy; one team always attacks from the left); and grid placement itself is named by Bad North's developers as a readability device.

### Cited Findings
- Bad North: the art's core value is readability, with the simulation "hidden away from the player"; "everything that happens in the combat needs to be visible and understandable"; "Despite having quite abstract characters, everything that is happening is shown clearly." DEV. [Nintendo UK interview](https://www.nintendo.com/en-gb/News/2018/April/Interview-Taking-on-hordes-of-invading-Vikings-in-Bad-North-1368315.html)
- Bad North: "We don't present you with explicit rules and stats." The fight has to explain itself by what is drawn. DEV. [Nintendo UK interview](https://www.nintendo.com/en-gb/News/2018/April/Interview-Taking-on-hordes-of-invading-Vikings-in-Bad-North-1368315.html)
- Bad North, sound as a readability channel: "you should be able to close your eyes and still understand what is going on in the game"; "you can see and hear when arrows strike a shield, or when two soldiers clash swords." DEV. [Nintendo UK interview](https://www.nintendo.com/en-gb/News/2018/April/Interview-Taking-on-hordes-of-invading-Vikings-in-Bad-North-1368315.html); same quote in [Gaming Audio News](https://gamingaudionews.com/2018/04/26/bad-norths-developers-talk-about-inspiration-behind-audio-and-gameplay/)
- Mechabellum: units reset to face the nearest enemy at the start of each deployment phase, and facing feeds target choice. Facing is information the viewer can trust. COMMENTARY. [gamepretty](https://gamepretty.com/mechabellum-how-to-switch-targets/)
- Super Auto Pets: sides are fixed. Your team is on the left and its rightmost pet fights; the opponent is on the right and its leftmost pet fights. The same species on both sides is told apart purely by side and facing. WIKI. [Super Auto Pets wiki](https://superautopets.wiki.gg/wiki/The_Basics)
- Kingdom Rush: the first fight is staged as 3 soldiers against 3 goblins so the player sees three separate pairs before any crowd. COMMENTARY. [Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Legion TD 2 chose smooth movement over strict collision, accepting units walking through each other. Overlap is a known cost of a calm looking crowd. WIKI. [Legion TD 2 wiki](https://legiontd2.wiki.gg/wiki/Pathing_%26_Targeting)

### Inferences
- Fixed sides plus enforced facing is the cheapest team identifier and the only one with a source here (Super Auto Pets, Mechabellum). In Kindred Siege's SE/SW battle facings, a unit that always faces its target and never turns its back keeps side legible even with shared sprites.
- Bad North's rule (if the sim is hidden, every event must be drawn and heard) is the right bar for a watched, not controlled, fight: each blow needs a visible and audible contact, which matches the project's "X touches Y, reaction Z" rule.
- Pairing is itself a readability tool. KR's first wave shows that 3 against 3 as three duels reads at a glance; the same six bodies in one knot would not.
- Legion TD 2's overlap trade off is a warning for pixel art: overlapping sprites of the same class blur into one shape, so a pixel game likely wants the opposite choice (strict spacing, a little stutter).

### Gaps
- No source found on team colour treatment (tint, outline, banner, health bar colour) for mirror matches in TFT, Underlords, Mechabellum, Legion TD 2 or Clash Royale. MEMORY, unverified: Clash Royale uses blue for the player and red for the opponent on troop level badges and health bars with the player always at the bottom; TFT and Underlords use health bar colour and board side.
- No developer talk on unit silhouette or crowd readability was found for Ironhide, Riot's TFT team, Valve or Game River in this session. GDC Vault was not searched directly.
- The Bad North Medium interview (blocked) and Richard Meredith's Game Developer game feel piece (found but not opened) likely hold more on per soldier behaviour and readability.
