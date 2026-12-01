# Heroes and minions: how the structure reads in a fight

Source strength tags used on every finding:
- [DEV] developer confirmed (official patch notes, developer interview)
- [WIKI] fan wiki or community maintained wiki, page read in full
- [GUIDE] commentary, coaching or strategy guide, page read in full
- [SNIPPET] search result summary only, page not opened (several wikis returned 403 or 402 to the fetch tool)
- [FORUM] player forum post

Pages that could not be opened: Liquipedia Dota 2 (403), Heroes of the Storm Fandom wiki (402), diablowiki.net (403). Facts from those sites are snippet strength only.

## 1. MOBA lane minions: target priority, hero aggro, wave equilibrium, wave fight length

### Takeaway
Lane minions run on a short ordered priority list that puts "defend my hero" above "hit the nearest thing", they only ever switch up the list, never sideways, and they look for targets in a small radius (about 500 units). The line where waves meet moves because of small head count differences, and an even fight is short lived and tips into a push.

### Cited Findings

League of Legends
- Minion target priority, highest first: (1) enemy champion attacking an allied champion, (2) enemy minion attacking an allied champion, (3) enemy minion attacking an allied minion, (4) enemy turret attacking an allied minion, (5) closest enemy minion, (6) closest enemy champion. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- A minion only switches to a target of higher priority, never to one of equal priority. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- "Call for Help" fires when a champion damages an enemy champion with a basic attack or most unit targeted abilities. If several champions qualify, the closest is picked. Minions already hitting a turret ignore it (except the first wave). [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- Acquisition range: targets must generally be within 500 units of the minion. An allied champion under attack can trigger Call for Help from up to 1000 units. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- Minions re-evaluate their target between attack windups "every few seconds". The page gives no exact interval. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- Waves spawn every 30 s from 0:30, every 25 s from 14:00, every 20 s from 30:00. Minions inside a wave spawn 0.792 s apart, so a wave arrives as a file, not a clump. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- Wave make up: 3 melee in front, 3 casters behind, a siege minion in some waves (first at 1:30, then every third wave, more often later), super minions when an inhibitor is down. Melee spawn before casters, which builds the front line and back line for free. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- Minions deal 60 percent damage to champions and structures, and bonus damage to other minions. Fodder is tuned to kill fodder, not heroes. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- Wave states: with equal minion strength the waves fight to a near random result that usually ends in a push, and the even state is brief. A freeze is held by a small head count edge near your tower. A slow push builds over two to three wave cycles. Keeping a push going without upkeep needs an edge of about three minions. [SNIPPET, coaching blogs] — [loltheory wave management](https://blog.loltheory.gg/wave-management-league-of-legends/), [Dignitas, Mastering Wave Control](https://dignitas.gg/articles/mastering-wave-control-in-league-of-legends)

Dota 2
- Creep aggro on a hero is triggered by issuing an attack order on an enemy hero while within 500 units of the enemy creeps and visible to them. The attack does not need to land. [GUIDE] — [Hotspawn creep aggro guide](https://www.hotspawn.com/dota2/guide/how-does-creep-aggro-work-in-dota-2-creep-aggro-guide)
- The creeps chase the hero for 2.3 s, then reset and attack the closest unit they see. The aggro has a 3 s cooldown. [GUIDE] — [Hotspawn creep aggro guide](https://www.hotspawn.com/dota2/guide/how-does-creep-aggro-work-in-dota-2-creep-aggro-guide)
- The Liquipedia changelog records the aggro duration cut from 2.5 to 2.3 s and the cooldown raised from 2.5 to 3 s. [SNIPPET] — [Liquipedia, Lane Creeps changelog](https://liquipedia.net/dota2/Lane_Creeps/Changelogs)
- A hero more than 750 units away drops out of the creeps' sight and they reset. [GUIDE] — [Hotspawn creep aggro guide](https://www.hotspawn.com/dota2/guide/how-does-creep-aggro-work-in-dota-2-creep-aggro-guide)
- Sources disagree on acquisition range: one says 500 for all creeps, another says 500 melee, 600 ranged, 800 siege; the changelog says ranged creep range was cut from 800 to 600. Current patch values not confirmed. [SNIPPET] — [Liquipedia, Lane Creeps changelog](https://liquipedia.net/dota2/Lane_Creeps/Changelogs), [Hotspawn, guide to creeps](https://www.hotspawn.com/dota2/news/the-ultimate-guide-to-creeps-in-dota-2)
- Equilibrium: the ideal resting point is just in front of your own tower, and players drag the wave back with repeated aggro pulls. Right clicking an allied creep does not force enemy creeps onto it. [GUIDE] — [Hotspawn creep aggro guide](https://www.hotspawn.com/dota2/guide/how-does-creep-aggro-work-in-dota-2-creep-aggro-guide)

Heroes of the Storm
- Waves spawn about every 30 s (30.125 s on three lane maps, 30.1875 s on two lane maps per one source); a later Blizzard patch note sets spawns exactly at :00 and :30. [SNIPPET; patch note is DEV but not opened] — [Blizzard patch notes, 30 Sep 2025](https://news.blizzard.com/en-us/article/24229032/heroes-of-the-storm-live-patch-notes-september-30-2025)
- A wave has three melee minions and one leader (wizard) minion, the weakest unit, which drops a regen globe when killed. Catapults join every third wave after a fort falls and every wave after a keep falls. [SNIPPET] — [Team Liquid, 2018 gameplay update](https://tl.net/forum/heroes/529088-mots-2018-gameplay-update-battlegrounds), [Blizzard Watch, laning changes](https://blizzardwatch.com/2017/12/06/heroes-storm-previews-upcoming-laning-changes/)

### Inferences
- The shared MOBA pattern is a tiny ordered list, re-checked on a slow clock, with a one way switch rule. That is cheap, deterministic and integer friendly, and it stops target flicker.
- "Who is hurting my hero" outranks "who is closest" in League. That is the rule that makes minions look loyal instead of mindless.
- Fodder is tuned to trade evenly with fodder and to scratch heroes (60 percent in League). Two fodder groups meeting therefore make a stable knot in one place, and the knot's position is the readable score.
- Staggered spawn (0.792 s apart, melee first) gives a front and back row without any formation code.
- For Kindred Siege: three pawns per hero is exactly a League melee row. A fixed list such as "pawn hitting my hero's pawns, then nearest enemy pawn of my class match, then nearest pawn, then hero if unshielded" would copy the shipped pattern.

### Gaps
- No source found for how long a single wave on wave fight lasts in seconds in any of the three games. Spawn interval (30 s) is the only hard clock found; guides only say even fights are brief.
- Dota 2's full lane creep attack priority list was not retrieved (Liquipedia blocked). Unverified from memory: creeps simply take the nearest valid target in acquisition range and only hero attack orders override it.
- No source found for Heroes of the Storm minion targeting or hero aggro rules.
- League's exact re-evaluation interval is not stated on the wiki.

## 2. Warcraft 3 and similar RTS: hero plus army fights, creep camp aggro and leash

### Takeaway
A Warcraft 3 creep camp acts as one body with a home spot: it wakes together, chases to a leash limit, then walks home. Its target picks lean toward injured units, summons and whoever just hit it. In army fights the hero is the valuable piece the player pulls back, while cheap units hold a melee row in front of ranged units.

### Cited Findings
- A creep camp behaves as a single unit: it attacks and returns together. [SNIPPET, fan wiki] — [Warcraft Wiki, Creep](https://warcraft.wiki.gg/wiki/Creep)
- Camps are either aggressive (seek out nearby units and buildings; gold mine guards are this type) or passive (safe to build near). [GUIDE] — [warcraft3.info, Interacting With Creeps](https://warcraft3.info/articles/176)
- Pulling a unit near the camp makes the whole camp follow until it hits its maximum aggro range, then it goes home. A golem attacked while walking home does not cast its ability. [GUIDE] — [warcraft3.info, Interacting With Creeps](https://warcraft3.info/articles/176)
- Default return timer is cited as 5 s; leash distance, return distance and return time are editable "Guard" gameplay constants. [SNIPPET, modder forum] — [Hive Workshop, prevent creeps running back](https://www.hiveworkshop.com/threads/prevent-creeps-to-run-back-to-start-loc.256165), [Hive Workshop, strange behavior](https://www.hiveworkshop.com/threads/strange-behavior.263631/)
- Default camp acquisition range is commonly cited as 200; gold mine creeps reportedly 500 to 600. [SNIPPET, forum] — [Hive Workshop, creeps notify attack range](https://www.hiveworkshop.com/threads/creeps-notify-attack-range-rep.178245)
- Creeps attack units they see as threats. A unit that stops attacking the creeps and attacks something else stops being a threat, and the creeps switch off it. [GUIDE] — [warcraft3.info, Interacting With Creeps](https://warcraft3.info/articles/176)
- Level 7 and higher creeps tend to attack injured units in range over healthy ones. Creeps tend to attack summoned units that have attacks, so summons soak damage. Golems prioritise heroes that attack them. [GUIDE] — [warcraft3.info, Interacting With Creeps](https://warcraft3.info/articles/176)
- Creeps will not attack an ensnared unit unless it attacks first. [GUIDE] — [warcraft3.info, Interacting With Creeps](https://warcraft3.info/articles/176)
- Army shape: melee units stand in a row at the front against the other melee, ranged units stay behind and focus one target. [SNIPPET, strategy guide] — [StrategyWiki, Warcraft III gameplay](https://StrategyWiki.org/wiki/Warcraft_III:_Reign_of_Chaos/Gameplay)
- Hero play in army fights: aim at the enemy hero and finish it but do not chase at all costs, switch to supporting units when needed; pull your own hero out when he is focused; losing ordinary units is far better than losing the hero. [SNIPPET, mirrored Blizzard classic guide pages] — [Hive mirror, hero control](https://classic.hiveworkshop.com/war3/basics/herocontrol.shtml), [Hive mirror, heroes](https://classic.hiveworkshop.com/war3/basics/heroes.shtml)
- Hero killing: surround the enemy hero with units so it cannot escape, then focus fire. [SNIPPET] — [Hive mirror, hero killers](https://classic.hiveworkshop.com/war3/basics/herokillers.shtml)

### Inferences
- Warcraft 3 has no protection rule on heroes. The protection is physical: bodies in the way plus the player's choice to retreat. A hard "cannot be targeted until pawns die" rule is the automatic version of that, and it needs the bodies visibly in the way to read as fair.
- "Camp acts as one unit with a home spot and a leash" is a good model for a squad of hero plus three pawns: one anchor point, one shared wake up, one shared target switch.
- Threat by "who is attacking me" plus "drop threat when he stops" is a second shipped answer to target choice, alongside the MOBA priority list.

### Gaps
- No official Blizzard number found for leash distance, return time or acquisition range. All figures are forum strength.
- Nothing found on aura placement or what heroes do moment to moment beyond the old guide advice. No developer talk on Warcraft 3 hero and army readability was found.
- No Game AI Pro chapter or GDC talk on this was located in the time available.

## 3. Leaders invulnerable or shielded until minions die

### Takeaway
The shipped pattern is common and players accept it when three things hold: the immunity is clearly visible, the thing to kill instead is obvious, and the protected unit is doing something worth watching while immune. Players turn on it when the immune unit keeps dealing damage with no clear cue, when the open window is too short, or when the shield is just extra health.

### Cited Findings
- Hades: the Voidstone is a blue floating gem in Asphodel that shields nearby enemies, making them immune to damage until the Voidstone is killed. Guides tell the player to kill it first. It is usually paired with high damage enemies. [SNIPPET, guides] — [Gamepressure, Hades Asphodel](https://www.gamepressure.com/hades/asphodel/zfebb6), [FandomSpot, hardest enemies](https://www.fandomspot.com/hades-hardest-enemies/)
- Hades II armoured enemies are outlined in yellow, carry an extra yellow health bar, and ignore stun and knockback until that bar is gone. [SNIPPET] — [Hades Wiki, gameplay mechanics Hades II](https://hades.fandom.com/wiki/Gameplay_mechanics/Hades_II)
- World of Warcraft, Lady Vashj: in phase 2 (70 to 50 percent health) she is shielded and cannot be damaged; four beams from four shield generators hit her. Players switch off each generator with a Tainted Core looted from a Tainted Elemental. Meanwhile weak Enchanted Elementals walk in from the room edge toward her and give her a stacking damage buff if they arrive. Shutting all four generators drops the shield and starts the damage phase. [SNIPPET, wiki and guides] — [Warcraft Wiki, Lady Vashj tactics](https://warcraft.wiki.gg/wiki/Lady_Vashj_(tactics)), [Warcraft Tavern, Lady Vashj](https://www.warcrafttavern.com/tbc/guides/lady-vashj/)
- Diablo III, Invulnerable Minions: a boss only modifier that put a permanent, unbreakable shield on all of the boss's minions. It was removed in patch 1.0.4 (August 2012). [SNIPPET, fan wiki] — [DiabloWiki, Invulnerable Minions](https://www.diablowiki.net/Invulnerable_Minion)
- Diablo III, Shielding: the replacement. A shield bubble appears around the champion, boss or minion for a few seconds, every few seconds. [SNIPPET, fan wiki] — [DiabloWiki, Shielding](https://diablowiki.net/Shielding)
- Destiny 2, Ghosts of the Deep: Bungie design lead Brian Frank defended boss immunity shields because "those combatants have custom behavior when the shield is active", so removing the shield would hide that behaviour. Players complained the shields ate heavy ammo. Bungie carried the lesson into Warlord's Ruin (damage possible in one phase, all four totems can be lit at once), which Frank called a more successful format. [DEV, interview] — [Shacknews interview](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields)
- Critic view of the same shields: they read as padding on the boss health bar, not added mechanics, because no special mechanic disables them. [SNIPPET, commentary] — [Windows Central](https://windowscentral.com/gaming/heres-why-destiny-2s-ghosts-of-the-deep-dungeon-bosses-have-so-much-shield-health)
- Destiny 2, Garden of Salvation: some Vex carry white immunity shields that only a tether mechanic breaks. [SNIPPET] — [Shacknews raid guide](https://shacknews.com/article/114369/garden-of-salvation-raid-guide-destiny-2)
- Player complaints about immunity phases in The Elder Scrolls Online: some bosses deal damage while immune, some give no reliable visual cue that they are immune, and the open window can be as short as about 3 seconds. [FORUM] — [ESO forum, Enough with boss immunity phases](https://forums.elderscrollsonline.com/en/discussion/660687/enough-with-boss-immunity-phases/p2)
- Last Epoch players note that strong builds burn boss health to the immune phase and never see the mechanics, which is one reason designers gate with shields. [FORUM] — [Last Epoch forum, shields of the bosses](https://forum.lastepoch.com/t/the-shields-of-the-bosses/73463)

### Inferences
- Three visual languages are in use: a bubble on the protected unit (Diablo, Destiny), a line from protector to protected (Vashj's four beams, Destiny tethers), and a second bar or coloured outline (Hades II yellow armour). The line version carries the most information on a crowded screen because it also points at what to kill.
- Diablo's history is the clearest warning: a permanent, unbreakable shield was cut within months and replaced by a short timed one. Immunity has to have a visible way off.
- In every example the attackers are steered off the leader and onto the source. Vashj's raid ignores her and works the generators. Hades guides say kill the Voidstone first. So "attackers ignore the leader while it is shielded" is the shipped norm, not "stand near and wait".
- Break moment: Vashj's break is a phase change (shield off, damage phase starts). Hades II drops the yellow bar and the enemy can be stunned and knocked back again, so the break is a change in how the unit reacts to hits, not only a graphic.
- For Kindred Siege, three pawns map neatly to a countable shield: three pips, links or shield segments on the hero, one lost per pawn death, so the watcher can read "two left" at a glance. This is an inference; no source showed a count of exactly this kind.

### Gaps
- No developer source found that describes the exact break animation or sound for any of these (Voidstone beam, Vashj shield drop). Whether the Hades Voidstone draws a visible beam to each shielded enemy was not confirmed by any page read.
- No source found for an auto battler where a unit is untargetable until its escorts die. Unverified from memory, not cited: card games use Taunt (Hearthstone) and "Guard" (Darkest Dungeon) for the same idea, with a shield icon or border on the guard.
- Why Blizzard removed Invulnerable Minions (their own words) was not retrieved; the wiki page was blocked.
- What happened to the invulnerable minions when the Diablo III boss died was not retrieved.

## 4. What the hero does while protected

### Takeaway
The examples that read well keep the protected leader visibly busy and dangerous in a different way from the minions: Vashj is fed by walkers, Bungie's shielded bosses run custom behaviour, Warcraft 3 heroes cast and aim at the enemy hero from behind the row. The examples players hate are leaders who hit just as hard while immune with no cue.

### Cited Findings
- Bungie's stated reason for boss shields is that the boss has custom behaviour while shielded, which players would never see otherwise. [DEV] — [Shacknews interview](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields)
- Lady Vashj while shielded: adds stream toward her and buff her damage if they reach her, so her threat grows the longer the shield stays up. [SNIPPET] — [Warcraft Tavern, Lady Vashj](https://www.warcrafttavern.com/tbc/guides/lady-vashj/)
- Hades Voidstone: the protector itself is a support body paired with high damage enemies; the shielded ones keep fighting at full strength. [SNIPPET] — [FandomSpot, hardest enemies](https://www.fandomspot.com/hades-hardest-enemies/)
- ESO players' complaint is exactly the leader fighting at full strength while immune with weak signalling. [FORUM] — [ESO forum](https://forums.elderscrollsonline.com/en/discussion/660687/enough-with-boss-immunity-phases/p2)
- Warcraft 3 guide advice: ranged units and casters sit behind the melee row; the hero aims at the enemy hero but breaks off rather than chase, and retreats when focused. [SNIPPET] — [StrategyWiki, Warcraft III gameplay](https://StrategyWiki.org/wiki/Warcraft_III:_Reign_of_Chaos/Gameplay), [Hive mirror, hero control](https://classic.hiveworkshop.com/war3/basics/herocontrol.shtml)
- In League, minions rank "enemy attacking my champion" at the top of their list, so the hero is the thing the minions rally around. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))

### Inferences
- Two workable roles for a shielded hero come out of the sources: (a) the engine, standing behind and making the minions stronger or being made stronger by them (Vashj), or (b) the commander with a separate, slower, telegraphed move set (Bungie's custom shielded behaviour). Both make the shield time a build up, not dead time.
- A hero who simply swings at pawns at full strength while immune is the pattern players report as unfair. If the Kindred Siege hero fights while shielded, the shipped lesson is that his output should be lower, slower or clearly different until the shield drops, and the shield should be obvious.
- Since Kindred Siege squads fight class on class, the four heroes could each show their class role during the shielded phase (Warden bracing in front of pawns, Marksman firing over them, Hexer buffing). That is an inference from the Warcraft 3 row layout, not a sourced rule.

### Gaps
- No source found that compares "leader fights from behind" against "leader holds back" in a watched, uncontrolled battle. All examples are player controlled games.
- No shipped auto battler example of leader behaviour under escort protection was found.

## 5. Avoiding a long dull tail after the fodder dies

### Takeaway
Shipped auto battlers do not let the tail run at normal speed. They put a clock on the fight and then ramp lethality every second: more damage, more attack speed, less healing, less crowd control, or direct rising damage to both sides.

### Cited Findings
- Teamfight Tactics patch 13.22: overtime grants a buff that stacks every second: 10 percent more damage, 10 percent more attack speed, 10 percent less healing and shielding received (capped at 70 percent), 10 percent less crowd control duration (capped at 70 percent). It replaced an older version that gave bonus attack damage and ability power. [DEV, patch notes; read via snippet] — [TFT patch 13.22 notes](https://teamfighttactics.leagueoflegends.com/en-us/news/game-updates/teamfight-tactics-patch-13-22-notes/)
- Backpack Battles: Fatigue exists so battles cannot run forever. It starts at 17 seconds into the battle, then hits every second, with rising damage: 1, then 2, then 3 and so on. [SNIPPET, fan wiki] — [Backpack Battles Wiki, Fatigue](https://backpackbattles.wiki.gg/wiki/Fatigue_(demo))
- Bungie's Warlord's Ruin change points the same way for boss fights: allow all the damage in one phase and let all four totems be lit at once, so skilled play shortens the fight. [DEV] — [Shacknews interview](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields)
- MOBA lanes never empty out: the next wave arrives every 20 to 30 s, so heroes are never alone on the field for long. [WIKI] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends))
- League minions' bonus damage against other minions (a share of the target's current health) and Dota's reset to nearest target keep fodder fights resolving instead of stalling. [WIKI, GUIDE] — [League of Legends Wiki, Minion](https://wiki.leagueoflegends.com/en-us/Minion_(League_of_Legends)), [Hotspawn creep aggro guide](https://www.hotspawn.com/dota2/guide/how-does-creep-aggro-work-in-dota-2-creep-aggro-guide)

### Inferences
- The tail gets dull for two separate reasons: walking (heroes far apart on an empty field) and grinding (two tanky heroes trading slowly). Overtime ramps fix the grind. They do not fix the walk.
- Fixes for the walk that follow from the sources: keep the fight in one knot so the heroes are already close when pawns die (MOBA equilibrium line; Warcraft 3 camp anchored to a home spot), and make the shield break itself an event that closes distance or deals a burst (a phase change like Vashj's, not a quiet state flip).
- A per second stacking ramp is integer and deterministic friendly: TFT's is a flat step per second with caps, Backpack Battles' is a plain rising counter. Kindred Siege already has an overtime rule (per project notes), so the open question is only whether it should start at "last pawn dead" instead of at a clock time. That is a design inference, not sourced.
- The cheapest tail shortener in the sources is tuning: fodder that kills fodder fast but barely scratches heroes (League's 60 percent) makes a long hero tail; a hero who is fragile once exposed makes a short one. Diablo's short timed shield and Bungie's one phase kill both moved toward shorter exposure to waiting.

### Gaps
- No round time limit or overtime rule was found for Auto Chess or Dota Underlords.
- TFT's base round length before overtime was not confirmed by any page read (the 30 second figure is unverified).
- No developer talk was found on spectator pacing of the end of an autonomous battle. The closest material is patch notes that state the rule without the reasoning.
- No measured data found on how long hero only tails last in any shipped game.
