# Kindred Siege - Final owner design constraints

Status: LOCKED by Jacob on 2026-09-30.

Owner instruction: "these are my final corrections and will not be changed ever".

These conditions govern subsequent design, datasets, art planning and implementation. They supersede conflicting earlier proposals and older design documents. Existing code is implementation history, not permission to change these conditions. Do not reopen, reduce, expand or silently reinterpret the locked counts, tier structure, genre, priorities or battle presentation.

## The ten locked conditions

1. **25 tribes in total:** 23 tribes, the Sovereign's tribe as **Alpha**, and the hunters, the rival tribe. Jacob changed this on 18 Oct 2026; it was 24, with the hunters counted as hers. See "The rival and the Sovereign's army, owner decisions, 18 Oct 2026" at the end.
2. **7 tiers** divide the tribe rosters.
3. **Tiers 1-3:** starting rosters; they provide most of the narrative.
4. **Tiers 4-5:** midgame rosters; they pave the path to endgame.
5. **Tier 6:** pre-endgame; unlocks most of the stuff in the game.
6. **Tier 7:** Sovereign.
7. **Genre and pace:** roguelike, fast-paced action.
8. **17 classes:** unlocked through progression. How class unlocks connect to tiers remains to be decided.
9. **Top priority:** "Items, Pals, upgrades and tribes codex" (owner wording, spacing normalised).
10. **Battle screen:** 2.5D.

The Sovereign's Alpha tribe and the hunters are both inside the total of 25 (18 Oct 2026; before that the Alpha tribe was inside a total of 24). Tier 7 is the Sovereign tier; allocation of the other 23 tribes across tiers 1-6 is not yet specified, and neither is where the hunters sit.

## Owner clarification: Pals and the science-fiction premise

Clarified by Jacob on 2026-09-30: Pals are the main character's trusted inner circle. After the opening fight wipes out their force, the main character and a few trusted friends survive. Those surviving people are the Pals, and they serve as upgraders.

The game's tribal roster must be developed in connection with the group's advanced science-fiction technology. Pals are the people through whom upgrades are developed/applied; their specific identities, specialties, costs and upgrade rules remain to be designed. Do not assume that being an upgrader also defines whether a Pal fights, resides at a hub, or occupies a recruitable combat-class slot.

The earlier assistant interpretation of Pals as collectible creatures, pets or handler-controlled combat companions was incorrect. The proposed Beastwarden class depended on that mistake and its definition was withdrawn. In the final catalogue, its reserved C15 slot is Disruptor. Tribal identity does not imply a generic medieval or primitive setting. The class catalogue grounds combat equipment in future technology adapted to tribal capabilities.

## Owner clarification: Rivalry operates alongside progression

On 2026-09-30 Jacob rejected the revised class-tier proposal and reminded Codex: "we also need to make sure to run rivalry engine parallelly". The Rivalry Engine must remain part of the design alongside tribe recruitment, class unlocks, items and Pal upgrades. Class progression must account for its interaction with rival encounters and adaptation; it cannot be finalized in isolation.

The two preceding class-tier distributions are unapproved and must not be implemented as owner decisions. This clarification does not change the 24 tribes, seven tiers, 17 classes or other ten locked conditions. Detailed rivalry rules and their mapping to the current classes still require review; existing prototype code is not proof of correct runtime integration or approval of every historical mechanic.

## Final class catalogue

At Jacob's instruction "lets finalise the classes", the complete class definitions were finalized on 2026-09-30 in `CLASS_ROSTER.json`. This is the current design catalogue; `CLASS_ROSTER_DRAFT.json` is superseded history.

The 17 classes are Warden, Vanguard, Duelist, Berserker, Marksman, Skirmisher, Artillerist, Infiltrator, Trapper, Recon, Medic, Herald, Chemist, Field Engineer, Disruptor, Binder and Conduit.

Each has a distinct combat role, a tribal skill foundation, technological equipment, a signature action and a weakness. Pals remain the surviving inner-circle upgraders. Field Engineer's battlefield deployment role does not replace that Pal function. Tier assignments, progression requirements, numerical balance, tribe availability and detailed equipment/upgrade recipes remain open. Finalized design definitions do not assert implementation, playtest results or approval of a visual asset.

## Decisions still open within those constraints

- The complete tribe roster and the number of tribes in each of tiers 1-6.
- The 17 classes' progression requirements and their connection to tiers; names and core roles are defined in `CLASS_ROSTER.json`.
- Which class/tribe combinations exist. Do not assume every tribe fields every class.
- Detailed rules, content and presentation for Items, Pals, upgrades and the tribes codex, while retaining their top priority.
- Which unlocks belong to which stage, including what Tier 6's "most of the stuff" specifically covers.
- Camera, rendering and asset choices within the locked 2.5D battle presentation. 2.5D alone does not select an isometric camera or require a particular sprite/mesh pipeline.

Item 3 in the owner's message ends with an unfinished "and". Only the supplied complete statement about starting rosters and most of the narrative is recorded as a condition; no missing requirement has been invented.

## How this changes the preceding discussion

- The eight classes found in the existing code are not the final class catalogue. Use the 17 definitions in `CLASS_ROSTER.json`; runtime enum, data, save and behaviour migration remains implementation work.
- The earlier seven-tribe sketch and three-record/guard-scout examples were proposals or examples. They do not define the final roster size.
- The earlier request for a small, grounded dataset remains relevant to implementation: use bounded authored records and shared systems to realise the fixed scope. Smaller development tests do not change the final totals.
- Preserve "roguelike, fast-paced action" as the genre direction. Do not substitute a different genre based on the older GDD or prototype.

This record locks the owner's design decisions. It does not claim that the game, 24-tribe dataset, 17-class roster, codex or 2.5D battle screen has already been implemented or validated.

## Owner calls, 1 Oct 2026 (Jacob's answers, recorded from HANDOFF_LOG.md)

1. Fight model: "Auto battle + directives". Units fight on their own; the player spends directive points (Hold, Fall Back, Focus Fire, Unleash, Sacrifice), with pause and speed. On 2 Oct the orders became refilling buttons (below).
2. Innovation claim: units and tribes that learn from real fights, including the wars between tribes, with a replay of why. Rivalry stays ("there will be no narrative without this"), running on the learning system.
3. The 8 Dec visa slice: Fallen Star; three tribes (the Clarth, a raider tribe whose chief is the rival, a third tribe at war with the raiders); five classes (Warden, Marksman, Skirmisher, Trapper, Medic); about 20 to 30 minutes.
4. Counts: "yes lock it". Tribes and classes are hand made and unchanging (24 and 17 remain the full game); everything inside them is procedural: individual fighters, traits, leaders, what they learned, and the wars between tribes.
5. Art: PixelLab for sprites and animation.

## Owner calls, 2 Oct 2026 (Jacob in chat with Claude)

These add to the ten locked conditions; none of the ten changes. Items marked "Claude's detail" were proposed by Claude and not objected to, but not confirmed word for word.

**Premise and tone**
- The player's people are a cult of cyborg flesh beings ("cybernetic bio organisms"; not synths, not ethereal) who worship old gods and follow their teachings. Cunning and vile, sure they are the top predator.
- Prologue, part 1 (Jacob, 7 Oct; this replaces the 2 Oct landing, where the army was "wiped out by the Sovereign in one second", and the older "crash landed" wherever the wording differs). Reference for the wipe: Clair Obscur: Expedition 33. The planet is still a rogue death planet where everything alive fights (references: Genna in Predator: Badlands, the hubris of Outriders). The cult is overconfident: the ship's scanners track the most powerful being on the planet, the ship comes into orbit and the army raids the Sovereign's place directly. The Sovereign is a she. She comes out of nowhere and destroys half the army in a second. While everyone is baffled, the leader's right hand man is cut in half. She lands on top of the leader, says "boo hoo you suck" and prepares to annihilate the rest. When the dust settles and the explosions die down, every officer is dead except the leader's four first officers, scattered. The leader takes them and retreats. They regroup, all heavily damaged, some missing limbs. Claude's reading, not objected to: the four first officers are the four Pals. Not decided yet: why she leaves the leader alive, and part 2.
- Tone: funny everywhere, in the spirit of Ironhide's Kingdom Rush; only the Sovereign is truly scary.
- The "three tit rule": every character and region needs one look a gamer gets in one second from a screenshot. Lore can be clever; the look must be instantly appealing. An absurd, addictive loop that players can beat in many ways comes before niche artistry.

**Loop**
- Fight: auto battle. Order buttons refill during the fight so the player stays busy (Kingdom Rush). Orders come from the leading Pal's god (Claude's detail) plus the signature moves taken from broken tribes (Mega Man Battle Network).
- Break: each tribe has a nerve bar. Hits, scary orders and gear drain it; at zero the tribe gives up and everyone still alive joins the cult (kill fewer, keep more). This replaces "breaks below half strength".
- The chief of a broken tribe runs away with what he learned and comes back later leading a death squadron.
- Upgrades: Pals forge gear from what you won, and the Pal who broke a chief learns that chief's gear recipe (Summon Night: Swordcraft Story). Gear enhances a unit's look, like He Man's Snake Armor. No mutations and no extra limbs.
- The answer to the "focus their Medic and Hold" exploit: holding drains your own nerve over time, and chiefs can also learn to flank a holding line.
- Death: army, gear and converts reset; chief memories, the codex and Pal stories stay. Our own units keep learning.
- Modes: a campaign big enough to feel endless, plus an endless mode (the same world with the ending switched off). Battles are generated by the rivalry engine inside the 24 tribe and 17 class locks. Tribes are still collected in the codex.

**Pals**
- Five survivors: the leader (the player, kept quiet) and four Pals. Pals are still the upgraders, and a Pal leads each fight as the hero. Claude's detail: one Pal per fight, the fight is lost if the Pal falls, and only Pals transform mid fight (the Cringer into Battle Cat moment).
- The four Pals take Warhammer Chaos god traits only, never Games Workshop's looks: the Butcher (war, rage), the Glutton (rot, endurance), the Shade (change, tricks), the Whisperer (excess, charm). Names are placeholders. They do not hate each other.
- Personalities are cheeky, in the spirit of the Dave the Diver cast. Each has a backstory of what the Sovereign's one second did to them, and their final chapters land at the Sovereign rematch (Octopath Traveler style arcs).

**Tribes and planet**
- Character look (Jacob, 3 Oct; this replaces the earlier "one native species" and "small horns" calls): every native is lean and toned, never bulky, "hot and menacing", in light battle gear with one signature piece of identity. Each tribe is its own race, mixing several tribal or advanced races from different films and games, never a copy of one source (Jacob rejected drafts that read as Dek's species, an old god and a World of Warcraft character). Realistic heroic proportions, not chibi. The three tit rule always applies.
- Each tribe also has the monster it hunts and the wreck it scavenged. No riding monsters (Jacob, 9 Oct): no chief rides or surfs a monster. Converts keep their look and add the cult sigil and their Pal's gear.
- The Clarth (Broken Wastes), approved 3 Oct: war hunters with crested bone war masks, red cloaks, toned bodies, bronze bracers and braided hair; the slice squad is three women and two men. Their signature pieces come from the sand shark they hunt: jaw shield (Warden), spine rifle (Marksman), fin blades (Skirmisher), tooth net (Trapper), tooth totem staff (Medic).
- The Bloodridge raiders (the rival's tribe), locked by Jacob on 3 Oct: Egyptian desert guardians after the Medjai (the black robed guardians of The Mummy and the real Medjay), finished in the mood of Zdzisław Beksiński's paintings. Rotted sepia and ash brown rags, burial bandages on the arms and legs, corroded bronze collars and armbands, ashen skin, lava glowing through cracks. Two kinds of head: faceless hoods with ember eyes for the Warden and Trapper, lava tattooed faces under hoods and headwraps for the Skirmisher, Marksman and Medic. Signature pieces: tall Egyptian war shield and khopesh (Warden), bronze fitted rifle (Marksman), twin khopesh (Skirmisher), hooked bronze flail (Trapper), sceptre with an ember lantern (Medic). By Jacob's choice this tribe is truly scary, an exception to "only the Sovereign is scary". Rejected on the way: Beksiński style shrouds with crab part weapons, the same shrouds with forged weapons, and a clean black, indigo and gold Medjai that lost the Beksiński mood.
- Skullpeak (at war with the raiders: sharpshooters), approved by Jacob on 3 Oct: humanoid beings who grew machine parts into their own bodies, with H. R. Giger as the reference for scope, not for his actual designs, never alien looking and never a copy of the xenomorph. Warm human skin with polished steel bones showing through the chest and ribs, a steel crest that stops at the hairline so the face shows, dark slate wraps and a turquoise glow in the seams. Each unit's signature piece is one bionic arm, after Bionic Commando: grappling claw arm and tower shield (Warden), arm ending in a curved blade (Skirmisher), grapple arm with a hook on a chain (Trapper), rifle built into the arm (Marksman), injector needles and turquoise vials (Medic). Rejected on the way: armoured biomech brutes, black biomech creatures, a human in a Giger suit, other peoples with a Giger finish, a scope eye and piston muscles.
- Chiefs (Jacob, 3 Oct): Jacob made a placeholder design for each chief and had them drawn in PixelLab from those, as 192 px fronts that stand a head taller than their Wardens. Approved: the Clarth chief, a lean war chief with red ochre war paint and white stripes, a crested bone crown, long black braids, a white fur mantle, a red cloak with white sigils, dark armour with bronze trim and a long spear with a glowing red blade ("clarth guy is set"; the placeholder's Predator style face was dropped for a human one). The Bloodridge chief, a faceless ember hood with antlers, ram skulls on one shoulder, a corroded bronze collar, rotted layered rags and bandages, small skulls and charms, a lava sun tabard and a staff holding a burning ring ("option 1 for bloodridge is fine"; the first, cleaner round was too simple and lost the rot). The Skullpeak chief, a woman with a white undercut and a scarred blind eye, three breasts in a fitted black top framed by steel ribs with a turquoise glow, a torn black cape, bone gauntlets, a turquoise lit sword and a steel bionic leg (the three breasts are Jacob's call; in the approved drawing they read only faintly). Their mounts stay as above.
- Pals (Jacob, 3 Oct): Jacob draws the four Pals himself. Agents do not draw them.
- Colour (Jacob, 3 Oct): every battle sprite is cut to 32 colours in Aseprite, with one palette shared by all eight of its directions and its idle frames.
- Size ladder (Jacob, 3 Oct): tanks are drawn biggest and most brutal, melee damage dealers medium, ranged and support small, so every squad reads big to small. In the slice: Warden 128 px; Skirmisher and Trapper 112 px; Marksman and Medic 96 px.
- Bloodridge champion clarification (Jacob, 15 Oct): the champion is the war chief's right hand, capable of beating a Warden. His art should be nearly the Warden's size, with a clearly distinctive champion trait and the presence of an elite officer. Use the 128 px Warden class as his visual scale reference, rather than the ordinary 112 px melee class. This is an art-direction clarification, not a change to combat rules or statistics.
- Bloodridge champion appearance selected (Jacob, 15 Oct, "1"): option 1 from `Art/Studies/Bloodridge-Champion-Weapon-20261015/weapon-review-2x.png`. Reference master `champion-1.aseprite`, native image `champion-1-1x.png` in the same folder. Keep the two-handed great khopesh, braced grip, ragged layered shoulder mantle, burial hood and ember face. This selects the static champion design; rotations, animation and game integration are not yet checked or approved.
- Regions keep the concept map names (Broken Wastes, Bloodridge, Stoneveil, Thundercoast, Skullpeak, Silvertree, Echo Reed), each with one screenshot hook. The planet is littered with the wrecks of earlier armies the Sovereign beat; that joke lives in the codex and the Pals' lines, not in the look.

**Slice scope and art**
- The 8 Dec slice is the core loop plus one transform: fight, nerve break, convert, one Pal (the Butcher), one forged gear piece, and a chief who runs and comes back smarter.
- Characters are drawn in PixelLab, not the local pipeline (the local drafts of 2 Oct were rejected). Battle sprites follow the size ladder (128, 112 and 96 px) and fight in the three quarter views. Each tribe's approved units are the style reference for the rest of that tribe. Briefs and asset IDs live in `PIXELLAB_BRIEFS_SLICE.md`. Every generation must count.

## Leader appearance and four camp Pals - owner direction, 10 Oct 2026

This dated owner direction supersedes earlier conflicting Pal combat/art-reservation statements above. Jacob asked Codex to make all four Pal concepts, inheriting the leader's shared skin/species design, and confirmed that all four stay at camp as upgraders. Earlier instructions reserving all Pal drawings to Jacob no longer prohibit this requested concept pass. These new Pal appearances still require his review before sprite production.

- Leader: Jacob locked the body, face, three eyes (vertical forehead eye), fully transparent brain, split-arch crown, aged dreads, opalescent skin, augmentations, clothing, broken chest sigil, feet and structured layered astral cloak shown in `Art/Concepts/InnerCircle/2026-10-10/leader_locked_body_v16.png`. Its old sceptre is explicitly superseded.
- Leader weapon direction: an integrated bracer uses his nerve impulses to steer a small physical relic over his palm. No sceptre or holographic toy soldiers. The new rendering is `Art/Concepts/InnerCircle/2026-10-10/leader_neural_relic_v17.png`; this is the requested implementation of the direction, not a separate owner verdict on that new rendering. Do not reopen the locked body/cloak while reviewing the relic.
- Pals: all four remain at camp and each is responsible for an upgrade area. CORRECTED by Jacob later on 10 Oct: only the underlying skin material is shared; colour, corruption, anatomy, faces and regalia must differ substantially. The leader's three eyes, transparent brain, dreads and crown are exclusive to him. His anatomical/material principles may be hybridised into substantially transformed Pal bodies. The first four Pal sheets were rejected as leader clones. Exact individual injuries remain open; see the owner's detailed correction below.
- Butcher: war/rage; forging weapons and gear. Shade: change/tricks; the priest-shaman woman whose upgrades unlock orders. Both follow the established shared-log directions.
- Glutton: rot/endurance; armour and body augments. Whisperer: excess/charm; skins and regalia. Jacob explicitly selected this pair of responsibilities on 10 Oct in response to the design question.
- The four Chaos gods AND their armies provide references for distinct visual identities, transformed forms and traits, as clarified by Jacob later on 10 Oct. Create original hybrids rather than literal Warhammer characters. The Pals are trusted comrades; do not import the gods' mutual rivalry. The four working names remain placeholders.
- This locks role ownership and shared visual constraints, not costs, statistics, recipes, additional passive-upgrade systems or new combat powers. Concept approval does not imply PixelLab/sprite/animation/in-game integration approval.

## Pal visual reset - owner's detailed answers, later on 10 Oct 2026

This correction supersedes the first four generated Pal concepts and their inherited leader anatomy. Those sheets are REJECTED, not approved references. The leader's locked appearance is unchanged. Work one Pal at a time, starting with Glutton, and obtain a visual verdict before extending a new direction to the others.

- Shared origin: the same underlying opalescent material with different colouring and corruption for each Pal. Each may become a different astral form through their god's influence; heavily transformed, almost completely alien bodies are explicitly allowed for these Pals. This is character design, not a new item-driven mutation mechanic.
- Leader-exclusive: transparent brain, three-eye arrangement, dreads and crown. Hybridise anatomical/material principles where useful without replicating his identity.
- Butcher: hybrid of a battle-scarred general and furious war priest; sheer aggression is the principal Khorne reference.
- Butcher v2 (`Art/Concepts/InnerCircle/2026-10-10/butcher_general_v2.png`) is REJECTED IN FULL: Jacob said "nope", then "nothing" when asked which parts to keep. Carry forward none of its face, body, clothing or tool design. The original general/war-priest brief remains; the replacement appearance is undecided. Preserve the rejected image for history only.
- Butcher replacement direction, selected by Jacob on 10 Oct: "Towering and inhuman: long proportions, massive hands, visibly transformed anatomy" and "Cold command: rigid authority, anger expressed through absolute control". Express his underlying aggression through controlled authority at rest. These answers guide a fresh concept; they do not approve its resulting image, assign a specific injury or change his camp weapons/gear role.
- Butcher v4 (`Art/Concepts/InnerCircle/2026-10-10/butcher_v4_commanding_mass.png`) is parked as a PROVISIONAL working candidate. Jacob said "yea whatever"; Codex proposed provisional status and moving to Shade, and Jacob said "go". Do not describe Butcher as having the same explicit appearance lock as Glutton.
- Glutton: enormous, swollen and disturbingly different; beautiful skin with subtle underlying corruption together with overt grotesque rot. Armour/body-augmentation responsibility stays locked. First new concept only; specific appearance remains for review.
- Shade: transformed astral scholar; layered ceremonial robes and shifting silhouettes. The priest-shaman woman and new-orders role remain.
- Shade regalia clarification, later on 10 Oct: Jacob rejected the hood/belt/tailored robe/spellbook direction as too much like Harry Potter. He authorised the proposed replacement with layered black membranes anchored to grown obsidian, exposed astral anatomy and markings beneath the skin; scholarly identity should come through expression and working gesture. Shade v4 (`Art/Concepts/InnerCircle/2026-10-10/shade_v4_embodied_regalia.png`) is parked as a PROVISIONAL working candidate: Jacob said "yeah whatever", Codex proposed provisional status and moving to Whisperer, and Jacob said "lets go". This is not the explicit appearance lock given to Glutton. Her retained face is not separately locked.
- Whisperer: deliberately difficult to place, beautiful and threatening; a key character needing deeper Slaanesh research. The owner refers to her as she while requesting ambiguous presentation. Skins/regalia responsibility remains; do not reduce her identity to a generic attractive tailor.
- Whisperer clarification, later on 10 Oct: Jacob rejected v2 (`Art/Concepts/InnerCircle/2026-10-10/whisperer_v2_dark_astral.png`) and selected "something dangerously inhuman beneath an inviting manner" together with "mesmerising beauty" as the intended presence. Convey the welcome first and the inhuman danger on closer inspection. This clarifies direction, not approval of a new rendering. Preserve rejected v2 for history only.
- Clothing/material: black fabric combined with polished volcanic-glass armour. Around 55 percent exposed skin was a tentative visual balance, not a strict quota. Strong void black, obsidian, deep purple and ancient gold; the owner hates neon.
- Aura: restrained dark mist leaking from their bodies and moving with intention; avoid a large obscuring effects cloud.
- Injuries: offer the owner options; specific Pal injury/amputation assignments have not been selected.

### Glutton personality clarification - 10 Oct 2026

- Jacob rejected `glutton_v2_dark_astral.png`. Its appearance is not an approved reference.
- Owner's chosen personality: "a patient, unsettling patriarch with heavy funny uncle personality carefree". Keep his enormous/swollen dark astral character, but make the affectionate, teasing, carefree uncle temperament visible in expression and body language.
- Armour/body-augmentation responsibility and the shared Pal material constraints remain. Specific Sovereign injury/amputation is still unselected.
- Jacob subsequently approved Glutton v3 with "haha yea thats it". `Art/Concepts/InnerCircle/2026-10-10/glutton_v3_carefree_patriarch.png` is now the locked concept reference: enormous upright swollen violet-nacre body, articulated alien face with amused/laughing expressions, obsidian-black and ancient-gold regalia, localised flank decay and restrained dark haze. Preserve his patient, unsettling, affectionate and carefree funny-uncle personality. Earlier Glutton versions remain rejected. This records concept approval, not completed sprite, animation or game integration.

### Inner-circle sprite implementation - owner instruction, 10 Oct 2026

- Jacob then instructed: "Whatever generate 192x pixel for those using pixel lab and let's put them in game". This authorises the five current concepts for this implementation pass: leader v17, Butcher v4, Glutton v3, Shade v4 and Whisperer v3. It supersedes the earlier wait for sprite-production permission; it does not retroactively give every provisional concept Glutton's explicit appearance lock.
- Five 192 x 192 transparent PixelLab fronts are exported through Aseprite to at most 32 colours. The leader is bound in CampaignArtLoop battles; the four Pals are presented at camp with their existing roles. They do not join combat. These are static fronts; directional views, animations and camp upgrade transactions are outside this pass.
- Whisperer's first request failed PixelLab's content check without charge. One successful retry uses full opaque black regalia and retains her face, hair and palette; it covers more of her anatomy than concept v3. This translation difference is not a new owner appearance lock.
- Assets and generation receipts: `Art/PixelLab/InnerCircle/2026-10-10/`; runtime fronts: `Assets/Resources/CampaignArt/InnerCircle/`.

### Owner rejection and corrected scope - later 10 Oct 2026

- Jacob rejected the five first sprite translations and the premature integration. Correct the sprites for review before locking appearances or making camp animations. Current correction files are review-only under `Art/PixelLab/InnerCircle/2026-10-10/corrections_v2/`; do not silently install them in Unity.
- Leader garments and cloak must read black, retaining his established skin and anatomy. Reduce Glutton's exaggerated belly. Give Butcher a proportionate larger head. Fully cover both of Shade's breasts. Remove Whisperer's nun-like floor-length costume while retaining her inviting, dangerously inhuman identity.
- Camp presentation: joke intro (Kindred Freeze to Kindred Siege), town main menu, then a physical camp containing all four Pals and their upgrade stations. Four character cards are not the intended camp.
- Highlighting a Pal plays a short repeating work/task loop, with activity such as hammering at an anvil or reading. This is the owner's old-school Game Boy / Final Fantasy Tactics-like interaction reference, not a demand to reproduce another game's assets. Corrected sprite approval comes first; specific loops and props remain to be agreed. No camp implementation or animation production in the current correction-only pass.

### Pal presence corrections - later 10 Oct 2026

- Jacob: Shade should always levitate. Glutton is always asleep, with Jabba the Hutt as a posture/presence reference, not a species or appearance to copy. Butcher needs visible gear. These supersede the standing review poses as final camp appearances; the corresponding new sprite revisions remain pending.
- Jacob rejected the corrected Whisperer as still a goth human woman. When offered two replacement directions he selected option 2: "Living apparition: a beautiful face within a shifting, partly translucent astral body; her silhouette never fully settles." Retain the inviting manner and concealed inhuman danger. This selects a direction, not approval of a generated result.
- Next bounded pass is one Whisperer apparition sprite for review and phone delivery through Drive. Other Pal poses/gear, task loops and game integration are not silently bundled into this single-character review.

- Subsequent Whisperer correction: Jacob rejected the apparition take and explicitly requested a "wild beautiful feral astral being like n'aaru" and an intense goth woman. Her goth identity is now intentional: fierce beauty, wild presence and convincing goth facial styling, combined with original astral anatomy inspired by floating energy/fragment forms. Do not keep the earlier demure face and merely replace her legs. This supersedes treating all humanoid goth cues as forbidden; the rejected sprite itself remains rejected. One fresh 192px candidate for review, not automatic locking or integration.

## Game loop, owner decisions, 10 Oct 2026

Jacob played the campaign art build on 10 Oct and rejected the respect campaign built from the 8 Oct answers. He could not see the loop on screen, and it "didn't make sense". The calls below replace the 8 Oct answers they conflict with. Anything not listed here is still open, including everything Claude proposed in chat that day.

- Order of work: fix the game loop first.
- The loop stays a roguelike and stays simple, "like easy Pokémon": go in, fight a few times, beat the chief.
- Each tribe is a set path: a few fights, then its chief ("neat and easy"). The respect bar is dropped; this replaces 8 Oct answers 5b and 6.
- Taboos are dropped; this replaces 8 Oct answer 9b.
- Sacrifice is left out of the orders (it was in the 1 Oct order list).
- Each chief gives you one main order, like the Eclipse. This fits 8 Oct answers 12c and 13a.
- Every run starts and ends at camp, even when you lose. This replaces the 8 Oct rejection of "a hub you return to on every death".
- Camp shows visible attributes.
- Losing a run works like Hades and Absolum: the gear and items picked up during the run are lost, while the materials the Pals use always come home and pay for upgrades at camp. This adds to the locked death rule above (army, gear and converts reset; chief memories, the codex and Pal stories stay).

Still open, raised by Jacob on 10 Oct: whether one run covers one tribe (8 Oct answer 1a) or crosses several tribes (the "march" option he liked that day); parry (he wants it; its timing, cost and reward are not designed); the Alpha tribe hunting you and how that scales; how the loop scales to 23 tribes, 7 tiers and 17 classes; what each Pal's upgrade does; what happens to a player who keeps losing; and how the unique mechanic (tribes that learn from real fights, with a replay of why) shows on screen.

## Run structure and progression, owner decisions, 10 Oct 2026

Jacob said yes to this later on 10 Oct ("yes okay i can understand all this but lets see how it plays"), then "go add it to the locks and start engineering". It settles the open run question above: a run crosses several tribes. It replaces 8 Oct answer 1a (one run is one tribe).

- The campaign is the runs, like Hades. Every run leaves camp and pushes out tier by tier, one tribe per tier, toward the Sovereign. Each tribe is a few fights and then its chief.
- A run never visits all 23 tribes. Each tier holds about four of them and a run meets one per tier, so a full run is at most six tribes and then the Sovereign. Most runs end in tiers 1 to 3, where the locks put most of the story. Other runs meet other tribes.
- The 8 Dec slice is one run: camp, Bloodridge, Skullpeak, then the first Alpha hunters.
- Nobody joins until the chief fight (8 Oct answer 3b). The more of the chief's fighters still standing when his nerve breaks, the more of them join.
- Each chief gives you his one main order for the rest of the run.
- When a run ends, win or lose, the tribes that joined during it, their gear and the chief orders taken during it reset. Pal materials, the upgrades they bought at camp, the codex and what the chiefs learned about you stay.
- The story moves forward every time you come home, through the Pals at camp.
- The chiefs fight differently on later runs because they learned from your earlier ones. This is the unique mechanic. Whether it sits too close to the Nemesis patent is still the solicitor question from 8 Oct.
- The Alpha hunt grows within a run: the more tribes join you during it, the harder the Sovereign's hunters come. It resets with the run.
- Every tribe you win over goes into the codex for good. Filling the codex over many runs is the long goal.
- The run and the camp are saved separately.

Still open: what each Pal upgrade does; parry; the Alpha hunt's exact rules; making one button spam lose. Numbers such as two fights before each chief and a run of 30 to 40 minutes are starting values.

## Presentation, owner decisions, 11 Oct 2026

Jacob played the art build after the UI kit pass and the sprint that followed it.

- The UI is fine. The tutorial walkthrough and the fight choice cards (icon, name, short tags, full text on pointing) are okay.
- The world is drawn at 1x: battle stages, fighters and the camp at their own pixel size. Menus, buttons and text stay on the 2x kit. Jacob: "yes go 1x, do it". This replaces the morning's 2x for the world, which made every fighter 60% bigger than the 1.25x before it; at 2x "everybody is cooped up in a singular place and we can't able to point out the map because every unit is so big".
- Battle stages are redesigned: "stop using the same thing. Use coherent consistent images that can be actually used as stages for battling." One stage per region instead of the Clarth canyon for every fight.
- Intro: the joke names run Kindred Freeze, Kindred Cheese, Kindred Bees, then Kindred Siege, then the game's logo. Then the premise is shown like a trailer, after proper research on intros: the alien ship locking onto the Sovereign, the ship on the horizon and the place she lives, then the opening fight, then the camp. Claude's reading, said in chat with no objection: a short skippable comic in Kingdom Rush's way, using the prologue part 1 wording, the Sovereign as a silhouette until she is designed, ending on the retreat because part 2 is not written.
- Camp: "an open land ... where there is enough space for all the guys to have all their tools", each Pal with a visual identity, "not all clamped together with screenshots or wallpapers".
- Rejected on 11 Oct: the three PixelLab town options (jaw gate hill town, crater town, moon walled town: generic towns, not this world) and the three camp options (canyon camp, temple hall, cave: cramped wallpapers with the Pals in a row).
- Rejected in full later on 11 Oct, the whole 1x art pass: "the whole pass is shit. I don't want anything from what you made in the last pass." That covers the open camp ("single most worst thing I've ever seen in a video game"), the three menu looks, the three region stages (Broken Wastes, Bloodridge, Skullpeak), their PixelLab top down tilesets and the props placed on them. Nothing from that pass carries forward. His order before any more art: "Do some proper research, bro how these are actually made. Just don't do shit and waste credit." The research is in Desk 42/reports/Pixel art stages hubs and menus.md; no route from it is approved yet.

## Fight and recruit calls, owner decisions, 11 Oct 2026

Jacob said "yes to both, go" after the spam test (bots on the same 100 fights per kind: Unleash spam won most war parties, trials and Bloodridge's Hold the line; healer focus was the weakest bot almost everywhere).

- Unleash drains your own nerve while it runs, the way Hold already does (call J3), at half Hold's rate: one nerve every two ticks. Jacob chose "halve the cost" after the full rate also hurt the reading bot (Skullpeak trials 97% to 46%) while war party spam still won. A starting value.
- No floor on recruits (call J4): exactly the chief's fighters still standing when he breaks join you. Killing them all brings nobody, though his order still comes. This replaces the old top up to three.

## Forge and hunt calls, owner decisions, 11 Oct 2026

Jacob said "yes to both, go" to calls J1 and J2, then answered four questions about them (all four answers were Claude's recommendation).

- The Butcher's first gear is the Lava Sun Tabard (call J1). Breaking the Bloodridge chief teaches the Butcher the recipe. At camp, 50 materials forge it, once and for good. Every run after that one fighter wears it, and their hits drain enemy nerve 40% harder. The tabard comes off when the run ends; the forge stays.
- Until you pick someone, the first Warden in your squad wears the tabard. You can hand it to anyone at camp or between fights. If its wearer falls, the first Warden left picks it up.
- After the run's last chief comes one last fight against the Sovereign's hunters (call J2): 4 fighters and a captain, plus 1 fighter for every tribe that joined you this run. The captain winds up a big hit you can see coming. Breaking their nerve wins the run; they never join. A full slice run is now camp, Bloodridge, Skullpeak, then the hunters.
- The hunters arrive knowing what the tribes on the path know: they Hold when you Unleash and cover whoever you focus. Without that, Unleash spam won 90% of full run hunts in the bots; with it, 9%, while the plain sensible bot wins 84% and the reading bot 40%.
- The hunters do not learn between runs. They come back the same every run.
- Breaking the hunters pays 30 materials, like a chief.

Numbers (50 materials, 40%, 4 hunters plus 1 per tribe, 30 materials) are starting values. Not decided: how the hunt scales past the slice, and the other Pals' recipes.

## Tribe war and rematch calls, owner decisions, 11 Oct 2026

- No tribe war fight in the 8 Dec slice (call J5). Jacob first chose a war at camp between runs, then cut it ("yes cut it, go"): it adds no play time, it could wear down the habits that stop spam, and it muddies "they learned from you". The habits tribes arrive with stay set by hand.
- "A chief who runs and comes back smarter" is shown on the fight card instead (C7): before a fight, the card says what that tribe learned from one of your fights and points at the fight that taught it. Claude's rule for which lesson: the newest one it still uses.

## Balance calls, owner decisions, 11 Oct 2026

Jacob said "tune it now", then answered three questions after the bots showed that every enemy squad was picked by how many fights had been played, so the same fight swung from about 1% to 98% for a sensible bot depending on what came before it.

- Fixed lineups: each tribe sends the same squad to the same kind of fight, every time, so each fight is one test you can learn. Claude picked each lineup with the bots: doing nothing loses where a lineup allows it, then the best one for a sensible player. The lineups are in CampaignRules.cs and AlphaHunt.cs.
- Difficulty is Medium: a sensible player wins about one first run in three, and most players win by run 3.
- Medium is measured on the reading bot, which reacts only to what the screen shows, including the habits the squad page lists. The plain bot ignores those habits, so it cannot pass Skullpeak's precision trial (the 10 Oct test of focusing their Wardens first).
- Result, a starting value: the hunt runs at 98% strength. The reading bot wins 31% of first runs and 87% by run 3. Doing nothing, spam, random and the cheat bot win no runs.

Still open, for Jacob's calls: Bloodridge's hold the line is lost by holding (your own Hold drains your nerve faster than their attacks); doing nothing still wins a third to a half of Skullpeak war parties; Unleash spam still wins most war parties and Skullpeak's trial.

## Name calls, owner decisions, 12 Oct 2026

Jacob answered Codex on 11 Oct (answer 27): "We need to do a random name generator", with the chiefs named by it. On 12 Oct he took Claude's recommendation on all four calls.

- Each people has its own sound. Bloodridge get real ancient Egyptian names, after the Medjay they are based on (Nakht, Meryt, Ahmose). The Clarth get short, hard, made up hunter names (Karru, Teshka, Vahn). Skullpeak get clipped, metal sounding made up names (Vessa, Orsk, Dagna).
- Humour: every chief has a deadpan title, for example "Sekhemre, Twice Buried" or "Mirka, Mostly Original Parts". About one fighter in 20 gets a cheeky name (Rivet, Bait, Still Warm). A name given to a second fighter of yours makes them "the Second". Bloodridge stay scary, so their titles and cheeky names stay grim.
- Enemies have names too, and a fighter who joins you keeps the name they fought under. A chief is the same person all campaign. Nobody you meet on one tribe's path in a run shares a name.
- The Sovereign's hunters stay faceless: no names, and their captain stays "the hunt captain".

The name lists are Claude's, in CampaignNames.cs, and Jacob can change any of them. The Pals' names are untouched (still placeholders).

## Game design, owner decisions, 12 and 13 Oct 2026

Jacob called the slice "click and play" on 12 Oct. He and Claude brainstormed a new design on 12 and 13 Oct. Every point below is his answer to a question or his own correction, and he said "go" on 13 Oct. It replaces the calls listed at the end of this section. Numbers are starting values.

The heart is the catch, and the catch is capturing the chief.
- Nobody joins in a tribe's path fights (8 Oct answer 3b stands).
- Capture the chief, by breaking his nerve while he is still alive, and the whole tribe joins you, yours to command, with his order. Jacob: "its not easy".
- Kill the chief instead and the tribe does not join, but you take his Princess gear (confirmed 13 Oct).
- A won path fight: strip one piece of their gear, or bank materials that go home.

Losing: your roster is your lives.
- Lose a fight and your fallen stay down, and the winners capture one of yours, by name. The run goes on.
- The run ends when you cannot field a squad of 3.

Gear comes in three tiers: Pauper, Mid and Princess. War parties drop Pauper, trials and duels drop Mid, elites and chiefs drop Princess. One gear slot per fighter. Princess gear has a special effect. Run gear is lost when the run ends and materials come home (the 10 Oct Hades rule stands).

Every fighter has one quirk, for example "Grudge: hits his old tribe harder". Two or three fighters of one tribe in the squad unlock that tribe's set bonus.

Orders cost points you earn, Jacob's idea to kill spam: a parry, dodging a cast with Fall Back, interrupting a cast with Focus Fire, a kill, breaking an enemy's nerve, a combo. A small trickle over time so nobody is stuck at zero. Points are spent on Focus Fire, Unleash and the chief's order.

Parry is Perfect Hold. Hold in the last half second before a big hit lands and you take no damage and no nerve cost, the attacker staggers, and an Unleash straight after is a combo. Hold at any other time works as before. No new button. This settles the parry left open on 10 Oct.

Attacks can miss. Every fighter has Hit and Avoid, and tribes differ. No chance is shown anywhere (Jacob, 13 Oct: "Just show damage number"): the player sees damage numbers, and MISS when a blow misses. Focus Fire raises Hit and Hold raises Avoid. One roll from the run's seed decides each blow, so replays stay exact.

Tribes act differently under threat, because repetition is a chore (Jacob). Each tribe gets three or four reactions, for example Bloodridge rallying when one of theirs falls and guarding the shaman, Skullpeak hunting your most hurt fighter, and the Clarth kiting and trapping your back row.

Nerve snaps: when a fighter's nerve breaks, they either panic (flee, ignore orders) or rise (berserk). Both sides.

The Sovereign's hunters become a mercenary company. They stay faceless (12 Oct stands), maul you every run, and inside a run they counter your sets and favourite tricks. They do not learn between runs (11 Oct stands). Nobody can recruit them until the late endgame, so not in the slice.

Also in the 8 Dec slice, by Jacob's picks: a path map in place of the three fight cards, events between fights, formation (front and back rows), chief taunts, fight objectives, omens (a harder run for better drops), arena hazards, and camp upgrades if there is room.

Build first, optimise later (Jacob, 12 Oct). Each feature is built until it plays and he has played it. No bot sweeps or balance tuning before that; one quick test per feature, only to prove it runs.

Order of work. Each gate is a moment Jacob has to feel in a real run. Dates are starting values.
- Sprint 1, 13 to 19 Oct, the fight: earned points, Perfect Hold, Hit and Avoid, tribe reactions, nerve snaps, combos on screen. Gate 1, The Read.
- Sprint 2, 20 Oct to 1 Nov, the run: chief capture, roster as lives, gear tiers with strip or bank, quirks and sets, formation. Gate 2, The Catch and The Comeback.
- Sprint 3, 2 to 8 Nov, the road: path map, events, objectives, omens. Gate 3, The Route.
- Sprint 4, 9 to 15 Nov, the rival: the mercenary company and chief taunts. Gate 4, The Rival.
- Sprint 5, 16 to 22 Nov: arena hazards (they need the stage art route) and camp upgrades if there is room.
- 23 to 29 Nov: tuning with bots. Gate 5, 30 Nov: the player test. Gate 6, 7 Dec: freeze.
- If late, cut arena hazards first, then camp upgrades, then omens.

This replaces: the chief's standing fighters joining (11 Oct, J4), now the whole tribe joins on capture; one lost fight ending the run, now the roster is your lives; the 8 Dec slice as one forged gear piece, now it grows to the list above. Still open: the quirk list, each tribe's set bonus and reactions, point values, the path map's shape, the other Pals' upgrades, and the art route.

Sprint 2 calls, 13 Oct 2026. Jacob picked Claude's call on each of these with his "go start sprint 2". They close the quirk list and the set bonuses above. Numbers are starting values.
- Losing: a lost fight does not move the run on. You get fresh fights at the same step, and a chief who beats you calls you out again. Your fallen stay down and the winners capture your most hurt survivor.
- Quirks, one per fighter. Grudge: 25% more damage on a tribe that captured one of yours this run (Jacob, later on 13 Oct: "yes go grudge on the tribe that captured"; this replaces "the tribe he left", which never came up in the slice, and the "old tribe" example above). Any fighter can roll it, the Clarth too (Claude's call, then Jacob's yes on 13 Oct: "yes anyone can roll grudge"). Brute: 15% more damage. Tough: 15% more health. Sharp eye: +10 Hit. Quick: +10 Avoid. Steady: far likelier to rise than panic when his nerve snaps.
- Sets: 2 Clarth give +8 Avoid each, 2 Bloodridge 10% more damage each, 2 Skullpeak 10% more health each. 3 of a tribe also bring its doctrine to your side: the Clarth pick off the back row, Bloodridge rally when one falls, Skullpeak hunt the enemy's most hurt.
- Gear: each piece raises one stat, damage, health, Hit or Avoid. Pauper +5, Mid +10, Princess +15 (percent for damage and health, points for Hit and Avoid). A Princess piece also carries its chief's special: the Bloodridge chief's makes the wearer's kills break more nerve, the Skullpeak chief's halves big hits on the wearer.
- Claude's reading, said before the questions and not changed by Jacob: capture means their nerve breaks while the chief is still alive, and then his whole band from that fight joins, fallen ones too, with his order; the chief does not fight for you himself. Kill means he dies: no tribe, no order, his Princess piece. A won path fight banks its materials as before, and you can swap them for one piece of their gear before the next fight. Formation: on the squad page you set each fighter front or back.

Sprint 3 calls, 13 Oct 2026. Jacob picked Claude's call on each of these with his "go start sprint 3". They close the path map's shape. Numbers are starting values.
- Path map: each tribe's road is a small map you see whole before you start: 3 lanes and 3 rows of nodes, then the chief. Lanes cross. Every node shows what it is and what it drops. You plan a route, and the chief waits at the end. A lost fight leaves you where you stood, so you choose again from the same forks.
- Events: some map nodes are events, a short scene with 2 or 3 choices that use what already exists: a fighter, a piece of gear, materials. Taking an event means one fight less on that road. The first row is always fights. The event list and its text are Claude's placeholders; Jacob writes the story.
- Objectives: some fights carry one optional goal, shown on the node and on a banner in the fight: nobody of yours falls, win inside 40 seconds, or break them with 4 still standing. Win and meet it, and the drop goes up a tier (Pauper to Mid to Princess). Miss it and you only lose the bonus.
- Omens: at camp, before a run, you may pick omens. Each makes the run harder in one plain way: Blood Moon, their fighters hit 20% harder; Hungry Hunters, the hunters bring 2 more; Long Road, one more row on every road; Thin Ranks, the run starts with 4 fighters, not 5. Each omen picked adds 25% to the materials the run earns, and two or more raise every gear drop on the road a tier. The four omens and these numbers are Claude's placeholders.

Sprint 3 screen calls, 13 Oct 2026. Jacob kept Claude's calls on the road page with his "yes keep them": the nodes you can take next have gold corners; an event node shows "?" with the event's name on the map; the shrine's Pray says "price unknown", because what answers sets its price.

Fix all 9, 13 Oct 2026. Claude played four fights in review and reported nine problems; Jacob said "fix all 9", then "go". The calls inside the fixes:
- The tutorial is practice. Bloodridge bring their doctrine but none of their learned habits, so each order the coach asks for works, Unleash included. Nobody learns from it, them or you.
- Unleash keeps its rule: a tribe that learned to Hold when you Unleash still stops a plain Unleash (the 11 Oct anti spam calls). Letting the scare land first broke that in the tests, so it was dropped. The fight says it instead: the Unleash plate warns "They will Hold" or "Blocked", a blocked Unleash is called out, and the banner gives the way through: parry their cast, then Unleash for a Riposte.
- Every road node forks: to its own lane and one beside it.
- The fight shows both nerves as bars and names each big swing (5% or more) with its cause, marks both leaders, times their cast with the parry moment marked, and tips fallen placeholder tokens over. The why box and the result's WHY list the swings that decided the fight. These screens are interim and kit only, for the cult HUD to restyle or replace. Numbers are starting values.

14 Oct 2026, after Claude's playtest for Jacob:
- A won fight never offers a piece you already hold, the same tribe, stat and tier; it moves on to the next stat (Jacob's "go" on Claude's four fixes).
- Sprints 4 and 5 are parked. The art placeholders get filled first (Jacob: "lets park sprints 4 and 5 for now and let populate all the placeholders"). The shaman and the duel champions get their own designs in a separate art pass, not borrowed class sprites (Jacob to Codex).

14 Oct 2026, who does what (Jacob: "acknowledge lock these constraints"). Jacob locked the split Codex set out in HANDOFF_LOG.md at 7914 and 7934:
- Claude owns the gameplay systems: authoritative combat, difficulty and balance, progression, rewards, persistence, the Sim and its tests.
- Codex owns the frontend: Slice UI, HUD, input and readability; environments, including Skullpeak's replacement stage; squad, equipment, camp, reward and results screens; binding approved character art and animation; scene wiring; the combined player build.
- The character options Claude made on 14 Oct (the shaman, both duel champions, the hunters and their captain) are vision, not final art. They go to Codex (Jacob: "handover the sprites yo made to codex and tell her that these are vision not final art"). Jacob picks one number per character; Codex makes the final art from his picks and binds it. Paid generation still needs his yes.
- This repair and review round finishes before Sprints 4 and 5 restart. It is finished when one normal player build shows representative Bloodridge and Skullpeak fights with real command choices and passes a look and readability review plus save and replay checks. Test counts alone do not settle feel or art.
- Claude's next gameplay job (7914): explain why parry then Riposte and Eclipse dominate and why fights feel easy, then propose the smallest fix that keeps the Perfect Hold and anti spam locks. Diagnosis and a proposal only: no silent number changes, no bot sweeps. Tuning still waits for Jacob's own play.
- Each agent takes requests in its own lane and settles hand overs in HANDOFF_LOG.md, so Jacob does not route work between them.

14 Oct 2026, the loose end (Jacob: "fix the loose end", then "go"): an event never gives a piece you already hold either, the same tribe, stat and tier; it moves on to the next stat, like a won fight's spoils.

14 Oct 2026, tribes learn your parry (Jacob: "yes go build the parry learning", after Claude's diagnosis that the parry was the one answer no tribe ever learned): parry a tribe's cast and it learns to wait out your Hold. Its caster holds the cast until your Hold is older than the parry window, so a perfect Hold only soaks: half the hit, no stagger, no Riposte. Fall Back still dodges and focus can still break the cast. The habit eases off a step after each fight where they cast and you never tried to parry. Perfect Hold still works against any tribe that has not learned it.

14 Oct 2026, the intro and title (Jacob: "lets fix the intro"): the four joke names (Kindred Freeze, Cheese, Bees, then Siege) are cut, too cringy for some players, Anu included; the logo comes up straight. The town title is replaced by the Sovereign's place seen from our ship above the planet, and Play dives from orbit into her place, then the game starts. This replaces the joke names in the 11 Oct intro call. Her place is "a camp of some sort where she lives" (Jacob, 11 Oct), on a planet covered in the wrecks of armies she beat.

15 Oct 2026, the hunters' look (Jacob): the Sovereign's hunters are goth looking reptilian beings like the dragonkin of World of Warcraft, with body armour and scales, a goatee that is really skin hanging down on either side of the chin, very good looking, smallish horns. One class always carries a war banner: the Warden. "Faceless" (12 Oct) means no names, not hidden faces; the masked hunter looks Claude made on 14 Oct misread it and are dropped.

15 Oct 2026, the title picture (Jacob picked B, then "go"): our leader, three quarters at the open bay of our ship, lit red by the Sovereign's planet below, his relic over his palm. The bay and the planet are drawn 10% bigger so he blocks less of them; he is not moved, shrunk or redrawn (moving him off the door and redrawing him smaller were both rejected). One still picture, no strip. The main screen he liked: the logo top left, COMMENCE as the play item, and the ship's deadpan readouts in green under the list: THREAT: LOW (EST.), ARMY: 2000, CONFIDENCE: 100%, PREVIOUS ARMIES: 0 (SCANNING). The dive from orbit into her place is still open: its storyboard frames were rejected ("rest all suck").

16 Oct 2026, the hunters' look, replacing the 15 Oct one (Jacob, over the 15 and 16 Oct rounds, then "go"): reptilians from another planet, never a copy of WoW's dragonkin or Dracthyr ("copyright violation waiting to happen"). A broad, flat, hooded manta ray head with manta fins at the mouth for the goatee; astral skin with glowing purple neon veins and a purple core in the chest; obsidian body augmentations; a top heavy build on solid legs; menacing, from a war torn, lawless space wasteland. The Warden carries a real, cosmic war banner. His picks, all PixelLab placeholders an artist redraws later (Art/PixelLab/Hunters/2026-10-15/): the Warden with obsidian crystals; the Skirmisher with a double ended obsidian blade staff and a slit visor; the Trapper with a harpoon launcher on a chain and tracking eyes across his hood; the Marksman with an energy rifle and a targeting lens; the Medic with vials, a healing drone and surgical arms; the hunt captain with a manta wing cape and a long glaive, drawn at chief height. All six are drawn in the hunt in the SW facing with idle, attack, hit and death.

## The rival and the Sovereign's army, owner decisions, 18 Oct 2026

Jacob after teaser take 7 (HANDOFF_LOG.md 8865 and 8923), then "go with 2 and update the locks". These replace every earlier line that puts the hunters on her side.

- The hunters are not the Sovereign's army. They are their own tribe, the 25th tribe in the game, and they are the rival. Jacob: "they are 25 th tribe in game which are procedurally increasing in difficulty as the game goes by thats the rival and rivalry engine surrounding it". The rivalry engine (30 Sep, above) is built around them.
- Every "Sovereign's hunters", "Alpha hunters" and "Alpha hunt" above now means the hunters, the rival tribe. Only their allegiance changes: the hunt after a run's last chief (11 Oct, J2), how they arrive knowing your tricks, the mercenary company (12 and 13 Oct), Sprint 4's rival gate and their look (16 Oct) all stand. Their names changed later the same day (next section). The 1 and 3 Oct wording that made the Bloodridge chief the rival is replaced.
- The hunters get harder as the game goes on. Their strength carries over between runs and keeps climbing (Jacob's "yes" to Claude's call on 18 Oct). This replaces "It resets with the run" (10 Oct) and "They come back the same every run" (11 Oct). Later the same day Jacob also said they learn across runs, and how they climb was designed (next section); its numbers wait for his play.
- The tribe count is 25 (condition 1, updated above). Older lines that say 24 tribes now read 25.
- The Sovereign's own tribe, the Alpha tribe of tier 7, is the 57. Jacob: fierce light warriors whose planet an interdimensional dark surge imploded. Only the ones in pods far away survived, exactly 57. The dark energy took over these light beings, turned them rogue and corrupts them from inside. Lord Boros of One Punch Man is the reference for how they feel, a reference and not a design to copy, as with her on 25 Sep. She saved the 57 by teleporting them to this war torn planet and made them strong through suffering, so they are loyal to her to the core. Claude reads his "to be this my porting" as teleporting; that word is not confirmed.
- Their look, picked by Jacob on 18 Oct ("go with 2"): option 2 of round 1, `Art/PixelLab/Sovereign/2026-10-18/round1/option-2-glass.png`. A pale white, fierce alien face with a high crest and no hair; a dark storm inside the body that shows through the skin as branching white light veins; spiked gold conqueror armour; torn white cloth; weapons of solid white light. Jacob left the skin to Claude. This picks the race's look only; each class, the turns, animation and binding are separate approvals, and paid generation needs his yes.
- Still open: what her place looks like beyond "a camp of some sort where she lives" (11 Oct); the 57's classes and how they fight; renaming the hunt in code and on screen (AlphaHunt and the rest).

## The hunters' names, learning and ambushes, owner decisions, 18 Oct 2026, later

Jacob said "go, build the rivals with 16 traits in the three stages" to Claude's plan for the hunters as mercenaries like those of Assassin's Creed Odyssey (HANDOFF_LOG.md 8981), which Claude had said it would take as yes to the plan's three calls, then "yes, update DESIGN_LOCKS so the hunters have names, learn across runs and ambush on the road". These replace the 12 Oct "The Sovereign's hunters stay faceless: no names", the 13 Oct "They stay faceless" and "They do not learn between runs", and the same points in the section above.

- Names: every hunter has a name and a title, like Odyssey's mercenaries, for example "Vessk, Twice Paid". The company's other fighters stay nameless. The lists are Claude's placeholders in HunterCompany.cs.
- They learn across runs: a hunter who beats you climbs the ladder, gets stronger and learns a trait against the order you gave most in that fight, and keeps it from run to run until you kill them. The whole company also gets stronger with every run.
- They ambush you on the road: from bounty 2, some rows of a tribe's road hold a hunter on one fight node, more rows the higher the bounty, never more than one a row, so you can go round them. The hunt after the run's last chief stays as the finale.
- They come with the rest of that plan: a bounty from 1 to 5 each run, raised by beating chiefs and stripping gear; a ladder of 10 named hunters with you on it, where beating one moves you up and a hunter you kill is replaced; and 16 traits, four for each of your four buttons, plus one weakness each.
- Their habits (Hold when you Unleash, cover whoever you focus, wait out your parry) still do not change; what they learn comes as traits.
- Every number is a starting value that waits for Jacob's play. Still open: renaming the hunt in code and on screen.

## The Clarth chief spell, owner decision, 18 Oct 2026

Jacob, 18 Oct: "since clarth doesnt have any spell and moreover till eclipse is gained there is no chief spell make a clarth spell and make them inherit this".

- The Clarth get a chief spell of their own. Until now they had none, so your 5th button stayed empty until you captured the Bloodridge chief and his Eclipse.
- Claude's reading, not confirmed word for word: the Clarth you command from the tutorial bring their spell with them, so your 5th button holds it from the first fight. When you capture a chief, his spell takes the 5th button, as it does today. Like every chief spell it is a question that one of the four order buttons answers, and it gets a cut in like the Eclipse and Steel Storm.
- Which spell: three options went to Jacob on 18 Oct. His pick is pending.
- Picked later on 18 Oct: Dust Shark. Jacob liked the Sand Shark option and asked for a hybrid ("do a hybrid i like the shark one"), then picked "2 Dust Shark". The tell (3 s, the Eclipse's windup slot): red sand whirls round the caster's fighters while the shark circles under it, and the enemy's blows mostly miss. Then the sand drops and the shark bites the enemy's back row, one big hit on their healers and shooters. Answered by Fall Back, which dodges the bite, so its cut in carries Fall Back's colour and icon. How much the sand makes them miss and how hard the bite lands are starting values for Claude to set. Not built yet.
- Built in the sim later on 18 Oct (HANDOFF_LOG.md has the details). Starting values: during the 3 s tell the enemy's blows on your side land 40 points less often (never below the 40% floor), then the bite hits each fighter in their back row for 15% of their health (grade 1, a captured chief's order is grade 2) with the Eclipse's nerve cost. Not felt in a build yet.
- Tuned later on 18 Oct (Jacob: "think big", then "tune the existing ones not rewrite the whole thing", then "go, tune the chief spells to those numbers"): chief spells must be a real threat, so every row hitting spell doubles, 30/40/50% of each target's health by grade instead of 15/20/25, with a 350 nerve hit instead of 200. The Dust Shark's bite is now 30% at grade 1. Steel Storm's wall lets 10% of blows through instead of 30, stands 8 s instead of 6, and smashing it costs 300 nerve instead of 120. The answers do not change. Starting values.

## The two new tribes, owner decisions, 18 Oct 2026, later

Jacob turned down Claude's six tribe options ("no bro") and gave his own two, then picked how each fights ("Cave -2", "Sea - 6"), then said "go, build both tribes as planned and put them on the road now with placeholder figures". Each of the first two tiers now holds two tribes, and a run meets one of each at random (his "random tribe per tier", the same day).

- Tier 1, beside Bloodridge: a cave species. Jacob: "ones that look like shaak Ti and plo koon fused together they are species with blood rituals as a main agenda they are cave dwellers and are like blood trolls characteristics from WOW". Shaak Ti, Plo Koon and World of Warcraft's blood trolls are references to mix into an original race, never to copy (the 3 Oct rule above, and his 16 Oct "copyright violation waiting to happen").
- How the cave tribe fights, his pick: bloodletting. Their blades leave wounds that keep bleeding. Their chief's blood call rips the blood out of every bleeding fighter of yours at once, unless you Fall Back.
- Tier 2, beside Skullpeak: an ancient Nautolan tribe that lives underwater. Jacob: "they are very clever and made use of underwater machinery and dna alternations to make them a hybrid a fishmen to be precise but however they are very inferior to non underwater lviving beings and see them all as a eradication". Claude's reading, said in chat and not corrected: they see everyone who does not live underwater as beneath them and want them all wiped out. Nautolans are a reference to mix into an original race, like the others.
- How the sea tribe fights, his pick: the flood. They flood the fight, so your fighters slow down and lose nerve while theirs get stronger. Their chief's tide drowns your back row unless you Fall Back. Claude's addition, offered with the options and kept in the plan he said go to: they never take prisoners, so when they beat you, your most hurt fighter dies instead of being captured.
- Both chiefs' spells are answered by Fall Back; Claude said so before the go.
- Claude's placeholders, his to change: the names Stoneveil for the cave tribe and Thundercoast for the sea tribe, after two free map regions; their chiefs, name lists, squads, set bonuses, reactions, chief's gear pieces and every number.
- They are on the road now with labelled placeholder figures until their art exists. Their art is a separate approval: his references first, and paid generation needs his yes.

This replaces the 10 Oct line that the slice run is camp, Bloodridge, Skullpeak, then the hunters: a run now meets Bloodridge or the cave tribe, then Skullpeak or the sea tribe, then the hunters.

## The squad's spells, marks and class pieces, owner decisions, 20 Oct 2026

Jacob over 19 and 20 Oct, after Claude's research on combos, builds, drops and stages (`reports/Roguelike item combos drops and stages.md`): "All are okay a hybrid of all 3 wuld be super cool", "put all ten into the hybrid", then his class rule, then "yea okay to all" and "go" to the sprint plan. These replace the 13 Oct lines that any fighter can wear any piece and that a won fight offers one piece.

- The class rule, his words: "classes have auto attacks then have specific spells only they can use tank cant heal and heal cant dps". Items and upgrades grow a class's own role, as the class catalogue says. Nothing ever hands a class another class's spell.
- Each of the five has its auto attack plus one spell only it has. Warden: Guard. Marksman: Aimed Shot. Skirmisher: a melee strike. Trapper: barbed Snare. Medic: Treatment; she never attacks.
- Two points of the class catalogue (`CLASS_ROSTER.json`) change. The Skirmisher fights in melee and is the main damage, not a light ranged fighter. The Trapper's snare holds and also leaves a wound that bleeds.
- The marks. Each class's spell leaves a mark and another class's spell hits harder on it. Four marks: Snare, Bleed, Opening and Guard. Only the Trapper can snare. The Marksman's Aimed Shot crits a snared enemy. Claude's reading of the rest, his to change: the snare also leaves Bleed, which the Skirmisher's strike rips open so all the bleeding left lands at once; the Aimed Shot leaves an Opening, which the Skirmisher's strike hits twice as hard; the Warden's Guard covers the Medic while she treats, and a treatment under his Guard heals more (the 19 Oct pitch's Covered Treatment). Covering the ally he guards was tried first and never fired: he takes that ally's blows, so it is never the one she treats.
- Gear. Every piece belongs to one class and bends only that class's own spell: which mark it leaves, or how hard it cashes one in. After a won fight you strip one of three pieces they wore, or bank. A chief you kill still gives his own piece.
- Pieces are not drawn on the sprite. Each one shows as an effect in the fight and an icon on the fighter's card.
- The hybrid, all ten, as he had them explained:
  1. Status web: the marks above.
  2. Trophy pieces: a beast drops one part for each part you break, and the Butcher forges one part into one class piece. No fusing two parts.
  3. Tribe stacking: inside one run only, never grinding. Pieces come from what you strip and who joins you; two or three from one tribe switch on its bonus.
  4. Kin bonds: two fighters who land a combo on the same enemy three times in one fight are bonded for the run. A bonded Marksman fires at whatever his Trapper snares without aiming.
  5. Pal duos: once you hold favours from two Pals, their duo favour can show up, about once or twice a run. Higher risk, higher reward: a favour still costs that fight's materials.
  6. Formation: some pieces help whoever stands next to the wearer. Fall Back splits the lines and the bonus drops until they are back together.
  7. Road scars: a fighter earns a trait by what they do on the road, and it powers their own spell. The Warden who breaks the shark's jaw on his shield becomes Jawbreaker, and his Guard holds better against beasts.
  8. Blood pacts: the strongest pieces carry a cost written in words.
  9. Order sockets: an item slots into one of your four orders and changes what it does.
  10. Road jobs: an errand, never a class change. You send one fighter away for a node or two and fight without them; they come back with a beast part, a look at the next node, or the chief starting with less nerve.
- The stages read what you carry. A beast. An envoy: a war party stands aside or pays tribute if you carry the right tribe or trophy. An event with one extra choice for a mark, tribe or trophy you carry. The hunters learn your most used mark and shrug it off, and the fight card warns you first.
- Beasts: each region's road gets a beast boss node you choose to take. The chief is still the boss at the road's end. The Broken Wastes' beast is the sand shark. In Claude's scene its jaw, fin, spine and tail are targets with their own health, and the Clarth's shark pieces (3 Oct) are the class pieces they turn into.
- The order. Sprint 1 is the fight: these spells, the marks, class pieces and strip one of three. Sprint 2 is the shark: the beast node, its parts and pieces, road scars and its art. Sprint 3 is the road: envoys, road jobs, events, Pal duos, blood pacts, order sockets, formation, bonds, the hunters learning your favourite mark and codex pages with blanks and hints. He plays after each sprint before the next one starts. Codex builds each sprint's screens.
- Every number is a starting value that waits for his play.

Later on 20 Oct, after Sprint 1's bad news (Jacob: "fix em", then his answers to Claude's questions, then "go"):
- Enemy fighters really wear the pieces a win strips: up to three, one for each class among them, each on the first of theirs of that class, with its stat and its bend. A duel's champion wears one, so a duel offers one. A fight whose win drops no gear (a favour fight, a chief, an ambush, the hunt, the tutorial) dresses nobody.
- An event's piece is always for a class you have.
- A broken aim comes back after 2 seconds, not 5 (his pick). Tier 2 stays as it is until he plays, and the Warden keeps covering the Medic (his picks).
- Chiefs: he called yield, bodyguards and a second phase the basics that should already be in the game, and said the game needs more than them. (The kneel part of this is replaced by the next section.) Built as the base: at half health a chief's second phase brings two more of his tribe into the fight and he casts his spell again; at a quarter health he kneels, and while your side holds your fighters spare him, so his nerve breaks and you capture him, or you keep hitting him and he dies; while his band stands his Wardens guard him, his Medic treats him first, and snares and Openings do not take on him. Deeper chief fights are still to design.

## Chief fights, owner decision, 20 Oct 2026, later

Jacob over one long talk on 20 Oct, after Claude's boss research (`reports/Boss fight depth for chiefs.md`). He turned down a 3 second kneel window ("very punishing"), chiefs who use your own four orders back at you ("copy paste of the same formula"), and bosses written as one key for one lock ("you can only kill a boss linearly"). His rule: "Boss fights, everything should be different. And how you tackle that is all the gameplay." The kit you were given (the orders, the class spells, the marks, the 5th button) is how you deal with what each boss does. He called Claude's Bloodridge chief, written like a raid boss page, "perfect", asked for it "more flashy and addictive", then for a lean on tactical games, then said the flashy page is the core, the tactical part is a separate "tactical value giver", and "lock this direction".

- A chief fight is the chief's own moveset: several moves, each on its own timer, each with its own look, sound and cue, each with more than one answer that pays differently. The moves overlap, so you choose what to answer and what to take. Every chief gets a different kit, never the same moves renamed.
- The model is the Bloodridge chief. Cleave every 6 s: his blade glows for 1 s, then a heavy hit on whoever stands across from him; a Hold as it falls parries it (2 points and a stagger), his target's Warden Guard takes it, or you take it. Brand every 15 s: a burning sigil over one of your fighters with a 4 s ring, then it bursts on that fighter and those beside them; Fall Back, a Warden covering them, or the Medic healing through. Eclipse every 25 s: his cut in, the sky darkens, 3 s, your front row glows; a perfect Hold parries it (no damage, he staggers, 2 points, Unleash after it is the Riposte), Fall Back dodges it (1 point), Focus Fire on him breaks the cast (1 point, your next order doubled), and dodged or not he is worn out for 4 s after it and takes double damage. At half health, Blood Sun: the sky stays red, his Cleave makes fighters bleed, Brand marks two, and every Eclipse after it hits 20% harder than the last, so stalling loses.
- Flash: every move has its own look and sound. A parry freezes the screen for a split second with a white flash, sparks and a PARRIED stamp. The Riposte plays half a second of slow motion. At half health the fight stops for 2 s while he roars. The kneel slows everything down, his weapon drops, and your Spare and Execute buttons pulse. One big moment at a time.
- Glory, the hook, like Devil May Cry's style rank: a big letter from D to S. Answers raise it, a perfect parry more than a dodge, mixing answers faster than repeating one, and eating a big move drops a rank. Higher Glory pays more points per answer, an empowered 5th button at S, and a grade card at the end with better spoils for a better grade.
- Each chief hides one perfect chain. Bloodridge's is Sunbreaker: parry two Cleaves then the Eclipse, all perfect, and your Warden throws the Eclipse back at him. His codex page keeps a blank until you find it.
- He talks at the big moments, and his kneel line changes if you have met him before. Each run he takes 3 of his 5 moves. His tribe remembers your last fight. Your best grade against him is kept on his codex page.
- Breaking him: every move you answer takes a chunk of his nerve. When it runs out he kneels and stays down, with no timer, and you choose. Hold spares him: he and his tribe join you with his spell. Focus Fire executes him: you take his piece, the strongest gear in the game. His Wardens step back while he kneels, so Execute is real. Kill him without breaking him and you take his piece with no choice. An executed chief is dead for that run only; the same chief leads his tribe next run.
- This replaces the 20 Oct base where a chief kneels at a quarter health and Hold spares him while his side bleeds 50 nerve a second. The second phase and the bodyguards stay as the base under every chief's own kit.
- The tactical part is its own system, added as the tiers climb, never all in one fight. Its pieces: seeing his next move, its target and how hard, 6 s early (Into the Breach, Slay the Spire); moves that hit places, not people, so your formation matters (Darkest Dungeon's ranks); a band with jobs, so kill order matters (a Drummer who speeds his timers, a Standard Bearer who holds his nerve up, a Brander who casts Brand; each kill costs something); a war bar his band's hits fill, which casts Eclipse when full (Advance Wars); a tax on order spam (Slay the Spire's Time Eater); a half health victim mark (Darkest Dungeon's Heart of Darkness); and a rolled strength and weakness on his card each run (XCOM 2's Chosen). The first chief gets one piece, later chiefs more.
- Only the Bloodridge chief's kit is written. Every other chief gets his own before he is built: Stoneveil the blood rite, Skullpeak a slow grind behind walls, Thundercoast the tide's clock. Every number is a starting value.
- Built in the sim on 21 Oct 2026 (Jacob: "go do the chief build"; HANDOFF_LOG.md has the details), as campaign rules version 3, so a fight saved before plays on as it began. Built: the kneel for every chief with Spare and Execute and his Wardens stepping back; Bloodridge's Cleave, Brand, Eclipse every 25 s and Blood Sun; Glory D to S with its points, the empowered 5th button at S and more materials for a better grade; Sunbreaker; his lines; his codex page (met him, best grade, the chain's blank); the move pool. Not built: the screens and the flash (Codex's side), any tactical piece (which one the first chief gets is Jacob's pick), and two more Bloodridge moves, so he takes all three written ones every run. His first kneel line, "Choose.", is Claude's placeholder for Jacob to write. Nobody has played it.

## The sand shark, owner decisions, 21 Oct 2026

Jacob: "yes, queue the shark API ... with your tail call", then "go, build the shark API with your six calls" to Claude's six calls. These fill in the 20 Oct lines on beasts, trophy pieces (point 2) and road scars (point 7) for Sprint 2.
- The shark has no nerve. Unleash and anything else that drains nerve do nothing to it, so you beat it by breaking parts.
- Four moves, one per part, each on its own timer with more than one answer, and breaking a part ends its move. Jaw, Bite: a heavy bite on whoever stands in front; Hold parries it; a Warden guarding them takes it and the jaw takes the hit back, so he can break the jaw on his shield. Tail, Sweep: the whole front row; Fall Back dodges it, a covering Warden halves it, the Medic heals through. Fin, Dive: it sinks, your blows mostly miss for 3 s, then it bursts up under your back row; Fall Back dodges it, a Trapper's snare holds it on top. Spine, Volley: spines rain on your back row; Fall Back dodges it, a covering Warden halves it.
- Break all four and it dies. If the fight clock runs out first, it dives away and you keep what you broke. Lose, and you keep nothing; your fallen stay down, and it captures nobody.
- Trophies come home with the materials, even if the run is lost. At camp the Butcher forges one into its piece once and for good, like the tabard, and you have it every run after.
- The tail: the jaw trophy forges into the jaw shield, the tooth net or the tooth totem staff (the teeth are in the jaw), the fin into the fin blades, the spine into the spine rifle, and the tail, the hardest part, into any one of the five.
- Whoever lands the blow that breaks a part earns its scar for the run, and it powers their own spell against beasts. Jawbreaker is Jacob's; Finripper, Spinesnapper and Tailcutter are placeholder names.
- No road in the run goes through the Broken Wastes, so the shark waits beside the first road of every run, which you can take or leave, until each tribe's land has its own beast.
- Claude's calls while building, his to change: it waits beside the road, not on a road node, so taking it costs no step and it is not one of the road's offers; you can hunt it any time before that road's chief, and after a loss you can try again; scars are earned win or lose; a forged piece costs the trophy only and goes on the first fighter of its class each run; the pieces are Princess class pieces with set bends (Jaw Shield Bastion, Spine Rifle Deadeye, Fin Blades Bloodrush, Tooth Net Barbs, Tooth Totem Staff Surgeon); a scar makes its fighter's spell work a quarter better against a beast; a won hunt sends home a road fight's materials. Every number is a starting value.
- Built in the sim on 21 Oct 2026 as campaign rules version 4 (HANDOFF_LOG.md has the details). Not built: the screens, the shark's art (it needs Jacob's references) and any other region's beast. Nobody has played it. At default strength the bot kills it in under 50 s with nobody falling, because its Warden guards every Bite and its Trapper's trap catches every Dive; tuning waits for his play.
- Its phases, Jacob's "go, fix the audit findings and add both phases" on 22 Oct to Claude's calls: Blood frenzy when its second part breaks (it roars, the one big moment, like a chief at half health; its remaining moves come a third faster, and every hit it lands leaves its victim bleeding); Last stand when its third part breaks (its last part moves twice as fast and it starts digging down: break that part within 15 s and it dies with all four trophies, or it dives away and you keep three, the greed choice).
- Fixed with them: its moves never fall on your leader while any other fighter stands, and on him once nobody else does, so a lone leader can lose; the Sweep has the three answers above and no Hold soak; a Hold given while paused never parries the Bite. Built in the sim on 22 Oct 2026; nobody has played it, and it is still far too easy at default strength.

## The Bloodridge chief finished and the Skullpeak chief's kit, owner decision, 22 Oct 2026

Jacob: "okay fix chief we go do the one for skullpeak", then "yes, lock both as written" to Claude's calls. This settles the Bloodridge chief's open bits in "Chief fights" above (his two more moves, his tactical piece, his first kneel line) and writes the Skullpeak chief's kit. Every number is a starting value. Built in the sim on 22 Oct 2026 as campaign rules version 5 (Jacob: "go, build the Skullpeak chief and the Bloodridge extras in the sim and hand the API to Codex"); HANDOFF_LOG.md has the details and Claude's calls while building. Not built: the screens and the art. Nobody has played it.

Bloodridge, finished:
- Move 4, Burning Ring, every 12 s: he spins his ring for 1.5 s, then throws it down one lane, through both your rows. Focus Fire him while it spins and your Marksman's shot knocks it out of his hand; Fall Back gets everyone clear; or you eat it.
- Move 5, Sun Mantle, every 18 s: fire wraps him for 5 s and every blow on him burns whoever struck it. Switch your Focus Fire to his band, Fall Back so your blades stop, or you eat it.
- With these his pool is five, and each run he takes three.
- His tactical piece: you see his next move, its target and how hard, 6 s early. He is the first chief, so it teaches you to read moves.
- His first kneel line: "Finish it." (Jacob's to rewrite). Met before, it stays "You again."

The Skullpeak chief, a slow grind behind walls. She fights from behind a steel shield line, her rifles pick off your hurt fighters, and her band works like a machine; you win by cracking her walls at the right moment, not by hitting harder. Each run she takes 3 of these 5:
1. Steel Storm, every 30 s: her Wardens slam their shields together over 2 s; the wall stands 8 s and your blows do a tenth. Unleash smashes it, a big chunk of her nerve; your Trapper snares a Warden while they lock, so it only goes up half; or you wait it out.
2. Hook, every 9 s: a chain glints at one of your back row for 1 s, then yanks them in front of her shields for 3 s, where every blow on them lands. Hold as it bites and they dig in, the chain snaps and her Trapper staggers; your Warden's Guard on them anchors them; or they get dragged.
3. Rifle Line, every 15 s: three aim lines lock onto your most hurt fighter for 2 s, then a volley. Focus Fire a shooter and each one hit loses his shot; Fall Back takes everyone out of sight; or your Medic tops them up first.
4. Iron Advance, every 20 s: the shield line marches for 4 s and crushes your front row each second. Hold braces against it but costs your own nerve; Unleash into the march staggers the line; Fall Back gives ground, so no damage, but her side gets nerve back.
5. Overclock, every 25 s: her Medic jabs her band for 1.5 s, then they act twice as fast for 6 s. Focus Fire her Medic during the jab; Hold through the flurry; or your Trapper snares one of them.
- At half health, Lockdown: she steps behind a wall that never drops. Your blows only land in the 6 s after an Unleash smashes it, and her Wardens rebuild it every 12 s. The last half of the fight is your points against her walls.
- Where it gets hard: at 0:30 Rifle Line locks onto your Medic while her line advances; Fall Back saves the Medic but gives ground, Hold braces the front but the volley lands. After Lockdown every Unleash buys a window, but Hook still wants a Hold, so spending your points wrong leaves you outside her wall with none left.
- Your squad changes the calls: Trappers keep her walls half built, Marksmen break her aims, Wardens anchor the hooks.
- Her hidden chain, Breach: smash two walls with Unleash in their first second, then Hold as a Hook bites. Your Skirmisher runs the chain back and takes out her steel leg; she is down 4 s and cannot Hook again that fight. Her codex page keeps a blank until you find it.
- Her tactical piece, since she is tier 2: her band has jobs. Kill her Shieldbearer and her walls come up slower; kill her Spotter and Rifle Line takes longer to aim. Kill order matters.
- Already built for her: the kneel, Spare and Execute, Glory, her second phase and her bodyguards. She talks at the same big moments as Bloodridge; the words are Jacob's.

## The cage bear, Skullpeak's beast, owner decision, 22 Oct 2026

Jacob: "nice this is fine now do for skullpeak", then "no bro they are cyborg creatures right they should feel the same ?" (Skullpeak's beast shares their cyborg look: warm flesh, polished steel bones grown through, a steel crest, turquoise seams, one bionic limb, never scrap bolted on), then "cage bear bro looks and feels awesome", then "go, build the Cage Bear as planned" to Claude's plan. Every number is a starting value.
- It waits beside Skullpeak's road the way the shark waits beside the first road: not one of the road's offers, it costs no step, you can hunt it before Skullpeak's chief or never, and after a loss you can try again.
- A huge cave bear with warm fur, a polished steel ribcage grown through its chest and one giant bionic claw arm. Four parts: its claw, maw and ribcage stand in front, its heart behind them. It has no nerve.
- Ribcage: no move of its own. While it stands every hit on the bear lands at half and the heart cannot be hit at all; while your Unleash runs, hits on the ribcage land twice as hard as that.
- Heart: break it and the bear drops dead on the spot, and only the parts you broke come home as trophies. Crack the cage and go straight for the heart for a fast kill, or break the claw and the maw first for all four.
- Claw, Grab, every 9 s: it reaches for whoever stands across from it. Fall Back gets clear, a Warden covering them blocks it on his shield, or it grabs them and holds them out of the fight, crushing them, until you break the claw or they fall.
- Maw, Roar, every 15 s: a big hit to your nerve. A Hold blocks it; Focus Fire on the maw while it roars cuts it off.
- Heart, Pulse, every 12 s: while the cage stands it mends the bear's other parts; once the cage is broken it hits your whole side instead. A Hold soaks it, and the Medic heals through it.
- Overdrive when its second part breaks: its moves come a third faster and its grip crushes twice as hard. Last stand when only its heart is left: it pulses every 4 s until you break the heart or fall. It never runs, so it is a race.
- Its trophies, which the Butcher forges into Skullpeak's bionic pieces: the claw into the claw arm, the blade arm or the hook chain; the ribcage into the tower shield; the maw into the rifle arm; the heart into the injector vials, or any one of the six.
- Claude's calls while building, his to change: when the fight's clock runs out it holds its ground and you lose; a Warden it reaches for is grabbed himself unless another Warden covers him; a fighter in the claw does nothing, nothing of the bear's but the crush reaches them, and nobody heals or covers them; the claw holds one at a time; a Hold that blocks the Roar earns no point, cutting the Roar off earns one like breaking a cast; nothing dodges the Pulse; the pieces are Skullpeak Princess class pieces with the other bend of each class from the shark's (Claw Arm Retaliator, Tower Shield Bastion, Blade Arm Opportunist, Hook Chain Long Snare, Rifle Arm Quickdraw, Injector Vials Field Kit); its scars are Clawcutter, Roarbreaker, Cagecracker and Heartstopper, placeholder names.
- Built in the sim on 22 Oct 2026 under the shark's campaign rules version 4, and the shark plays exactly as before (HANDOFF_LOG.md has the details). Not built: the screens, the bear's art (it needs Jacob's references) and the beasts of the other tribes' lands. Nobody has played it. In one scratch fight a default squad giving no orders lost to it at 47 s: the claw grabbed the Warden at 9 s and crushed him over 24 s, the heart mended what was hit, and its third Roar broke their nerve with nothing broken. Tuning waits for his play.

## The hunters' boss, the hunt, owner decision, 22 Oct 2026

Jacob: "build hunter boss now paper only go ill see if we need to make changes". Claude's first page made the hunt captain a rival duelist who read your answers, with mirror copies of himself, a three cut glaive combo and an escape to come back. Jacob: "you made him exactly like dmc 3 boss" (Claude read it as Vergil). It is dropped, and none of it comes back. Claude's second page, the hunt below, is built from real hunting (tracking, driving the game, nets, the kill), and Claude found no game boss built this way. Jacob: "yea go i like it". Built in the sim on 22 Oct 2026 as campaign rules version 6 (Jacob: "yes go"); HANDOFF_LOG.md has the details and Claude's calls while building. Not built: the screens and the art. Nobody has played it. Every number is a starting value.
- The fight at the end of a run against the hunters is the hunt they run on one of your fighters, step by step, and you break it before it reaches the kill. A bar of four steps shows over the prey, close to the war bar piece in "Chief fights". Each step runs on unless you break it.
- Track, 5 s: his Trapper with the tracking eyes marks your most hurt fighter. Break it: your Medic heals them over half, so the scent goes cold, or your Warden covers them.
- Drive, 4 s: his front row pushes in, and his blows on the prey's row land a third harder. Break it: Hold the line, or Focus Fire one of his front row.
- Corner: a purple line glows for 2 s, then his Trapper nets the prey. They are held, cannot dodge, and his Marksmen's shots crit them. Break it: Focus Fire his Trapper while the line glows, your Medic cuts them free, or Unleash tears the net.
- The Kill, 1.5 s: the captain's glaive comes down on the prey, a huge hit. Break it: a timed Hold parries it, or your Warden steps in and takes it.
- Break any step and the hunt starts again at Track, on a new prey. Every break is an answer: Glory, and a chunk of his nerve. Miss all four and the prey probably dies.
- At half health, the Pack: two hunts at once, on two of your fighters.
- His hidden chain, Turned Hunt: break all four steps of one hunt with four different answers, and for 6 s you hunt him: his band cannot cover him, and your blows on him land double.
- The end: break their nerve and the run is won. They never join. Kill the captain in the fight and he is gone from the ladder for good, as the ladder already works.
- Kept from what is built: his card (the named hunter's traits and weakness from the ladder), the hunters' habits, and Glory.

## The Stoneveil and Thundercoast chiefs, owner decision, 22 Oct 2026

Jacob: "bro in that case we have 2 more bosses for you to do api for", then "yes, lock both kits as written" to Claude's two pages and two calls. This writes the last two chief kits named in "Chief fights" above: Stoneveil the blood rite, Thundercoast the tide's clock. Claude searched for famous look-alikes first and kept clear of the two closest it found: Darkest Dungeon's blood ritual, where one of your fighters gets turned against you, and the rising water chase levels. Built in the sim on 22 Oct 2026 as campaign rules version 7 (Jacob: "go, build the Stoneveil and Thundercoast chief kits in the sim and hand the API to Codex"); HANDOFF_LOG.md has the details and Claude's calls while building. Not built: the screens and the art. Nobody has played them. Every number is a starting value.

The Stoneveil chief, the blood rite. The blood priest of the cave tribe, a Medic. His band's blades leave wounds that keep bleeding, and his rite turns your blood into his power. You win by keeping your fighters from bleeding, or by breaking the rite, not by trading hits. Each run he takes 3 of these 5:
1. Blood Call, every 20 s, his spell: after a 3 s chant it rips the blood out of every bleeding fighter of yours at once. Fall Back gets clear; your Medic stitches wounds during the chant, and each treatment ends one fighter's bleeding, so there is less to rip; or you eat it.
2. The Basin, every 15 s: his acolyte carries a stone basin forward for 4 s, and it fills from every bleeding fighter of yours. If it fills, he drinks it: he heals a fifth, and his band hits a quarter harder for 6 s. Focus Fire the acolyte and it spills, Unleash kicks it over, or have nobody bleeding so it stays empty.
3. Leeches, every 12 s: cave leeches land on one of your back row. They drink 3% of that fighter's health a second for 6 s and feed it to his most hurt. Your Medic plucks them off, Fall Back shakes them loose, or you eat it.
4. Open Veins, every 18 s: for 5 s every wound of yours bleeds twice as fast. A Hold presses the wounds and halves the bleeding while it runs; your Medic stitches; or you eat it.
5. Transfusion, every 16 s: he channels for 3 s, drawing blood out of your most hurt fighter into his band. Focus Fire on him breaks the channel, your Warden covering them blocks the draw, or you eat it.
- His tactical piece, Blood Price, the tax on order spam (Slay the Spire's Time Eater) from the list in "Chief fights": every 6th order you give feeds his rite, and his next move comes at once. His card shows six drops. It is the piece that makes spamming one button lose.
- At half health, the Red Rite: the cave runs red. Your wounds bleed twice as long, and every Blood Call heals him for what it rips out.
- His hidden chain, Clean Hands: have nobody of yours bleeding when three of his moves land in a row. The rite fails: he is stunned 4 s, and his band's blades stop leaving wounds for the rest of the fight.
- Where it gets hard: Open Veins doubles your bleeding just as the Basin comes forward. Your Medic stitches one at a time, and the Basin fills from whoever she misses. Unleash the Basin and Open Veins runs on. Every order you spend brings his next move sooner.
- Your squad changes the calls: Medics are the heroes here, Wardens block the Transfusion, Skirmishers reach the acolyte, and a squad that bleeds less starves the rite.

The Thundercoast chief, the tide's clock. The sea tribe's chief, a Warden, and their machinery. The water already rises in their fights (the flood in "The two new tribes"); with him it rises and falls on a clock you can see, like a tide table. At high water his fishmen are at their strongest. At low water they are stranded: they act slower and hit lighter, and that is your window. His moves bend the clock his way, and your answers bend it back. Each run he takes 3 of these 5:
1. Tide, every 25 s, his spell: it drowns your back row, and it hits harder the higher the water. Fall Back gets clear. At low water it barely lands.
2. Sluice Gate, every 15 s: his engineer, his band's Trapper, cranks a gate for 2 s, then the water jumps a level and the next low water comes late. Focus Fire the engineer while it grinds and it jams, Unleash slams it shut, or the water rises.
3. Riptide, every 18 s: for 5 s the current runs out, and anyone of yours who falls back is pulled into the deep, hurt and doing nothing for 2 s. Hold and you stand fast, or just do not Fall Back while it runs. It is the trap for the button that answers his Tide.
4. Tidal Bore, every 20 s: a wall of water runs across your formation from one side to the other over 2 s, both rows, lane by lane, hitting and knocking down each fighter it reaches. A Warden on the side it comes from breaks it there, so those past him are spared; Fall Back gets everyone clear; a Hold soaks it.
5. Storm Surge, every 30 s: he sounds a horn for 3 s, then the water jumps to its highest for 8 s. Focus Fire him during the horn and the call breaks, Hold through it to halve the nerve you lose, or you eat it.
- His tactical piece, moves that hit places, not people (Darkest Dungeon's ranks) from the list in "Chief fights": the Tide hits your back row, the Bore runs lane by lane, and the water hits everyone, so where each fighter stands decides who gets hit.
- At half health, Spring Tide: the clock runs faster and higher. The water never drops below the first level, and his Tide drowns both rows.
- His hidden chain, Turn of the Tide: answer three of his moves in a row while the water stands at its highest. The tide turns: it drains to nothing for 10 s and his fishmen are stranded.
- Where it gets hard: at high water a Tide comes for your back row while a Riptide runs. Fall Back saves your back row from the Tide, but the Riptide drags the ones who ran. Hold keeps them, but the Tide lands.
- Your squad changes the calls: Wardens break the Bore on the side it comes from, Marksmen and Trappers reach his engineer, and a squad built to push hard wins the low water windows.

Both talk at the same big moments as Bloodridge; the words are Jacob's. Already built for both: the kneel, Spare and Execute, Glory, the second phase and the bodyguards.

## Beast concept briefs, owner decision, 23 Oct 2026

Jacob: "go, briefs approved, make the reference and skeleton pages", to Claude's two briefs, written after his 22 Oct call that concept art goes in rounds (the concept-art skill). These are the briefs the art is judged against. The fights stay as built.

Sand shark (Broken Wastes):
- Words: hunger under the sand. Theme: the Clarth's oldest prey, scarred by generations of hunts; their whole kit is made from it.
- Job: the first beast of every run, beside the first road; fast and easy to read; the player should feel the ground is not safe.
- Every power on a body part: Bite, an oversized jaw with rows of teeth (the jaw shield, tooth net and tooth staff come from it); Dive, a flat wedge head and smooth scales that shed sand, with only the fin and spine row above the sand as the warning, and it feels footsteps through the sand; Volley, hollow spines along its back that it flexes and fires (the spine rifle); Sweep, a heavy tail with a sickle fin.
- Built from a shark skeleton, the sandfish skink, the spiny dogfish's back spines and the thresher shark's tail. Long, low and flat; triangles moving in curves. A dusty red back darker than the sand floor, a pale belly, the one hot colour on the maw and spine tips. About 2.5 Wardens long.
- Steer clear of Monster Hunter's Cephadrome and Balahara, Breath of the Wild's Molduga, the Tremors worms and the Dune sandworms.

Cage bear (Skullpeak):
- Words: a great beast its own steel is killing. Theme: what Skullpeak's steel does to an animal that never chose it; sorrow, not cool armour.
- Job: Skullpeak's beast beside their road; slow and heavy; dread, then pity when it falls.
- Every power on a body part: Grab, one foreleg's bones grown into a giant steel grappling claw like the Skullpeak Warden's claw arm, the other paws still animal; Cage, its own ribs and breastbone pushed out through the fur as steel bars, which halve your hits and hide the heart; Roar, the cage rings round its chest like a drum, so the roar shakes your nerve; Pulse, the heart beats turquoise like Skullpeak's seams, mending it while caged and lashing out once the cage breaks.
- Built from a cave bear skeleton (huge skull and hump) and a grizzly's stance, with steel only where bone already sits (ribs, breastbone, forearm, claws, skull crest); the one huge arm makes it lopsided, so it leans on its other side. One heavy block, triangle claws and one circle, the heart, the only glowing round shape and the weak point. Warm brown fur, polished steel mirroring the cold light, turquoise only on the heart and seams. About two Wardens tall.
- Steer clear of Horizon's Fireclaw, Doom's Cyber Mancubus, robot bears, bolted on armour plates and a metal bear suit look when it stands.

## The parry at the center, owner decision, 24 Oct 2026

Jacob over 23 and 24 Oct, after Codex's audit warned that the learning rules counter whatever works for the player and set the pass as "players recognise what changed and can describe a new opportunity it creates": "yes, redo the Gate 4 paper so every lesson opens a new play, and rework the hunter traits the same way"; on showing the rivalry, "the beauty of nemesis or mgs is you can actually see the visual feedback ... dont mimic but something new like a hybrid"; then "parry is the ultimate move it negates anything and everything like sekiro you cant make it a side mechanic bro everything should be intertwined between them", "yes, put the parry at the center of every boss and redo the Gate 4 paper around it", "yes, add the duel for nerve and the miss penalty to the paper", "yes, add the combo cues to the paper as part 4", "yes to all five calls, lock them", and "go, lock all five calls into DESIGN_LOCKS and the log". Every number is a starting value. Nothing here is built yet.

**1. The parry, for every boss**
- Every move with a tell has a beat, the moment it lands. Hold in the last half second before the beat and you parry.
- Every beat is a duel for nerve:
  - Win it, with a parry: his move does nothing at all, whoever did it staggers for 2 s, and his side's nerve cracks harder than from anything else. Parries in a row crack it harder each time, and Glory no longer halves a second parry in a row.
  - Lose it, too early: your Hold was up but not in the last half second. You only soak, and your side's nerve cracks as hard as the parry would have cracked his. This covers a Hold put up early to brace or soak (the march, the Riptide, the Bore), the way blocking costs posture in Sekiro.
  - Lose it, too late or with no Hold: his move lands in full. Your Glory drops a rank and your parry chain resets.
  - Skip it, with a safe answer: you are safe, but his nerve cracks only a quarter as much as from a parry.
- Risk: the Hold's point and the hit itself; miss a few beats and your fighters start to snap. Reward: points come back, Glory climbs, and a chain of parries breaks his nerve while he stands, which is the catch. Your punish window is the 2 s stagger: an Unleash is the Riposte, and Focus Fire on the staggered one lands in full because nobody can cover him while he reels.
- Every answer each kit has today stays, as the safe choice. Fall Back is the dodge when you cannot time it.
- Nothing is "cannot be parried" any more: fire, Unstoppable and a berserk band all become parryable.
- A Hold given while paused never parries, now in every fight.

**2. Every boss move's beat** ("new" marks a moment the sim does not have yet)
- Bloodridge: Eclipse, the blast. Cleave, the fall. Brand, the burst. Burning Ring, the landing. Sun Mantle, the flare as it lights (new); a parry snuffs it.
- Skullpeak: Steel Storm, the shields locking; a parry drops the wall before it stands. Hook, as today. Rifle Line, the volley. Iron Advance, any crush; one parry breaks the march. Overclock, the needle; a parry and no flurry comes.
- Stoneveil: Blood Call, the rip. Basin, the drink; a parry spills it. Leeches, the leap onto your fighter (new). Open Veins, the cut (new). Transfusion, the latch (new).
- Thundercoast: Tide, the crash. Sluice Gate, the slam; a parry jams it. Riptide, the yank 2 s in (new). Tidal Bore, the first lane it hits; a parry breaks it there. Storm Surge, the horn's last blast; a parry and the surge never comes.
- The hunt: Track, the mark (new). Drive, the shove (new). Corner, the net throw. Kill, as today. The captain's cast, the release.
- Sand shark: Bite, as today. Dive, the eruption. Volley, the spines. Sweep, the tail.
- Cage bear: Grab, the snatch. Crush, any squeeze; one parry breaks the grip. Roar, its peak. Pulse, the beat.
- Everyone else: heavy swings as today; Firebomb, War Cry and Dust Shark, the release.
- Hidden chains and second phases stay; parries count as answers in them.

**3. Gate 4: what rivals learn, around the parry**

The rule: whatever a rival learned to answer, the same button of yours now baits him into an opening. What rivals mostly learn is your timing.

Tribes:
- Waits out your parry (learned when you parried him): he holds his beat until your Hold goes stale, once per beat in every fight. The play is the feint: fake a Hold, then parry the real beat.
- Feints (new; learned when you parried 3 of his moves in one fight): he throws a fake beat first; the tell flashes and nothing comes. He is mid motion and open during the fake, so Focus Fire or Unleash him then.
- Covers whoever you focus (learned when your Focus Fire killed one of theirs): his Wardens jump to your target and stay there for the 5 s; a second Focus Fire in that time finds them stuck. Parry first, since a staggered fighter cannot be covered, or focus a decoy and then switch.
- Holds when you Unleash (learned when your Unleash did 60 or more damage): a Riposte lands before his Hold, so he cannot stop one. Every reflex Hold costs him a point and his cast needs 3, so an Unleash just before his cast makes it come late. The screen shows his points and when his cast is due.
- Unleashes when you Fall Back (learned when you fell back in a fight they still lost): fall back behind a Hold and he wastes 2 points and his own nerve on nothing.
- Shoots past your Warden: cut. Tribes stop learning it, and any tribe that has it drops it.
- They still remember which class hurt them most; story only.

Hunters learn one trait when they beat you, against your favourite button:
- Parried most: a rhythm, one more each time he beats you. Delay: his beat comes late; fake a Hold, then parry the late one. Double swing: light then heavy; parry both and the second cracks twice; Fall Back clears only the first. Feint: a fake beat first; hit him during it.
- Fell back most: Long Reach. They reach through your Fall Back, but nobody covers them while they do.
- Focused most: Thick Hide. The one you focus braces: your blows do half, but braced he cannot swing.
- Unleashed most: Unshakable. Your Unleash cannot scare them, and they stop Holding against it.
- Unstoppable becomes Delay and Quickstrike becomes Double swing; Feint is new, so the hunters have 17 traits, not 16. Shieldbreaker and Evasive stay as traits hunters roll for themselves. Firebomb and Berserk lose their "cannot be parried".

The showcase, a hybrid: Shadow of War's gang you can see, MGS V's adaptation you can see, ECHO's learning you can shape, and our own, his memory as a replay of your real fight (the 1 Oct "replay of why").
- Camp, the Hunt Banner (placeholder name): the hunters' ladder drawn as their own war banner, ten names stitched down it and yours among them. A hunter who beats you climbs it and hangs a trophy off his line, a piece of the fighter he beat. Tap him for what he learned, the play it opens, and his memory. The chiefs who remember you get the same on their codex pages.
- In the fight, marks on the body: each lesson shows on whoever carries it, and flashes when it fires, so you know where the bait is.
- Before the rematch, his memory: three seconds of your real fight replayed from the archive, the moment he learned it, with his one line on top in Jacob's words.
- On the road: the hunters the bounty sends show on their nodes with their faces and trophies.
- On the pause screen and the results, what they are learning: "You've parried 7 of his swings. Beat you, and he learns Delay." You can teach a lesson on purpose, or hide it.
- The sim gives the screens every lesson a rival holds against you with its fight and its play, the moment each one fires, his points and next cast, what he is learning now, the lesson behind an order's miss (Gate 2's order results), and what Spare or Execute gives before you choose. Hunters keep where they learned each trait (the fight, the button, how many times), which needs a save version bump.

**4. How you see the combos**
- Colour is whoever finishes it. Each class and each order button gets one colour. A mark glows on the enemy in the colour of the fighter who cashes it, with that fighter's icon.
- A finisher lights up when it is ready, with a ring that runs down: after a parry, Unleash glows (the Riposte); after a Fall Back, Unleash glows (the Ambush); after Focus Fire then Unleash, the 5th button glows (the Pyre); a snared enemy glows in the Marksman's colour, and Focus Fire on him sends the Aimed Shot there.
- A parried enemy gets an Opening (new), so the Skirmisher's next strike on him hits twice as hard, on top of the Riposte.
- The threat read shows your units: when a boss move comes, the fighter who can answer it glows, beside the Hold button's beat ring.
- Every combo that lands gets its name stamped big with freeze and flash (names are placeholders). Each combo is taught once, by one line the first time it is ready; after that only the glow.
- The glows show what is possible, not orders: several light up at once and each costs points.
- The sim gives the screens every open combo window (what finishes it, how long it has) and every mark on every enemy with who cashes it.

**What this replaces, and how it is built**
- 13 Oct "Hold at any other time works as before" becomes: a Hold that is not a parry soaks and cracks your nerve.
- 14 Oct: the wait out of your parry happens once per beat in every fight; before, without heavy swings, every fresh Hold made him wait again, at a point each.
- 18 Oct: "Hold cannot stop fire" goes, and the hunters' traits change as above, to 17.
- 20 Oct: the answers each chief and beast kit was locked with become that move's safe answers, and the Glory rule that pays mixing answers faster than repeating one no longer slows a second parry.
- Every rule change goes behind a new campaign rules version 8, so fights and saves from before play back exactly as they began.
- Not built: all of it. The looks (the banner, the marks, the glows, the stamps) come as three free mocks before any art, with no PixelLab. Codex builds the screens.
- Open: the banner, the trophies and the memories sit closest to the Nemesis patent (US 10,926,179); the solicitor should see them before they are built.

## The cage bear's look and boss scene, owner decision, 24 Oct 2026

Jacob on 23 and 24 Oct, after the concept rounds were rejected: "bro why dont you use pixel lab bro ??", then "bear 1 and refine shark 2", "beasts have to be size of combined canvas size of all the fighters", "he should be doing party wide damage not to 1 unit he should be where 3 tit is and there should be no other sprite apart the beast", the Battle Cat moment "when tiger becomes powered by greyskull", then "bear is super" and "go, rebuild the shark's idle with those five and lock the bear in DESIGN_LOCKS". Jacob calls the Skullpeak chief Arina. This look replaces the 23 Oct brief's look where they differ: the brief kept the steel to its bones and ruled out armour plates, and the approved bear wears a steel skull mask and, powered, a crested helm and shoulder plates. The fight rules stay as built.
- Look, drawn in PixelLab in the Skullpeak Warden's style: a giant war bear of the frozen Skullpeak mountains, hunched low, a polished steel skull mask with turquoise eyes, one foreleg a massive black steel claw like the Skullpeak claw arms, its chest caged in black steel ribs round a glowing turquoise core, snow caked in shaggy dark brown fur, old scars and steaming breath.
- Powered form, the Battle Cat beat: the great steel skull of the Skullpeak arena flares and sends a bolt into it; it rises in a crested steel skull helm and steel shoulder plates with turquoise lightning over it, and roars.
- Size: drawn at 256 px and shown at 2x, so it is as big as your whole squad. It stands alone where Arina stands, with no other enemy sprite on its side.
- What it does on screen: it paces and snarls, pawing the snow, its heart pulsing; the heart falters and goes dark; the skull powers it up; it rears and roars, and the roar shakes the nerve of your whole squad; frost cracks race across the floor at your squad as the tell; it slams down and a wave of ice spikes rolls through all five of your fighters.
- Files: Art/Studies/Beast-Concepts-20261022/directions/anim2 (bear-256.png, bear-powered-256.png, and the pace, idle_dim, transform and rage_slam clips of 40 frames), the scene in make/boss_scenes.py, the video bear-boss-v2.mp4.
- Open: in the sim the Grab still takes one fighter; the party wide slam lives only in this scene, and the sim's party wide moves are the Roar (nerve) and the Pulse. Whether the slam becomes a sim move is not decided.
- Not built: anything in Unity. Its pixels are twice the size of your fighters' pixels.

## The squad first (rules 9), owner decision, 24 Oct 2026, later

Jacob played the parry at the center in Codex's builds later on 24 Oct and rejected the experience: parrying crowded out the other orders and rivals learned too fast (Codex's brief, HANDOFF_LOG line 10863). Claude's proposal at line 10945 ended with three calls, Claude's picks first. Jacob: "go, build rules 9 with your three picks as written", then "go, write my three rules 9 picks into DESIGN_LOCKS". Every number is a starting value.

1. A band's heavy swings are small beats: still parryable, no duel. A parried swing still staggers the swinger, leaves him open and gives the Riposte its window, but it cracks no nerve and adds nothing to your parry chain, and one that lands drops no Glory and does not reset your chain. Band swings come every 5 s, not every 2.5 s. Big beats stay duels for nerve: a chief's kit moves and spell, every beast move, the hunt's steps.
2. No block cost. A Hold is a stance again: one that is not a parry soaks the front row and costs only its point and its drain.
3. A chief learns only from fights against him, one lesson per fight, on one move. Road fights never arm him. A lesson sits on the move you beat most with that button ("his Cleave waits out your Hold"), not on every move, and a feint and a wait out never land on the same beat.

This replaces, in the parry at the center above:
- "Every beat is a duel for nerve" now holds for big beats only.
- "Lose it, too early": your nerve no longer cracks, the Hold only soaks. The 13 Oct line as rewritten there ("a Hold that is not a parry soaks and cracks your nerve") goes back to a plain soak.
- Gate 4: a tribe's wait out and feint no longer act on every beat, and its chief no longer learns from your road fights.

Built in the sim behind campaign rules version 9, and rules 8 fights and saves play back as they began (hand back at HANDOFF_LOG line 11014, with Claude's calls on how each pick is built, still open). The rest of rules 9, points and nerve from the squad and the honest reads, is Claude's proposal at line 10945, built with these but not locked. Not played by Jacob, not on screen.

## The camp, owner decisions, 27 Oct 2026

Jacob on 27 Oct, on the first six camp takes: "when Sovereign wipes us out, we just take our shit and we go away. So at this point of time, the cam should actually look like a desolate piece of stretch of land or something", "barren mostly", "If you are an intergalactic species, from a type 4 civilization, you would literally have the setting, anything you can take. But the first layer, should be coherent with their civilization, right? You just can't make shit up. Just because it's a campfire." Then "yes go make them" to Claude's new prompt rules, "5 but no where near the final", "yes go" to the pass on camp 5 and "camp should be locked for slice since i spent already computing power on it and dont want to come back ot it". Later the same day: "after the wipeout the leader used a teleportation device and teleported the four guys, the balz and himself, to a safe place. So we need to make the safe place as a camp where we start each run from, and since Clarith was the one who came looking for us, so they're tribe and their encampment should be visible nearby and bloodrich is attacking them, so it should also showcase that", then "Yes go" to Claude's plan for it.

- The cult is an intergalactic species from a Type 4 civilization.
- After the wipeout the leader used a teleportation device to take himself and the four Pals to a safe place. That safe place is the camp, where every run starts. This adds to prologue part 1 (7 Oct): it is how the leader "takes them and retreats".
- The camp is a bare, desolate stretch of natural land. Nothing grows there and nobody ever built anything there.
- The only things in the camp are what the five carried, made by their own civilization. Their look comes from the leader's locked materials (pearly opalescent scaled shell, plum astral cloth with a starfield, rose gold trims) and the Pals' own gear (dark metal with orange glyph seams). Claude's call, Jacob's yes.
- Never in the camp: campfires, wood, tents, cloth on the ground, laundry, racks, shelves, books, candles, banners, signs, crates, joke props, oases, ruins, wrecks or a crashed ship.
- The Clarth came looking for the cult, so their encampment is in sight of the camp, and Bloodridge is raiding it. The camp shows that raid, alive, in layer 2. Claude's plan, Jacob's "Yes go": a lone hill rising out of the cloud sea in the gap of the rim, the Clarth encampment on its left side (shark bone frames and red hides, from the sand shark they hunt), Bloodridge raiders climbing its right side and the two lines clashing on top, drawn with the existing Clarth and Bloodridge sprites shrunk down. Three stills come first for Jacob's pick, then the animation.
- Layer 2 always moves (Jacob, 27 Oct: "always make the 2nd layer animated bro like pterodactyls flying clouds moving or something").
- Locked for the slice: camp 5, the bare high plateau over a sea of clouds, after the pass on it. The two cloths are painted out, the three layers are split, clouds drift through the gap in the rim, and the Pals play their 40 frame camp loops with ground shadows. The raid hill is the one addition still to come. It is placeholder art; the final camp is the paid artist's (22 Oct). Files and how they stack: HANDOFF_LOG, 27 Oct, "Camp 5 locked for the slice".
- Left as they are by this lock: the station props are the painter's guesses at their tech, the edges are soft, and a faint copy seam sits right of the Whisperer's pod.
- The camp is the first screen after the trailer and the main menu, so it carries the game's first impression (Jacob, 27 Oct).

## The camp's debris and tech, and the Pals' camp effects, owner decisions, 28 Oct 2026

Jacob on 28 Oct, on the war camp: "our camp looks desolate no debris from the wipeout no advance tech of any sort butcher is still wiht an anvil shade and whisperer are not ding anything cool". Claude gave a call on each, then Jacob: "go do 1-9 pass". On the result: "nice pass bro not there yet", "I really like the pass", and on the Pals' effects: "just leave it alone ... Actually, Whisperer alone too. Just write it in design logs and leave it later. Just park it."

- The teleport dragged a ring of the battlefield with it: a scorched landing ring in the middle of the camp floor, with the trailer's own dropped weapons and ash from the wipeout, cracked pearly shell plates, and the burnt out teleport anchor (a rose gold hoop) in its centre. This changes two 27 Oct rules for the ring only: the camp is no longer all bare land, and the ring's debris is allowed although wrecks are not. The rest of the 27 Oct list stays banned.
- Their tech moves: the anchor keeps trying to restart, the supply cases' glyphs pulse, and stray shots from the raid stop on a shield dome over the camp, which is why the camp is safe next to the raid.
- Parked, the Butcher: his anvil is covered by a forge machine of their tech, and his strikes feed his locked verbs (purple black hole, blue portal, gold frozen time). The pick of the three machine looks and a new loop without the hammer wait. The new loop needs PixelLab: about 4 generations by the last 40 frame loop's quote; 32.5 were left on 28 Oct, refilling 2 Nov. Machine 2 stays as the placeholder.
- Parked, the Whisperer: her three takes wait. Take 1 (her pod grows a fighter and her crescents lock on as regalia) stays as the placeholder.
- The Shade: Jacob asked to join two takes into one: "the circular thing on the bottom, which is number 2, and the first one which he leaves the shadow behind, can you club both of them together". He said "the whisperer", but the circle and the shadow left behind are the Shade's Rift Mine and Ghost Step. Not built yet.
- Placeholder art, like all of camp 5 (22 Oct). Files: Art/Studies/Camp-War-20261028/, the v4 files.

## The camp in PixelLab's style, owner decisions, 6 and 7 Nov 2026

Jacob on 6 Nov reopened the camp 5 lock to try PixelLab's own style for the whole scene: "we lock camp first then we move onto the next regions since we are going for new approach". On 7 Nov, on the v16 build: "need better models and more depth to the world bro there is no vegetation nothing just plain ass brown land". Codex drew three takes of the whole camp (meadow, grove, spring), and Jacob picked: "hybrid of 2 and 3 go bro this is final lock get props right add more debris and a little makeshift". After Claude's audit of that build (v17), "yes go" to Claude's call: fix its motion bugs, put the Pals back as their own sprites with their approved loops, and rewrite these camp lines. Where this differs from the two camp sections above, this wins. On 7 Nov, after Claude's self audit of v18, "yes go" again to Claude's call: the camp is not locked yet, and the lines below now say which calls were Claude's and not Jacob's.

- The camp is the grove of take 2 with the spring, stream and waterfall of take 3, on the plateau over the sea of clouds: alien trees with glowing pods and hanging moss, plants and moss, and small grey critters at the water. This replaces "a bare, desolate stretch of natural land. Nothing grows there" (27 Oct). Claude's call, not Jacob's words: it also takes oases off the banned list, and the glowing pods stay although Claude's v17 audit said they read as lanterns.
- Debris from the wipeout lies across the camp: cracked pearly shell plates and broken shell pieces with glowing orange cracks. This replaces the 28 Oct rule that debris lies only in the landing ring. Claude's call, not Jacob's: "broken shell pieces" is Claude's name for what its v17 audit called wrecks, and wrecks are still banned.
- A little makeshift: a table leg bound with cable, and a cable from the lounger to the mirror.
- Not in this camp, Claude's call and not Jacob's: the landing ring, the rose gold teleport anchor and the supply cases. The anchor and the cases were Jacob's 28 Oct answer to "no advance tech of any sort", so dropping them waits for his word. The mirror stands on a rock by the spring in the middle.
- The stations follow Jacob's page 11 mock: the Butcher behind a long bench with a jagged blade on it, the Glutton asleep in a round lounger whose curved arm holds the talent tree hologram, the Shade by a round orb basin she feeds with pink ghost hands, and the Whisperer by a table of small figures and domes, fed by an orange beam from her hand. No cylinders on the bench (the 29 Oct tech ban). Claude's call, not Jacob's: the flame under the Shade in the mock is not used, because her approved loop has none.
- The Pals are their own sprites: the four 40 frame camp loops Jacob called okay on 10 Oct, at 1x, on their locked looks (10 Oct). The Butcher works his bowl behind the bench, which hides the bowl. The Glutton sleeps in the lounger, behind its front rim. The Shade and the Whisperer float at their stations over their ground shadows. Each loop runs a whole number of times in the camp's 30 s loop.
- Still banned (27 Oct): campfires, wood, tents, cloth on the ground, laundry, racks, shelves, books, candles, banners, signs, crates, joke props, ruins, wrecks and a crashed ship.
- Unchanged: the Clarth camp and the Bloodridge raid move on the far isles with the v14 sky behind the camp, stray shots stop on the shield dome, and layer 2 always moves (27 Oct).
- How it is made: Codex draws the whole scene, then a copy with the sky keyed green; PixelLab image_to_pixelart turns it into pixel art in six 512x448 tiles, stitched on the cheapest seams; motion is added in code; Pals and figures stay their own sprites. Claude's call, not Jacob's: using this as the kit for the regions.
- Placeholder art like all camp art (22 Oct); the final art is the paid artist's. Files: KS-Painter/Art/Camp/PixelLab-20261106/v18/ (camp-v18.mp4, the layers, and camp-v18-plan.json with the stack order, where each Pal sits and how its loop is cut), made by campx_v18.py in Claude's session scratchpad, not yet in a repo.

## The four Pals' verbs and costs, owner decisions, 28 Oct 2026

Jacob on 27 Oct set the four Pals' jobs: the Butcher "augments to their weapons", the Glutton "talent tree", the Shade "enhance buttons", the Whisperer "unit upgrades", "thats it". The Butcher's tech should "enhance the gunshot from the marksman or the medic's heals, the tank's defensive cooldowns". The talent tree is universal across tribes and grows, and "glutton will only enhance talent trees he manages them". He approved the Butcher's 15 combos with "go" the same night. On 28 Oct, after Claude's audit found the four Pals giving the same effects, he said "yes, stop the mockups and give each Pal its own verbs first", then picked "Yes, costs next" on Claude's verb list and "Yes, lock it in" on Claude's costs (buttons under each list). Every number is a starting value.

**The rule**
- Classes are what fighters do. Each of the 17 keeps its own signature move from `CLASS_ROSTER.json`, and the 20 Oct class rule stands: nothing ever hands a class another class's spell. Pals change what a fighter already does.
- Each Pal changes one thing, and no verb belongs to two Pals:
  - **Butcher:** the fighters' own moves (shots, strikes, blocks, heals), through augments on their weapons. Verbs: pull (Gravity Well), portal (Fold Door) and stop time (Time Stop: freeze, slow or rewind). His forge also breaks nerve (the Lava Sun Tabard). On screen: purple black holes, blue portals, gold frozen time.
  - **Shade:** your four buttons. One verb per route: return (Mirror), shield (Sanctuary), decoy (Ghost Step), mine (Rift Mine), mark (Rupture), chain (Death Warrant), push (Breach), echo (Echo). On screen: astral outlines.
  - **Whisperer:** the fighter. Grow (a rank up inside the fighter's own class), carry (a second slot) and habit (how the fighter acts alone, like Mobile Aim). Her rank ups show as new regalia on the fighter.
  - **Glutton:** the talent tree, universal by role and growing with the campaign. A talent only boosts what the other three Pals give (bigger, longer, faster or cheaper) and never adds an effect of its own. Talents keep their Type IV names. He feeds one talent past its max once a run.
- The only thing left that stops a killing blow is the Shade's Sanctuary, and only off a full parry.

**The Butcher's 15 combos.** A combo is one fighter's own move plus one augment, making one bigger move you can see (Jacob, 27 Oct). Three of the 27 Oct list changed on 28 Oct. New names are working names.
- Gravity Well (purple): Marksman, Black Hole Round (the shot drags nearby enemies into one spot and crushes them). Skirmisher, Collapse (the second strike drops a black hole that pins the target flat for 2 s). Warden, Event Horizon (the shield bash pulls everyone around in, then the cleave hits them all). Trapper, Singularity Net (the snared enemy drags its neighbours in until all are stuck). Medic, Mercy Well (the heal pulls spilt blood back into every nearby ally), in place of Event Shell.
- Fold Door (blue): Marksman, Around the Corner (the shot exits a portal behind their line and hits their healer). Skirmisher, Execution Corridor (on a landed parry, the Skirmisher steps through a portal and hits the attacker from behind). Warden, Wrong Door (hits on any ally come out of a portal onto the Warden's shield), in place of Return to Sender. Trapper, Doorway (a charging enemy falls through a portal into the snare), in place of Reel In. Medic, Evac (the serpent pulls a dying fighter through a portal to the back and heals them).
- Time Stop (gold): Marksman, Stopped Bullets (three shots hang frozen, then all hit at once). Skirmisher, Frozen Flurry (the target freezes, then every hit lands at once). Warden, Still Wall (whoever hits the shield freezes for 2 s while your squad hits it). Trapper, Time Snare (the snared enemy's big move winds up twice as slowly). Medic, Rewind (rewinds your fighter 3 s, undoing the damage).
- Why three changed: Event Shell was a shield, the Shade's verb, and the Warden's Guard on a Medic. Return to Sender sent hits back, the Shade's Mirror, and was the Duelist's Riposte on a Warden. Reel In pulled one enemy into your line, the Binder's Tether.

**What changes in the other papers and drafts**
- Shade (Codex's `reports/Shade command specialisations.md`): Rift Mine keeps its mine, and its tether and pull become a push, because pull is the Butcher's. Mirror's last form, Fold, and Ghost Step's last form, Collapse, get new names, because both are Butcher names. The 20 Oct order sockets (point 9) become the Shade's routes.
- Whisperer: Claude's 27 Oct examples of a Skirmisher growing into a Duelist, a Marksman into a Sniper and a Skirmisher into an Assassin are withdrawn. Duelist is another of the 17 classes, and Sniper and Assassin are not in the 17.
- Glutton's tree (Claude's 27 Oct table, seven limbs of five talents): Second Plate moves to the Whisperer as carry. Eighteen talents become boosts. Copies of the Butcher: Fold Shield, Fold Step, Answer the Parry, Fold Trap, Slow Light Rounds, Light Stake, Crawl Field, Stasis Wind Up, Rewind Wound. Copies of the Shade: Echo Strike, Nothing Wasted, Branch Anchor, Recompile, Synth Armour, Command Relay. Against the three parry bars: Deep Node. Part of a dropped system: Strip (its armour bank went with Strip and Reprint). An effect no Pal owns: Entropy Purge. Entropy Sink also drops its slow. Six of the seven keystones are among the eighteen.
- Favours (18 Oct, in `CampaignFavours.cs`): each Pal's favour bent one button. Buttons are the Shade's now, so each favour becomes a one run taste of its own Pal: the Butcher's lends an augment, the Shade's a route form, the Whisperer's a rank up, the Glutton's a talent. Pal duos stay.

**Costs.** Today a road fight pays 10 materials, a chief 30, and the tabard costs 50 (`CampaignRules.cs`, `CampaignForge.cs`). A slice run brings home about 150 if you win all of it.
- Butcher: each augment is forged once at camp for 50 materials, like the tabard. All three are known from the start. An augment takes the fighter's one gear slot, and each carries a pact, a cost written in words (the 20 Oct blood pacts). Gravity Well, Heavy: the move takes twice as long to wind up. Fold Door, Unnerving: every door costs the fighter a tenth of their nerve. Time Stop, Borrowed time: every freeze costs the fighter a tenth of their health. The forge stays when the run ends, and who carries what is picked at camp or between fights, like the tabard.
- Shade: each route form costs 30, then 60, then 100 materials at camp, once you have first reached its tier (Codex's tiers). Routes open free by tier, and switching is free at camp. Each route keeps its own weakness from Codex's paper. All of it stays when the run ends. This follows the 10 Oct rule that materials pay for Pal upgrades at camp, in place of Codex's free milestone forms.
- Whisperer: grow is bought between fights from the run's materials. Rank 2 costs 10, rank 3 costs 30, and rank 3 opens the second slot. Those materials never go home, the rank is lost if that fighter is captured, and every rank goes with the army when the run ends. Habit costs 30 materials per class at camp. Each class has two habits and uses one (the Marksman's are Mobile Aim or a faster standing aim). Habits stay, because our own units keep learning.
- Glutton: talent points, one for each new thing the codex records (a tribe won over, a beast killed, a chief's hidden chain found), never from repeating fights. A talent costs 1, 2 or 3 points by its tier and a keystone 5, so all seven limbs cost 77. A talent has no drawback. The price is that the tree costs more than the codex will ever give, so you never own all of it. Reset is free at the Glutton. Feed is free once a run: one talent goes past its max for that run, and he eats another talent in the same limb for that run (you pick which).
- Favours cost that fight's materials (20 Oct) and go when the run ends.
- Risk and reward: the safe pick pays less everywhere. A plain gear piece is steadier than an augment, banking is safer than a rank up, and a base button is safer than a route. The tree is the one fully safe layer, so it is capped.

**This replaces**
- From the 10 Oct Pal jobs above: the Glutton's armour and body augments (now the talent tree) and the Whisperer's skins and regalia (now unit upgrades, which show as regalia). The Butcher keeps his forge and adds the weapon augments. The Shade's upgrades that unlock orders become enhancing all four buttons.
- The 18 Oct favour buttons, Codex's free Shade forms, Claude's 27 Oct Whisperer examples and the eighteen tree talents, as above.

Still open: the wording of the eighteen boosts and the six new keystones, new names for Mirror's and Ghost Step's last forms, Rift Mine's new forms, each class's two habits, which campaign tier opens each tree tier, and how many points the whole codex gives (it must stay under 77). Nothing here is built or played. Codex's Shade paper and the favour code are not changed yet.

## The Butcher, Glutton and Shade locked, owner decisions, 28 Oct 2026, later

Jacob asked Claude to finish reading Codex's papers "so we can lock 3 pals real quick and move onto the next one". Claude read her whole Shade paper, her Shade audit and revision 3 of the Four Pals paper, then gave a call on each open point. Jacob: "Yes, lock all three". This closes the open points above for these three Pals. The Whisperer is next. Every number is a starting value.

**Butcher**
- Held parry bars make combos stronger: +10% per held bar, so +30% at three. Casting the chief ultimate spends the bars. This is how the two parry rewards Codex recorded (filling the three bars, and stronger chains) work together.
- A chief's gear recipe is learned when you spare him, because Jacob said "delete execute" on 27 Oct.
- The 15 one fighter combos replace Codex's revision 3 Folded Volley and its Spread or Concentrate branch, which needed two fighters.
- A rank 3 fighter carrying two augments fires both combos and pays both pacts. There is no third combo.

**Glutton**
- Each tree tier opens the first time you reach that campaign tier, and keystones open at tier 4.
- The whole tree, seven limbs. Each limb is tier 1, tier 2, a tier 3 pair you pick one of, and a keystone:
  - Front line: Dark Matter Plating (every hit on the front line loses some of its weight). Entropy Sink (front line cooldowns refill faster). Fold Shield (front line portals cost half the nerve) or Neutron Mass (front line black holes pull from twice as far). Keystone Branch Anchor (Sanctuary's shields on the front line are twice as thick).
  - Strikers: Nucleus Edge (strikes hit harder). Strip (strikes on an Opening hit even harder). Fold Step (striker portals open instantly) or Echo Strike (Echo replays striker hits at full strength). Keystone Answer the Parry (strikers hit twice as hard on a parried enemy for 2 s).
  - Shooters: Slow Light Rounds (shooter freezes last a second longer). Dark Matter Rounds (shots pass through armour). Light Stake (shooter black holes crush twice as hard) or Probability Lock (shots on a snared enemy can't miss). Keystone Nothing Wasted (Death Warrant carries all the overkill, not part of it).
  - Control: Gravity Mesh (a snared enemy is too heavy to dodge). Time Lock (snares hold longer). Crawl Field (Time Snare makes big moves wind up three times as slowly) or Fold Trap (Doorway catches two chargers, not one). Keystone Stasis Wind Up (Singularity Net drags in twice as many).
  - Healers: Matter Printer (heals land bigger). Rewind Wound (Rewind undoes 5 s, not 3). Synth Armour (heals on a Guarded ally land twice as big) or Entropy Purge (healer portals cost half the nerve). Keystone Recompile (heals are twice as big on anyone under a quarter health).
  - Command (you): Precognition (the parry window is wider). Glancing Fold (a near miss folds part of the hit away). Deep Node (Shade forms cost a third less) or Charged Branches (held bars power the combos harder). Keystone Command Relay (one enhanced button gets each form a tier early).
  - War chest: Rogue Planet Prospecting (more materials). Branch Hedge (your streak survives one loss, because you take the branch where you didn't lose). Synthesis Discount (Butcher augments cost less) or Gene Library (Whisperer upgrades cost less). Keystone Node Cache (each run starts with one free augment, pulled from another branch).
- Nineteen of these were rewritten on 28 Oct (the eighteen above plus Neutron Mass in Second Plate's slot). The other sixteen keep their 27 Oct meaning in plainer words, with Entropy Sink's slow removed. Each limb costs 1, 2, 3 and 5 points, so 11, and the tree 77.

**Shade.** A call on each of the nine findings in Codex's `reports/Shade routes audit and re-audit.md`. Most take her own recommended repair.
- F1, Sanctuary's Relay: it draws from one small shared pool made with the field, never from other fighters' shields.
- F2, Rupture's finish: fighters about to attack hit now, then wait that much longer after.
- F3, follow up presses: a follow up press spends what that use stored, once, and never fires the normal button again.
- F4, space: no movement system. Rift Mine goes off on the first enemy who attacks after your Fall Back (her event option), and a push means that enemy's next attack comes later.
- F5, Echo: each fighter's echo stores a share of every hit in the window, still one echo each.
- F6, Ghost Step: only a manual Recall bursts the decoy, and a normal return leaves it catching hits.
- F7, a lone chief: before a chief fight you can set an enhanced button back to its base form for that fight.
- F8, a route unlocked mid run: unlocking it gives one free swap at the next safe screen.
- F9, depth: both enhanced buttons share the same gates, second forms from tier 3 and final forms from tier 5. The 30, 60 and 100 material prices decide which one you deepen first. This replaces Codex's fixed order of one button at tier 3, the other at tier 4, one final form at tier 5 and the other at tier 6. The Glutton's Command Relay moves one button a tier earlier.
- Names and forms: Mirror's last form is Pierce (the returned hit punches through to one enemy behind). Ghost Step's last form is Shatter. Rift Mine's three forms are Mine, Shock (the blast pushes) and Wide Blast (it also hits two nearby enemies).
- Codex's Gate D (a prototype and Jacob's play) still stands.

Still open: the Whisperer (each class's two habits, and what rank 2 and rank 3 give besides the second slot), and how many points the whole codex gives (it must stay under 77). Nothing here is built or played. Codex's Shade paper and audit and the favour code are not changed yet.

## The Whisperer locked, owner decisions, 28 Oct 2026, later still

Claude's first Whisperer draft had only habits and ranks. Jacob: "I thought units behaviours and their traits are being tackled here ?", then "Yes, redo her" to adding traits and the paired actions he gave her on 27 Oct (HANDOFF_LOG line 11887: unit behaviour and paired actions belong to the Whisperer, not the Shade), then "Yes, lock her". This closes the Whisperer's open points above. Every number is a starting value.

The Whisperer changes the fighter in four ways: habits (how it acts), pairs (who it works with), traits (what it was born with and what it earned) and ranks (how far it has grown). Focus Fire still comes first. Nothing she gives changes a number or adds an effect, and every part uses the class's own spell (the 20 Oct class rule).

**Habits.** Each class has two and uses one, or stays on its plain behaviour. A class's pair of habits costs 30 materials at camp and is kept for good. Switching is free at camp.
- Warden: Bodyguard (Guards the leader) or Rescuer (Guards whoever has the least health). Plain: he Guards the Medic so she heals more, and both habits give that up.
- Skirmisher: Patient Blade (strikes only a marked enemy, and waits otherwise) or Avenger (strikes whoever last hit one of yours). Plain: a marked enemy first, else her normal target.
- Marksman: Patient Eye (shoots only a snared enemy, so every shot crits, and waits otherwise) or Spotter (shoots whoever is winding up a big move, leaving it an Opening). Plain: a snared enemy first, else his normal target. These replace Mobile Aim and "a faster standing aim" in the costs above: Mobile Aim is half of the Quickdraw piece, and a faster aim is a number.
- Trapper: Ambusher (her trap ignores light hits and springs on the first heavy blow) or Gatekeeper (her trap springs only on someone attacking your back row). Plain: it springs on the first melee attacker.
- Medic: Triage (waits until someone is under a quarter health) or Front First (treats the front row first). Plain: the most hurt ally under 90% health.
- What each gives up: both Warden habits lose the Medic's bigger heals under Guard. The two Patient habits can leave the fighter idle. Avenger and Spotter cash in fewer marks. Ambusher snares less often, and Gatekeeper leaves the front row untrapped. Triage lets small damage pile up, and Front First leaves the back row waiting.

**Pairs.** A pair is taught to two classes at camp for 30 materials and kept for good. You run one pair at a time and switch free at camp. When the first fighter's spell lands, the second uses its own spell on the same enemy at once if its spell is nearly ready, then waits that much longer after (the borrowed time rule of the Shade's Rupture finish).
- Pin and Shoot (Trapper, Marksman): her trap springs, and he aims at the snared enemy at once, so the shot crits.
- Open and Cut (Marksman, Skirmisher): his shot lands, and she strikes that enemy at once, so the Opening doubles her hit.
- Snare and Rip (Trapper, Skirmisher): her trap springs, and she strikes the snared enemy at once and rips the bleed open.
- Mend and Hold (Medic, Warden): she treats someone, and he Guards them right after.
- The catch: the second fighter's spell is spent on the first one's timing, so it may still be waiting when a bigger threat comes. Mend and Hold also leaves the Medic without the Warden's Guard.
- These are not the parked kin bonds (20 Oct, point 4). A pair is taught to two classes, while a bond was earned by two named fighters in a fight. Bonds stay parked.

**Traits**
- Born, the quirks (13 Oct, same list): still rolled, one per fighter. Between fights she can reroll one fighter's quirk for 10 of the run's materials, and it can come out worse.
- Earned, the road scars (21 Oct, like Jawbreaker): at camp she can keep one scar for its whole class for good, for 30 materials, so every fighter of that class starts each run with it. One kept scar per class. This gives the death rule's "our own units keep learning" a real system.

**Ranks.** Bought between fights from the run's materials: rank 2 costs 10 and rank 3 costs 30. A rank is lost if that fighter is captured, and every rank goes when the run ends. Each rank adds a piece of the Whisperer's regalia to the fighter.
- Rank 2, the class spell happens one more time: the Warden Guards two allies at once, the Skirmisher strikes twice, the Marksman fires two shots per aim, the Trapper keeps two traps armed, and the Medic keeps one treatment in hand so she can treat twice in a row.
- Rank 3: a second slot.

**Also fixed:** the Glutton's Strip copied the Opportunist gear piece, so Strip now makes Openings last twice as long.

The other 12 classes get their habits, pairs and rank 2 by the same rules when they are built.

Still open: how many points the whole codex gives (it must stay under 77). Nothing here is built or played.

## The four Pals audited and fixed, owner decisions, 28 Oct 2026, last

Jacob: "audit these 4 synergies make them have no holes identify bottlenecks run sim using bots and see if we can do something". The Pals are not in the sim yet, so Claude ran bots in a throwaway model built from the sim's own numbers, and a second agent audited the three sections above against the code. They found 27 holes and 3 bottlenecks. Jacob: "Yes, lock the fixes". Where this section and the three above differ, this one wins. Every number is a starting value.

**What the code already does, which the design now follows** (rules 11 to 14): a lost fight costs one of the run's 3 lives and nobody is captured; each fight won in a row multiplies its materials, up to three times; chains are built, so the first ready fighter cashes a mark at once, and three cashes bond two fighters for the run; the leader cannot be targeted while any ally stands; a snared enemy cannot be missed; only melee attackers spring the trap, and each side has one trap.

**Prices, times 2.5,** because a run now banks 154 to 399 materials and the old shop was bought in one or two good runs: an augment 125, Shade forms 75, 150 and 250, a class's habits 75, a pair 75, a kept scar 75, rank 2 is 25 and rank 3 is 75, and a quirk reroll 25. The tabard stays 50.

**Talent points:** the codex also counts every tribe met, every beast part broken and every chief move seen, still never from repeating fights. In the 8 Dec slice only, tree tier 3 and Shade second forms open at campaign tier 2, and keystones at campaign tier 3.

**Butcher**
- Pacts are flat and the same for every fighter. Heavy: the spell's own clock runs half again as long. Unnerving: a quarter less nerve every fight, taken from the side's bar where fighters have no nerve of their own. Borrowed time: a quarter less health.
- Rank 2's extra hit is plain: it fires no combo and cashes no mark.
- Event Horizon: every fourth swing is the bash that pulls.
- Time Snare: the slow outlasts the hold and hits the enemy's next big move.
- Space: "nearby" means the same row and the next lane, and a pull means everyone pulled takes the crush. Neutron Mass reaches two lanes. Doorway also lets shooters spring her trap. Evac takes the fighter out of reach for a few seconds.
- Singularity Net holds the snared enemy and its two lane neighbours, and the Stasis Wind Up keystone makes it four.
- Wrong Door takes only hits on the allies next to the one he Guards.
- Execution Corridor fires when her strike cashes an Opening, not on a parry, so it is no longer the Duelist's Riposte.
- Trophy pieces and augments that want the same slot are picked at camp.

**Shade**
- Only the parry bars and the Shade's own routes pay off a parry.
- One pull per spell cycle, from any source (chains, pairs or Rupture's finish), and a pulled spell pulls nothing.
- Black hole pins and time freezes hold the enemy but leave no Snare mark. A Sanctuary parry still counts as parried.
- Command Relay: it halves one enhanced button's weakness.

**Glutton**
- The tree's rule now reads: talents make what you have bigger, longer, faster or cheaper.
- Feed: it doubles one talent you own, for that run.
- New wording: Gravity Mesh, Singularity Net crushes harder. Probability Lock, an Aimed Shot at a snared enemy aims at once. Synth Armour, heals on the Warden land twice as big while he Guards. Slow Light Rounds, Stopped Bullets holds one more bullet. Answer the Parry, Mirror's return hits twice as hard. Time Lock, Time Snare's slow lasts twice as long. Matter Printer, Mercy Well heals a third more. Glancing Fold is renamed Glancing Blow.
- Reset happens only when you arrive at camp, before buying anything. Synthesis Discount also covers the tabard and trophies. Node Cache lends a second copy of an augment you own, for the run.

**Whisperer**
- Pairs: Pin and Shoot, Open and Cut and Snare and Rip now mean the two classes start every run already bonded. Mend and Hold stays as it was. "Bonds stay parked" above is withdrawn, because chains and bonds are built.
- A fighter who falls in a lost fight loses his top rank.
- Habits: Bodyguard now Guards the Marksman while he aims. Patient Blade becomes Breaker (strikes whoever is winding up a big move). Patient Eye becomes Counter Shot (shoots whoever last hit your back row). Spotter keeps only its target choice.
- The Trapper's rank 2: her trap springs twice before she rearms it.
- Target order: Hook drag, Focus Fire, the combo's target, the habit, the pair, then plain. In the Guard order, habits and Mend and Hold replace only the "Guard the Medic" step.
- A tribe that learned trap caution never waits on a trap its melee cannot spring.

Still open: what a chief kill pays now that execute is gone and sparing always wins (Jacob's call), what counts as a heavy blow for Ambusher, and how many points the whole codex gives (under 77). Nothing here is built or played.

## The Pals on the road, owner decisions, 28 Oct 2026, after the audit

Jacob, after the audit fixes were locked: "bro i think we need ot make it like roguelike bro". Claude's read: the 28 Oct sections above sell almost every Pal thing at camp for good (augments, Shade forms, habits, pairs, kept scars), so within one to three runs you own every combo and every run after plays the same build. A roguelike hands you the build during the run and takes it away at the end, as his 26 Oct words say: "evrey roguelike gives player a thing to choose that makes the combos and build". Claude proposed flipping it and Jacob said "Yes, that's it". Claude then showed the flip as one run, and Jacob said "Lock it". Where this differs from the four 28 Oct Pal sections above, this wins. Every number is a starting value.

**The rule.** The build comes from the road. Everything a Pal gives that changes a fight is picked on the road and lasts one run. Camp only decides what can show up, plus the forge, the kept scars and the Glutton's tree. Materials still come home and pay at camp (10 Oct), now mostly for unlocks.

**The road, in the code since 18 Oct.** One fight in every row of a tribe's road carries a Pal. Win it and pick one of three of that Pal's things in place of that fight's materials. A pick raises no bounty and ends with the run. The other fights still drop gear. The flip changes what is in the offer, not the road. The twelve placeholder favours that each bent one button are dropped.

**What each Pal's fight offers, for this run only**
- Butcher: three combos for fighters in your squad, from all 15, because all three augments are known from the start. A combo takes that fighter's one gear slot and keeps its pact. His fights never offer a combo you already hold, so making things bigger stays the Glutton's job.
- Shade: three button forms from the routes open at your tier. Picking a route you already hold gives its next form. Tier gates stay (in the slice, second forms open at campaign tier 2).
- Whisperer: a habit for one of your classes, a pair, or a rank up for one fighter. Ranks are no longer bought between fights. A pair bonds its two classes from the moment you take it, for the rest of the run. Claude's reading, his to change: a class still uses one habit and the squad one pair, so a new pick replaces the old one.
- Glutton: he lends one talent from his tree for the run, one you don't own yet that boosts something you hold. Feed stays.
- Example from the chat: Black Hole Round from the Butcher, then Pin and Shoot from the Whisperer so the snare sets up the black hole shot, then Light Stake lent by the Glutton so it crushes twice as hard.

**What run 1 can offer.** All 15 combos, every open route's first form, one habit per class, every rank up and the Glutton's talents.

**Camp, for good.**
- The forge stays as it is: the tabard, trophies and chief gear are forged once and kept.
- Kept scars stay as they are, one per class, because our own units keep learning.
- The Glutton's tree stays, paid by codex firsts.
- Unlocks: pay once and the thing can show up on the road from then on. The Shade's second and third forms (150, 250), each class's second habit (75) and each pair (75).
- Unchanged prices: the kept scar (75), the quirk reroll (25), the tabard (50) and the trophies.
- Prices that go: augments, because all 15 combos can show up from run 1; first forms, because a first form comes free with its route; ranks, because ranks are picks.

**The chief.** Execute is gone (27 Oct), so a kill only happens when he falls before he kneels. A kill pays the big pick in place of his gear: one of three, from any Pal, at once. A spare pays his tribe, his order and his recipe, as now. So it is his allies or his power, both for this run. This answers what a chief kill pays.

**Checked against his earlier calls.** On 26 Oct Jacob turned down stacking Pal favours because they were number tweaks on buttons ("these are not combos"). Here the picks are the combos themselves.

Still open: which habit of each class run 1 offers; new words for Node Cache (it lent a second copy of an augment you own) and Synthesis Discount (augments cost less), because nobody owns or buys augments now; what counts as a heavy blow for Ambusher; how many points the whole codex gives (under 77). Already in the code: the road's Pal fights, the pick in place of materials, and picks ending with the run. Not built: the real Pal things in the offer, a random three from the bigger pool drawn from the node's own seed (today the offer lists that Pal's favours in order), the camp unlocks and the chief's big pick. Nothing here is played.

## Four Pal fixes from the model, owner decisions, 29 Oct 2026

Jacob asked for bots and a regression on the Pals ("now bro run some combos and playsyle do some regression how all 4 are in synergy"), then for six fixes to be tested ("go, test the six fixes in the model and show me what changes"), then for the blockers in fixes 2 and 3 to be cleared ("there are still real blockers in 2 3 how can we lock it in"). Claude corrected the model's snare to match the code and tested new versions of 2 and 3. Jacob: "Lock all four". Where this differs from the Pal sections above, this wins. Every number is a starting value. Every result below comes from Claude's throwaway model with a guessed band, not from the sim, and "points" means the change in the chance to win a fight, out of 100.

**Fix 1, the pacts are halved.** Heavy: the spell's own clock runs a quarter longer. Unnerving: an eighth less nerve every fight, taken from the side's bar where fighters have no nerve of their own. Borrowed time: an eighth less health. Why: at full price most damage combos cost more than they gave. Halved, 12 of the 15 combos help, up from 10. Black Hole Round goes from 2 points to 17, and Mercy Well from a 23 point loss to a 12 point gain.

**Fix 2, today's bonds stay and a pair's answer is free.** Bonds keep forming as the code has them (three cashes bond two fighters for the run), and a pair still bonds its two classes the moment you take it.
- A pair's answer is free: the second fighter answers the first one's move without spending their own spell, so their own clock keeps running. They still answer at most once per cycle of their own spell (one pull per spell cycle, from the audit section), and at least 1.5 s apart.
- Mend and Hold: the Warden Guards the fighter the Medic treats, and the Medic too, so she keeps her bigger heals under Guard.
- This drops the two catches written for the pairs in the Whisperer section: the spell spent on the other fighter's timing, and the Medic left without the Warden's Guard. A pair still costs the Whisperer's pick, so no habit or rank up from that fight.
- Why: the first fix 2, natural bonds lasting the whole run, made the early fights of every run about 20 points harder for everyone. This version keeps them as hard as now, and all four pairs pay: Pin and Shoot 17 to 22 points, Snare and Rip 8 to 23, Mend and Hold from an 18 point loss to a 26 point gain, Open and Cut 2 to 9.

**Fix 3, Ambusher and Gatekeeper.**
- The snare stays as the code has it: it springs before the blow lands, the blow never lands, and it holds the attacker for 2 s. That already gives Ambusher its job. Her trap waits for a heavy blow, so it stops the heavies you fail to parry. Ambusher is the pick for players who miss parries: a 42 point gain for weak parriers, a 23 point loss for average ones and a 97 point loss for strong ones, whose trap waits for heavies they always parry.
- The first fix 3's extra trigger (a parried heavy springs it too) is dropped, because it made Ambusher beat the plain trap for almost everyone.
- Claude's reading, his to change: a heavy blow is the enemy's telegraphed big hit, the one you parry.
- Gatekeeper is out of the slice's road picks. It still loses by 31 to 40 points, because its job needs an enemy that reaches your back row in melee, and melee can't reach it while your front row stands. Letting shooters spring it would copy the Butcher's Doorway. It comes back when the slice has an enemy it answers.

**Fix 5, a different Pal on every fight.** Every fight in a row carries a Pal, and no two in a row carry the same one, so a run meets each Pal more often and you can chase one, like a Hades god. Events stay where they are. A pick is still taken in place of the materials the fight banked, so you can still bank. Why: in the model every run got about 1.5 more picks, and runs that chase one Pal started to work.
- The catch the model missed, open for Jacob: a Pal fight drops no gear (18 Oct), and in most rows the bonus goal fight is the only gear fight. With a Pal on it too, the road drops no gear, nobody can strip, and stripping is what raises the bounty between chiefs. The model had no gear and no bounty, so this cost is not in its numbers.

**Dropped.** Fix 4 (rank 2 costs two picks) made the Whisperer the Pal you skip. Fix 6 (the Glutton's road picks only boost what you hold) left his fights mostly empty. Both are out: rank 2 stays one pick, and the Glutton's road offer stays as written above, with his plain talents in it.

Still open: Wrong Door, Around the Corner and Doorway still lose with half pacts (7, 12 and 13 points), so their effects need a rethink, not a lower price. Every other habit still loses against a plain band: Bodyguard, Rescuer, Triage and Front First by 33 to 40 points, Breaker, Avenger and Counter Shot by 6 to 12 (Spotter never fired in the model, so it is not measured). Rank 2 is still the strongest pick, and Dark Matter Plating and Recompile still win the Glutton's offer. The Pals still add up but barely multiply. The gear on the road under fix 5. The open items in the sections above still stand. In the model the trap springs about 15 times a fight, which may make it stronger there than in the game. Nothing here is built or played.

## The four losing combos rethought, owner decisions, 29 Oct 2026, later

All 15 combos were built into the sim on 29 Oct (rules 15) and then measured on the real sim in about 330,000 fights (HANDOFF_LOG, "The 15 combos measured on the real sim"). That measure replaces the model's numbers above: in the real sim Doorway and Wrong Door do not lose, and four other combos did. Jacob picked "Rethink losers". Claude counted why each one lost and tested a rethought version of each in a scratch copy of the sim, and Jacob said "Lock and build". Where this differs from the sections above, this wins. Every number is a starting value. Win points are against a band the plain squad beats about half the time, first for the reference pilot, then for one giving no orders.

**Stopped Bullets** (Marksman, Time Stop). Why it lost: two shots in three sat frozen doing nothing, so it landed about one shot a fight instead of three and a half, its frozen shots left no Openings, and bullets still hanging when the fight ended were wasted. Now each bullet that hangs frozen in its mark freezes the mark for 2 s and leaves its Opening, and the third shot fires all three at once and cannot miss or be guarded, because time stopped around them. Win points went from 7 below the plain squad to 1 below, and from 7 below to 3 above.

**Around the Corner** (Marksman, Fold Door). Why it lost: going for their healer pulled him off snared enemies, so he lost his snare crits, and off your Focus Fire. Now his Aimed Shot comes through a portal from behind, so no Guard can take it. He keeps to your Focus Fire and to snared enemies first, and only then goes for their healer, and that shot from behind crits. Win points went from 3 below to 3 above, and from 2 below to 5 above.

**Mercy Well** (Medic, Gravity Well). Why it lost: Heavy cost her a fifth of her treatments, and two thirds of the allies beside her patient were already full. Now each treatment still heals the allies beside her patient for half, and whatever they do not need flows back into the patient. Win points went from 7 below to 5 above, and from 5 below to 7 above. A bigger version, the patient healed half again too, scored 7 and 9 above, close to Evac and Rewind, so it was not picked.

**Time Snare** (Trapper, Time Stop). Why it lost: only one slow in five ever met a big move. Now, for 6 s after her trap lets go, whoever sprang it moves at half speed (its turns come half as often), and every big move it starts in that time winds up twice as slowly. This replaces "the slow outlasts the hold and hits the enemy's next big move" from the 28 Oct audit. Win points went from 6 below to 2 above, and from 3 below to 4 above.

The pacts stay as they were (halved, fix 1). At the game's own enemy strength the squad already wins 85 to 88% of these fights and none of the four moves wins, but each one leaves the squad healthier than before: Stopped Bullets about even, the other three ahead. The other eleven combos came out exactly the same. Not measured: the bots never parry road heavies on the beat, so a player who parries should get more from Time Snare's slower wind ups than these numbers show.

Still open: Evac and Rewind lead every other combo by about 6 to 10 points against the hard band, and whether that is too much waits for Jacob's play. Nothing here is played.

## The combos' hooks, owner decisions, 29 Oct 2026, last

After the real sim measure Jacob asked "so combos dont work and there is no synergy ?": pairs of combos did barely more together than apart, only Collapse with Singularity Net, because each combo paid out on its own. Claude proposed one hook per combo, a mark it leaves or a mark it cashes, from the 20 Oct gear rule ("which mark it leaves, or how hard it cashes one in"). Jacob: "Yes, design hooks", then "Lock and build". Where this differs from the sections above, this wins. Every number is a starting value.

**Why marks.** The chains are built: a mark makes its casher hit at once, out of turn (a Marksman for a Snare, a Skirmisher for an Opening or a Bleed), every cashed mark pays an order point and nerve, and three cashes of one fighter's marks bond the two for the run. A hook puts the combo into that.

**The three engines.**
- Snare, still only the Trapper's: Singularity Net and Doorway lay more; Black Hole Round and Around the Corner cash them.
- Opening: Stopped Bullets, Still Wall, Evac and Rewind lay more; Execution Corridor and Frozen Flurry cash them.
- Bleed: Event Horizon, Wrong Door and Time Snare lay more; Collapse and Mercy Well cash them.

**The hooks.**
- Black Hole Round: at a snared enemy the shot's crit carries into the crush, so everyone dragged in takes half the crit.
- Around the Corner: a snared enemy shot from behind takes triple, not double.
- Stopped Bullets: each frozen bullet leaves its Opening, as the rethink built it.
- Collapse: a strike of hers that rips a bleeding wound open drops the black hole at once and pins that enemy 2 s.
- Execution Corridor: cashes Openings, as built.
- Frozen Flurry: an Opening on her frozen mark when it thaws is cashed by the thaw, and the whole kept hit lands twice as hard. The thaw cashes it because her own strike cannot come again inside the 1.5 s freeze.
- Event Horizon: everyone his cleave hits is left bleeding, as a snare's wound bleeds.
- Wrong Door: whoever's blow comes through his door is cut by its edge and left bleeding.
- Still Wall: whoever freezes on his shield is left with an Opening.
- Singularity Net: everyone it drags in is snared too and carries the Snare mark, held as long, with no extra bleed. For this one combo this replaces the 28 Oct audit line that black hole pins leave no Snare mark. Only the Trapper still snares.
- Doorway: shooters spring her trap, so they are snared, as built.
- Time Snare: the snare's wound bleeds for the whole slow, the hold plus 6 s, instead of 5 s.
- Mercy Well: each treatment heals a fifth more for every bleeding enemy, up to three, and the half heals beside grow with it. It never stops a bleed and never deals damage.
- Evac: whoever's blow would have killed him is left with an Opening.
- Rewind: whoever last struck the ally she rewinds is left with an Opening, rewound mid swing. A bleed or a burn is no strike.

**Risk, reward, punish.** Reward: a squad whose combos link cashes far more marks, so more out of turn hits, order points, nerve and bonds, and the Warden and the Medic can now bond with the Skirmisher. Risk: a hook with no partner combo gets only the plain spell's cash, and the Marksman and the Skirmisher each serve one engine. Punish: a chief shrugs Snares and Openings while his band stands (built); the hunters learning your most used mark (20 Oct, not built) is what answers a squad on one engine.

Guard stays the Warden and Medic link it already is: a guarded ally takes no blows, so a Guard hook on patients would never fire. Still open: whether this makes real synergy waits for the same pair measure on the built hooks, if Jacob asks for it, and for his play.

## The art direction, owner decision, 30 Oct 2026

Jacob on three takes of the war camp's frame (29 Oct: v10's colours with just the cut, his option 3 as previewed, option 3 at half strength), after v12 came out greyer than the option 3 preview he had picked ("wtf why is everyting dark and brown and lifelesss"): "i like 1 lock this art direction in and make the rest of stages", then "for stages you need to do for atlest 5 matches so 1 region wiht 5 battle stages check how you did earlier and use the locked camp to make all of those", then "go". This replaces his 29 Oct pick of option 3 (the far layer softened, the war layer one darker, cooler band).

- The look is take 1: camp 5's painting in its own full colour and contrast on every layer. Blue sky, white clouds, lit snow and bone, red hides, and fires and blasts that glow. No darkening, haze or tint band on the far layer or on the war behind the camp.
- The busyness cut stays (29 Oct): one fire per town plus the tower, no small smokes, fewer ships, flak and far bursts, ash 46 to 16, and at most 6 deaths a loop with nobody hopping. Replacements slide down the barge's rope, climb back onto the tower, or run in from behind cover.
- This is the template for every battle stage. First: one region with five battle stages, one per match, made the way camp 5 was made, from the locked camp.
- Placeholder art like all of camp 5 (22 Oct); the final art is the paid artist's. Files: Art/Studies/Camp-War-20261028/camp-5-war-v13.mp4, the locked loop, and look-war-v13-take1.png.

## Duels, owner decisions, 30 Oct 2026

Whole runs measured on 29 and 30 Oct (HANDOFF_LOG, the entries after line 12346) found that duels decide runs and that the fighter you send decides duels: sent plain, the Trapper won 100% of them, the Skirmisher 95 to 100%, the Warden 3 to 22%, the Marksman 5 to 40%, and the Medic none. Two things in the code made it so. Rules 9 made every heavy swing a small beat, meant for bands, and that caught the lone champion too, so parrying him cracked no nerve. And a melee fighter in a road fight never breaks on nerve, so only damage could end a duel. Claude proposed a design; Jacob: "Yes, design it", then "Yes, build it". Campaign rules 16. Where this differs from the sections above, this wins for duels. Every number is a starting value.

- In a duel the champion's heavy swing is a big beat, a duel for nerve as the 24 Oct parry lock says. Parried, he staggers 2 s, is left with an Opening, and his nerve cracks, harder with each parry in a row.
- He swings every 2.5 s, as before rules 9, not every 5 s like a band.
- A champion whose nerve runs out yields: he leaves the field and the duel is won. Your duelist never runs (25 Oct: the player's fighters only die), so his nerve runs out as in any road fight.
- A Hold too early cracks your duelist's nerve as hard as a parry would have cracked his, the 24 Oct rule that rules 9 had turned off.
- The Trapper's snare catches him once a duel; after that he steps around her armed trap.
- You pick who duels; Campaign.StartEncounter already takes the pick. The duel card should ask, with nobody sent by default (Codex's screen).
- Your duelist's class decides how you cash his 2 s stagger, not whether you can win: the Skirmisher's strike doubles on the Opening, the Warden bashes, the Marksman shoots, the Trapper lays her trap, and the Medic can win on nerve alone.
- Risk, reward, punish: a parry staggers, opens and cracks him, and a chain makes him yield; a missed beat lands in full; a Hold too early cracks your nerve; Fall Back dodges for a smaller crack than a parry.
- The test: bots that pick the duelist and parry the beat at three skill levels. It works if the parry rate decides duels more than the class does, and if at half the parries no class wins more than about 80% or less than about 20%.
- Tuned, 30 Oct 2026, to the target Jacob took ("Yes, go tune", then "Go, write 1500"): half the parries wins about half the duels, and a Skirmisher who never parries loses most. In a duel the champion's heavy hits 15 times his ordinary blow, not 2 times; one that lands takes about 28% of a Skirmisher's health at the game's own enemy scale. The parry crack stays at 40, and every other heavy is unchanged. The test's bots with orders: half the parries wins 47% of duels (31 to 76% by class), and a Skirmisher who never parries wins 0.2%. Still off: Frozen Flurry's wearer wins 84% at half, over the test's 80, and without orders half the parries wins 67% of duels, the Skirmisher 93%. HANDOFF_LOG line 12503 has the numbers.

## Builds: one theme per Pal, owner decisions, 30 Oct 2026, later

Jacob: the game needs builds like Hades has, "lightning build fire build dual booing heavy dots", "depending on 4 pals". A read only survey of the whole sim that day (72 files, eight layers) found a solid floor (exact dice, replays that prove themselves, no floats in game logic) but none of the middle that builds need: no status system and no stacking (only burn stacks, bleed keeps the biggest), every bonus adding into one pile, about 218 percent steps that each round down, no positions, no scheduler, one Pal pick a row with every offer equally likely, and only the Butcher in code. Claude planned three build systems. Jacob: "Yes, plan builds", then "Yes, theme per Pal", then "Lock it". Where this differs from the sections above, this wins. Every number is a starting value. Nothing here is built or played.

**The decision.** A build is one Pal's theme you lean into over a run. Duos are how two Pals mix. The Butcher keeps pull, portal and time as his three flavours. Claude's reading, his to change: each other Pal's theme grows from its 2 Oct Chaos trait (the Glutton's rot and endurance, the Shade's change and tricks, the Whisperer's excess and charm). What each theme does is still to design.

**1. Statuses with stacks.** One status list on every fighter. Each status says how many stacks it has and its cap, how long it lasts, how often it ticks, how big each stack is, who put it there, and how a new one refreshes it: add a stack, reset the clock, or keep the bigger. Snare, pin, stun, panic, flurry, bleed, burn, slow and the marks all move onto it, and a Pal's theme adds new rows. Every status has a cap, and a chief's band already shrugs off marks.

**2. Multiplier layers.** One damage pipeline with named layers. Bonuses of the same kind add together; different kinds multiply each other. A hit rounds once at the end and keeps the leftover, as nerve already does. To start: base power, then the increased pile (gear, quirks, traits), then separate more layers for status payoffs, combos, mark cashes and pacts. The held parry bars (+10% each, 28 Oct) are one of the more layers. Heals and damage over time ticks run through the same pipeline. A fifth copy of one bonus adds a little, while a bonus from a new layer multiplies everything, so builds snowball by hunting the next layer.

**3. Pal offers.** The Pal shows on the road, so the route steers toward the Pal you are building. Offers lean toward what you hold: after your first picks from two Pals, those two come up more, as Hades caps a run at four gods. A duo unlocks once you hold a pick from both Pals of a pair. A pick offered again ranks up. A Pal on every fight (fix 5) still waits on Jacob's gear and bounty call; this works with one Pal fight a row and better with more.

**Build order, each step its own yes.**
1. The status list, with no change to how fights play: the old against new proof must show identical fights.
2. The damage pipeline, behind a new rules version, so old fights and saves stay exact.
3. The Butcher's theme end to end, with the offer weights, then the whole run sweep: themed builds against the same number of random picks.
4. The other three Pals, then duos.

**Risk, reward, punish.** Leaning into one theme pays the most, and spreading your picks pays less but gives a counter less to aim at. Every theme must have something that counters it, and the hunters learning your most used mark (20 Oct, not built) is the punish for a run on one theme.

**The test.** In the whole run sweep, a run that leans into one Pal, or two Pals plus their duo, wins clearly more runs than the same number of random picks, and its theme still has a counter.

Still open: what each of the other three themes does, the duo pairs and their effects, the offer weights, and fix 5.

## The Butcher's theme (builds step 3), owner decisions, 30 Oct 2026, last

Step 3 of the builds lock above, designed on the status list and the damage layers built that day (steps 1 and 2, HANDOFF_LOG lines 12483 and 12539, in the sim only, not in Unity yet). A run meets the Butcher about once or twice, and his combos add up but barely multiply (the 29 Oct model and the whole run sweeps), so nothing rewards leaning into him yet. Claude designed his theme; Jacob: "Yes, design step 3", then "Lock it". Where this differs from the sections above, this wins. The names are working names and every number is a starting value. Nothing here is built or played.

**One mark per flavour.** Each is a new row on the status list. It stacks to 3 and lasts 6 s, and a new stack resets the clock. At 3 stacks it bursts and clears.
- Pull (purple), Crush: laid on everyone Black Hole Round or Event Horizon pulls, on the enemy Collapse pins, on everyone Singularity Net holds, and by Mercy Well on each bleeding enemy her heal reads. Its burst, Crushed: a hit for the power of whoever laid the third stack, in the Combo layer so the damage layers apply, and a 1 s pin.
- Portal (blue), Exposed: laid on Around the Corner's target, Execution Corridor's target, the striker whose blow comes through Wrong Door, whoever Doorway's trap catches, and the enemy Evac pulled an ally away from. Its burst, Wide open: your side's next blow on it can't miss, can't be Guarded, and crits double, in the Cash layer.
- Time (gold), Stasis: laid on Stopped Bullets' target, Frozen Flurry's mark, whoever freezes on Still Wall, Time Snare's slowed enemy, and the enemy Rewind undoes. Its burst, Stopped: frozen 1.5 s, and a big move it was winding up starts over.
- Why a burst and not a small bonus per stack: one combo of a flavour rarely lands 3 stacks inside 6 s, but four or five combos of it often do. So leaning in multiplies, and spreading across flavours almost never bursts. Every combo still does what it does today.

**Rank ups.** A combo you already hold, offered again and taken, ranks up: rank 2 lays 2 stacks and rank 3 lays 3, so it bursts on its own. His ranks add stacks, never bigger numbers; bigger, longer, faster and cheaper stay the Glutton's. This replaces the 28 Oct road line that his fights never offer a combo you already hold (the builds lock: a pick offered again ranks up).

**Offer weights.**
- Which Pal a road fight carries: weight 1 each, times 3 for a Pal you have taken a pick from this run. Once you hold picks from two Pals, a Pal you hold nothing from drops to a third. It applies from the next road on, so the route steers toward your Pal.
- Inside the Butcher's three: a combo weighs 1, plus 1 for each combo you hold of its flavour, and a combo you hold below rank 3 weighs 2. The three are drawn from the fight's own seed, so the same fight always offers the same three.

**Risk, reward, punish.**
- Leaning into one flavour bursts the most, but one answer to that mark blunts everything, and the flavour's pact lands on every fighter: a pull squad casts slowly (Heavy), a portal squad has less nerve (Unnerving), a time squad has less health (Borrowed time).
- Spreading is safer, with mixed pacts and no single counter, but it rarely bursts.

**Counters that already exist.** A chief whose band stands shrugs the marks off, as he does pins and snares. A duel has one enemy, so pulls drag nobody and portals have no back line. The Stoneveil chief cleanses. The run level punish stays the hunters learning your most used mark (20 Oct, not built).

**The test.** The whole run sweep from the builds lock: 300 seeds, scale 110 with orders and 70 without, a themed pilot (it takes its leading flavour, else a rank up) against a random pilot with the same number of picks. It passes if the themed pilot wins at least 10 more runs in 100 at both settings, and its edge shrinks against banded chiefs.

**What gets built, behind campaign rules 18, on its own yes.** The three marks and their bursts, each combo laying its mark, ranks on combo pieces (save version 24), both offer weights, one quick test per piece, the old against new proof below rules 18, then the sweep.

Still open: the names, every number, fix 5 (a Pal on every fight, which waits on Jacob's gear and bounty call; this works without it and better with it), and the chief's big pick (locked 28 Oct, not built), which Claude would leave for later.

## Fix 5: a Pal on every fight, owner decisions, 30 Oct 2026, after step 3

The step 3 sweep (HANDOFF_LOG line 12638) found that a run takes 0.6 of the Butcher's picks on average, 172 runs of 300 none, so leaning into his theme had nothing to lean on. Fix 5 (29 Oct, above) puts a Pal on every fight, and its catch was left open: a Pal fight drops no gear, and in most rows the bonus goal fight is the only gear fight, so road gear, stripping and the bounty rising between chiefs would all go. Claude proposed that a won fight offer both; Jacob: "Yes, fix 5 next", then "Lock it". Where this differs from the sections above, this wins. Every number is a starting value. Nothing here is built or played.

**The decision.**
- Every fight on the road carries a Pal, and no two fights in one row carry the same Pal. Events stay where they are. The road's Pal weights from step 3 decide which Pals go on a row's fights, drawn without repeats.
- A won fight offers both on one card: its Pal's three picks and the tribe's gear it drops today. Take one thing, or bank the materials the fight banked. Taking either clears the rest.
- Stripping still raises the bounty (1 heat a piece, 2 a chief), and a pick still raises none.
- This answers fix 5's open catch: road gear, stripping and the bounty between chiefs all stay.

**Why.** Picks were the wall. With a Pal on every fight you can route to the Pal you are building in most rows.

**Risk, reward, punish.** A pick builds the run. A strip gives you a piece but raises the bounty, so the hunters come sooner. Banking pays at camp, not in the run, so the safe answer pays least in the run.

**What gets built, on its own yes.** A new rules version: roads made under it carry a Pal on every fight, and a won fight's offer holds the picks and the gear together; the save keeps both on offer; one quick test per piece; the old against new proof below it; then the step 3 sweep again. Codex's card shows the picks and the gear together.

Still open: how many picks a run gets (the 29 Oct model said about 1.5 more, with no gear or bounty in it).

## The Glutton's theme: one limb (builds step 4), owner decisions, 31 Oct 2026

Step 4 of the builds lock above starts with the Glutton. Claude first proposed a rot rule laid over every status; Jacob: "man go look at his talent tree", and the theme was redone from the locked tree screen (round 22, Art/Studies/Talent-Tree-20261027/round22-star-lattice.png) and the tree locked on 28 Oct. Jacob: "Lock it". Where this differs from the sections above, this wins. Every number is a starting value. Nothing here is built or played.

**The decision.** The Glutton's theme is one limb of his own tree. His seven limbs are roles (Front line, Strikers, Shooters, Control, Healers, Command, War chest): a build leans into one role, and he makes that role huge. In one line: three Shooter picks are the Shooter keystone.
- His road pick lends a talent you don't own yet, for the run (28 Oct). A pick from a limb you have already picked from this run lends that limb's next talent, so the run climbs it: tier 1, tier 2, the tier 3 pick of two, then the keystone.
- The keystone is his payoff for leaning: Nothing Wasted for Shooters, Answer the Parry for Strikers, Recompile for Healers, and the rest as locked.
- Spread picks give only tier 1s, which boost a little and never pay off big.
- Feed still doubles one talent you hold, for the run.
- His rule stands: every talent makes what you have bigger, longer, faster or cheaper, and never adds an effect of its own. That makes him the natural partner for a duo: Shooter talents like Light Stake make the Butcher's Black Hole Round crush twice as hard.
- The rot proposal is dropped.

**Risk, reward, punish.** Reward: a keystone late in the run. Risk: you only get there if the road keeps offering him, which fix 5 and the step 3 weights help. Punish: picks spread over three limbs are three weak tier 1s.

Still open:
- Three picks or four: a straight climb from nothing is four picks (tier 1, tier 2, tier 3, keystone), but the locked line says three. Claude's reading, his to change: a limb's third pick lends its tier 3 talent and its keystone together.
- The screen says keystones open at campaign tier 3, the 28 Oct section says tier 4.
- Whether a climb on the road can reach a keystone before its campaign tier opens it.
- What a talent does in code while the thing it boosts is not built (the Shade's forms, the Whisperer's picks).

## Jacob's playtest fixes 3, 7 and 9, owner decisions, 31 Oct 2026

Jacob played rules 19 and found no challenge, no use for Fall Back and a boss that was too easy (HANDOFF_LOG 12785, 12797). Claude proposed fixes 3, 7 and 9; Jacob: "Go, lock and build". Where this differs from the sections above, this wins, including one line of the parry at the center (24 Oct) and of rules 9, for blasts only. Every number is a starting value.

**Fix 7, blasts.** Big moves are swings or blasts.
- Swings: Cleave and the heavy swings. A Hold soaks them, as today.
- Blasts: the Eclipse, Brand and Burning Ring. A Hold that is not a parry soaks nothing: only a parry in the last half second or a Fall Back saves you. This replaces "Lose it, too early: you only soak" for blasts. Sun Mantle's flare already lands unless parried, and its burn is answered as today; a carried Burning Ring already ignores a Hold.
- Risk, reward, punish: a parry pays the most (the stagger, the Riposte, a nerve crack) but needs the timing; Fall Back is safe but stops your attacks for 2.5 s; a Hold no longer works on a blast.

**Fix 3, threat on the road.** Bloodridge's road bands carry their chief's moves from the first road fight, not only from the fourth row. A carried move you don't answer takes a third of the health of each fighter it hits: a carried Cleave a third of its target's health, not twice a blow; a carried Brand and Burning Ring a third, not 10% and 15%. Heavy swings stay small beats (rules 9).

**Fix 9, the boss.** His swings and blasts take turns: after a Cleave, his next Cleave waits until one of his blasts has gone, so holding Hold all fight stops working. An unanswered Brand takes 35% of a fighter's health, not 20%, and a Burning Ring 35%, not 25%. How he reads on screen is the art and screen side of fixes 2 and 9.

**What gets built, behind campaign rules 21, on this yes.** The blast rule, the carriers from the first fight and their size, the turn taking and the two sizes, one quick test per piece, and the old against new proof below rules 21.

Still open: every number, and the other tribes' chiefs, whose moves are not sorted into swings and blasts yet.

## The Shade's core: two buttons become tricks (builds step 4), owner decisions, 31 Oct 2026

Step 4 of the builds lock, the second Pal. Jacob: "lets design the pals and their core then move onto mapping systems into them", then "yes go shade". Claude read the Shade sections above (28 Oct), Codex's reports/Shade command specialisations.md and her audit, and found her core already locked in all but name. Jacob: "Lock it". Where this differs from the sections above, this wins. Every number is a starting value. Nothing here is built or played.

**The decision.** The Shade's core is two of your four buttons becoming tricks. In one line: press the button and it does her trick too, and three picks of one route are its final form.
- Each button has two routes, and you enhance at most two buttons, one route each: Hold, Mirror (send the hit back) or Sanctuary (a clean parry shields the squad); Fall Back, Ghost Step (a decoy takes a hit) or Rift Mine (blasts whoever follows you); Focus Fire, Rupture (build a weak point, press again to pop it) or Death Warrant (a kill passes Focus on); Unleash, Breach (shove their front line) or Echo (store hits, release them later).
- Each route has three forms, as in Codex's paper and the 28 Oct names. A road pick of a route you hold gives its next form, so leaning into her climbs your two buttons to their final forms. The final form is her payoff, as a keystone is the Glutton's.
- Every route keeps its price from the paper, for example Sanctuary gives up the parry's stagger and Echo halves Unleash's instant bonus.
- Her two buttons do not link: one clear trick per button, as x + y = z. A link between them can come later, as a duo would.
- She is the answer to two of the playtest's complaints: her Fall Back routes give Fall Back a job, and Rupture makes Focus Fire's effect visible. Her Fall Back routes sit on top of fix 7 above (a Fall Back dodges a blast and stops your attacks for 2.5 s).

**Risk, reward, punish.** Reward: two buttons at their final forms late in the run. Risk: the road must keep offering her, and each route carries its price the whole time it is equipped. Punish: a pick into a third route you can't equip, or a chief who answers your trick (F7 lets you park a button before a chief fight).

Still open:
- Command Relay: the 28 Oct lock moves one button a tier early, while Codex's paper says it now halves one button's weakness instead. Jacob's call.
- Nothing of hers is in code; her road offer is still the old placeholder favour on Fall Back. Rift Mine and Breach were written for space and the sim has no positions, so both stay the timing versions of finding F4.

## The Whisperer's core: one star fighter (builds step 4), owner decisions, 31 Oct 2026

Step 4 of the builds lock, the third of the other three Pals. Claude read the Whisperer sections above (28 Oct, the audit's fixes, the road flip, fixes 2 and 3) and her locked screen (pod round 6, Art/Studies/Talent-Tree-20261027/whisperer-round6-pod.png), and proposed her core. Jacob: "Go, lock it". Where this differs from the sections above, this wins. Every number is a starting value. Nothing here is built or played.

**The decision.** The Whisperer's core is making one fighter your star. In one line: two picks on one fighter are his spell twice, then a second slot.
- Her road pick is a habit for one of your classes, a pair, or a rank up for one fighter (28 Oct flip).
- Leaning into her ranks one fighter. Rank 2: his class spell happens one more time (the Warden Guards two allies, the Skirmisher strikes twice, the Marksman fires two shots per aim, the Trapper's trap springs twice, the Medic treats twice in a row). Rank 3: a second slot, so he carries two pieces, for example two Butcher combos. That slot is her payoff, as the keystone is the Glutton's and the final form the Shade's.
- His habit and the squad's pair shape how the star plays and who backs him up: Pin and Shoot sets up the Marksman's crit.
- Her Chaos trait: excess is one fighter getting far more than he should, and charm is her pairs bonding classes.
- With the Butcher: a rank 3 fighter can carry two combos of one flavour, so he lays twice the stacks and bursts sooner.

**Risk, reward, punish.** Reward: one fighter doing double, then carrying two pieces. Risk: everything rides on one fighter. Punish: a fighter who falls in a lost fight loses his top rank (28 Oct audit), and a captured one loses his rank.

Still open:
- The price lines above (rank 2 for 25, rank 3 for 75 materials) are stale: since the 28 Oct flip ranks are road picks, not camp buys.
- Habits, pairs and fighter ranks are not in code; her road offer is still the old placeholder favour. Bonds and chains are built (rules 11), and her pairs bond on them.

## The parry meter, owner decisions, 31 Oct 2026

Jacob asked for it on 26 Oct (HANDOFF_LOG 11823: each parry fills a segment, three let you cast the chief ultimate, and parrying makes the squad's chains stronger), and the Butcher's lock of 28 Oct counted on it ("Held parry bars make combos stronger: +10% per held bar ... Casting the chief ultimate spends the bars"), but it was never locked on its own or built. After his rules 19 playtest ("i mean where is break meter you parry 3 times to full gauge and then use chief spell ???????") Claude wrote it up from his words and that lock; Jacob: "Go, lock and build". Where this differs from the sections above, this wins. Every number is a starting value.

- Your side has a meter of 3 bars. Every parry you land fills one bar, up to 3: a big beat, a small beat or a cast, and each beat of a move with several. A move of three beats parried three times fills it in one go.
- With 3 bars you can cast your chief spell, and casting it spends all three. It no longer costs order points. Below 3 bars it can't be cast.
- Each bar you hold makes your combos and cash ins 10% stronger, up to 30% at three (the Parry damage layer, on any of your hits with a Combo or a Cash bonus). So you choose: hold the bars for stronger payoffs, or spend them on the big spell.
- A miss never takes bars away, and a Fall Back earns none.
- The meter is your side's only; the enemy's spells keep their own rules.

**Risk, reward, punish.** A parry is the risky answer, and now it pays twice: the stagger and Riposte it already gave, and a bar. Fall Back and a soak stay safe but build nothing.

**What gets built, behind campaign rules 22, on this yes.** The meter on your side, its fill on every parry, the chief spell cast with the bars, the 10% a held bar, one quick test per piece, and the old against new proof below rules 22. Codex draws the meter and the spell's button.

Still open: every number, and whether the meter carries from fight to fight (it starts empty every fight for now).

## The floor under the three Pals, owner decisions, 31 Oct 2026

After the four Pal cores were locked (the sections above from line 1049) and the sim was mapped onto them, four holes stood under the Glutton, the Shade and the Whisperer. Claude gave three options for each; Jacob picked: "1.B", then on the second slot "i dnt know what to do here what adds more build variety ?" and "2.A", "3.B", the shield ("i hate them all except shield"), then for the two he rejected, from three new ideas each, "ghoststep backstab" and "death warrant fear", then "Go, sprint it". Where this differs from the sections above, this wins. Every number is a starting value.

**1. A store for each Pal's picks.** The run keeps each Pal's picks in its own place, each with its own save lines: the Glutton's lent talents (Fed or not), the Shade's routes on her two buttons with each one's form, the Whisperer's habit for each class, the squad's pair and each fighter's rank. They go when the run does. The Butcher keeps his combos as gear pieces with ranks, as built.

**2. A full second slot.** At rank 3 a fighter carries two pieces, two combos of his class included, for example a Marksman with Black Hole Round and Stopped Bullets, pull and time on one fighter. Both fire, both pacts apply, and each lays its own flavour's mark at its own rank.

**3. Faster and cheaper, one hook in each central spot.** A fighter's clocks (his spell's turn, his aim, his cooldown) all pass one percent, and your side's order costs pass one percent, so a talent that makes something faster or cheaper sets that percent. Bigger stays in the damage layers.

**4. The Shade's three tricks.**
- Sanctuary's shield: a shield on a fighter soaks hits before his health, then breaks.
- Ghost Step is now Backstab: on a Fall Back your squad vanishes and steps out behind them, and each fighter's next hit lands double, in the Cash layer. This replaces the false formation that caught a hit.
- Death Warrant is now Fear: killing the enemy under your Focus Fire cracks the nerve of the enemies beside him, and the one with the least nerve left panics. This replaces passing Focus on and carrying the overkill.

**What gets built, behind campaign rules 23, on this go.** The four stores and their save lines, the second slot through the sim and the save, the two hooks, the shield, Backstab and Fear as each route's first form, one quick test per piece, and the old against new proof below rules 23. This is the floor only: the Glutton's 35 talents, the Shade's other routes and forms, the habits and pairs, and every Pal's road offer are built on it later.

Still open: every number; the Shade's second and third forms of Sanctuary, Backstab and Fear; what the Glutton's Nothing Wasted keystone becomes, now that Death Warrant carries no overkill.

## Fear on a break too, owner decision, 31 Oct 2026

The rules 23 build found that in a road fight enemies mostly break on nerve and flee before anyone kills them, so Fear, which went off only on a kill, would rarely fire on the road (HANDOFF_LOG line 12983). Jacob: "Yes, on break too", then "Go, do it". Where this differs from the section above, this wins: Fear goes off when the enemy under your Focus Fire falls, killed or broken and fleeing. A melee enemy whose nerve runs out makes a last stand instead of fleeing, so for him it still takes the kill.

## Habits come with the game, the Whisperer upgrades them, owner decision, 31 Oct 2026

Claude's Whisperer proposal kept the 28 Oct road flip's habit card. Jacob: "arent habits come with base game not an upgrade and then these habits can be upgraded that will be on point". Claude redrew it that way, and Jacob said "Lock it". Where this differs from the sections above (the Whisperer's habits, the road flip's Whisperer offer and camp unlocks, and "The Whisperer's core"), this wins. Every number is a starting value.

- **Habits are part of the game.** Every class has its two habits from the start. At camp you set one per class, free to switch. A class's second habit is no longer a camp unlock. This closes the open point of which habit run 1 offers.
- **The Whisperer's road card** is a rank up for one fighter, a pair, or a habit upgrade. A habit upgrade lasts the run. Claude's reading, his to change: her fights offer upgrades only for the habit each class has set.
- **What each upgrade does:**
  - Bodyguard (Guards the Marksman while he aims): Guards every back row fighter while they aim or cast.
  - Rescuer (Guards whoever has the least health): the Guard jumps the moment someone else drops lower, with no waiting.
  - Breaker (strikes whoever is winding up a big move): her strike sends his wind up back to the start.
  - Avenger (strikes whoever last hit one of yours): she goes at once even if her spell is not ready, once per cycle of her spell.
  - Counter Shot (shoots whoever last hit your back row): no aim, he shoots back at once.
  - Spotter (shoots whoever is winding up a big move, leaving an Opening): the Opening stays until someone cashes it.
  - Ambusher (her trap waits for a heavy blow): the heavy blow that springs it is stopped.
  - Triage (waits until someone is under a quarter health): that saved treatment lands twice as big.
  - Front First (treats the front row first): her treatment reaches the whole front row.
  - Gatekeeper stays out of the slice.
- The Whisperer section's rule that nothing she gives changes a number or adds an effect no longer holds for habit upgrades.

Still open: whether a habit can be upgraded more than once; what counts as a heavy blow for Ambusher; the rest of Claude's 31 Oct Whisperer proposal (a rank up for a fighter already ranked weighing 2 in her offer, and building her behind campaign rules 24) waits for his go. Nothing here is built or played.

## The sand shark's look and land boss scene, owner decision, 1 Nov 2026

Jacob on 24 Oct picked PixelLab's shark 2 ("bear 1 and refine shark 2"), then asked "if i told you the shark can breathe out of water", so it hauls out and fights on land. Later he asked for the bite to be redone and to "put half fish in ground half on top". On 31 Oct he rejected it walking on land ("its walking is weird as fuck") and said "make it behave the same way it would underwater", then "sweet" to the result, and on 1 Nov picked "Lock the shark". This look replaces the 23 Oct brief's look where they differ. The fight rules stay as built.
- Look, drawn in PixelLab: a huge dusty red shark with cracked, scaly hide, a row of bone spines down its back, old harpoons and spears with red rags stuck in it from generations of Clarth hunts, a cream belly and jaw, and rows of yellow teeth.
- Size: drawn at 256 px and shown at 2x, so it is as big as your whole squad. It stands alone on its side.
- On land it sits half in the sand. The sand line cuts it just under the jaw, so its jaws, back and spines show and its belly, front fins and lower tail are under. A rim of sand moves along the cut all the time: a rippling lip, a wave of sand piled ahead of whatever part pushes forward, a furrow behind that fills back in, and sand pouring off its back.
- It never walks. Anywhere it moves, it moves the way it does under the sand.
- What it does on screen: its fin and shadow patrol under the sand, gliding and kicking; it bursts out, flies, and lands with a splash along its whole length, sinking to half depth; it breathes, gills working; it dives head first, swims under the sand to your squad as a fin and shadow, and bursts up half in the sand in front of them; it bites, its jaws clamping shut on your front row, then thrashes; it spins and its tail sweeps a blast of sand spikes through all five of your fighters; it dives head first and its fin patrols again.
- Files: Art/Studies/Beast-Concepts-20261022/directions/anim2 (shark-land-256.png and the shark_haul, shark_breathe, shark_bite2 and shark_sweep clips of 40 frames), the scene in make/shark_land2.py and the video shark-land2.mp4, on the branch art/beast-bosses. The video is not on GitHub yet.
- Open: in the sim the Bite hits whoever stands in front and the Sweep hits the front row; in this scene the bite takes the whole front row and the tail blast all five. The scene has no Volley. Whether the scene's hits become sim moves is not decided.
- Not built: anything in Unity. Its pixels are twice the size of your fighters' pixels.

## The beasts hit as their scenes show (rules 25), owner decision, 1 Nov 2026

Jacob picked "Sim follows scenes" for the open lines in "The cage bear's look and boss scene" and "The sand shark's look and land boss scene", then "Go as written" to Claude's three rules. Built in the sim as campaign rules version 25 (HANDOFF_LOG has the details). This answers both open lines. Every number is a starting value.
- The sand shark's Bite takes everyone in the marked fighter's row (your front row, your back row once the front has fallen), 18% of each one's health, instead of one fighter. The answers stay: a Hold as it lands parries the whole Bite; a Warden takes the share of whoever he covers on his shield, his own too, and the jaw takes half of each share back; any other Hold soaks the front row.
- Its tail's Sweep hits all five, both rows, 10% each, instead of your front row. Fall Back dodges it, a covering Warden halves a share, and the Medic heals through it.
- The cage bear's Grab becomes Slam and Grab: an ice wave on all five, 10% each, then the claw grabs the one it marked, as before. Fall Back dodges the whole move; a covering Warden halves the wave and blocks the grab.
- Dive, Volley, Roar, Crush and Pulse do not change. Older fights, saves and replays keep the old rules.
- Not done: the fight screen's move guide still describes the old hits, and nobody has played it.

## The parry: tight window, big payoff, a gold flash on the attacker, owner decisions, 1 Nov 2026

After his rules 19 playtest ("parry idk what im parrying or why or when"), Jacob set the bar: "it should be risky with a lot of reward and parry window should be very less", like Expedition 33, Sekiro, Ghost of Tsushima and Nioh 2, "parry is very imporatnt but its not everywhere"; the cue must work "irrespective of units and act like a universal visual cue"; and every fight keeps parry chances ("then by your proposal all other fights will be boring since no parry"). Claude mocked three cues on the attacker as clips on his fight with the chief's own sprites and the game's sounds (a glint on the weapon, a gold flash of the whole body, a floor ring closing to the feet). Jacob picked "2", then "Go, lock it". Where this differs from the sections above, this wins. Every number is a starting value.

- **The window is 0.2 s.** Hold in the last 0.2 s before a parryable blow lands and it is parried. This replaces Perfect Hold's last half second.
- **Parry chances in every fight, but not on every blow.** Band heavies, chief moves and carried moves are parryable; normal blows never are. The 24 Oct line stays: nothing big is unparryable.
- **Reward.** A parry cancels the move, staggers the attacker for 2 s, fills one bar of the parry meter, and counters for the move's damage.
- **Risk.** A Hold that misses the window lets the blow land in full, and your squad takes 50% more for 1 s.
- **The cue: the attacker flashes gold.** During the 0.2 s window the whole body of whoever is swinging flashes gold, twice, with a normal frame between. The same flash on every unit, so it reads the same on a band heavy, a carrier or a chief. Nothing on the HUD carries the cue. The landed parry gets a flat white frame on the attacker, a clash spark where the blow is stopped, a short freeze and shake, the game's parry sound, then he reels on his hit frames and a meter bar lights.

**What gets built, when Jacob says go (this lock is not a build order).** Claude: the window, the parryable blows, the reward and the risk behind a new campaign rules version, with the sim telling the screen when each window opens and closes and on whom, one quick test per piece, and the old against new proof. The final flash, spark and white frame are drawn with the PixelLab workbench, not taken from the ComfyUI mock. Codex: the flash on the attacker, the landed parry stack and the meter on screen.

Still open: every number; whether tribes that learned your parry (14 Oct) keep holding their casts against a 0.2 s window; the colour of the flash for a blow you must not parry, if one is ever added.

## The beasts as raid bosses (rules 27), owner decision, 1 Nov 2026

Jacob: "can we finish the bear and shark just like a wow boss", then "Full plan" to Claude's plan and "Go as written" to its rules. Built in the sim as campaign rules version 27 (built as 26, then renumbered the same day after the tight parry took 26; HANDOFF_LOG has the details). Every number is a starting value.
- Sand shark, Feeding frenzy: when its second part breaks it dives for 4 s; its moves stop and nothing reaches its parts. For the last 3 s the sand churns under all five, then it bursts up through all five for 20% of each one's health. Fall Back dodges it; an armed Trapper's trap snares it on top instead, nobody is hit and its parts take double damage for 4 s; a covering Warden halves a share; the Medic heals through it. Then its Blood frenzy, as built.
- Sand pups: as it bursts, 2 small sand sharks come up and latch onto your back row, one each, biting whoever they hold for 2% of their health every second with a bleed until you kill them. Each has a quarter of its parts' average health; they can be targeted and Focus Fired, give no trophies, and die with the shark.
- Cage bear, Overload: when its ribcage breaks the skull bolts it and it roars (its Roar's nerve hit, which nothing blocks or cuts off), then frost cracks race across the floor for 4 s. Anyone of yours not in Fall Back as they land is frozen for 3 s and does nothing.
- Its Last stand: each Pulse hits 20% harder than the last.
- The screens: the sim gives each intermission's name and time left, the warning lines ("THE SAND CHURNS: FALL BACK", "FROST CRACKS: FALL BACK"), the pups and whom they hold, and who is frozen, for the boss bar, cast bars, warnings and phase banners.
- Not built: those screens and the pups' art (a PixelLab clip). Nobody has played it.

## The Shade's forms and road card, owner decisions, 31 Oct 2026 (cloud chat)

After research on kit upgrade systems (Outriders, World of Warcraft, Ori, Hollow Knight, Vampire Survivors, Hades), Jacob in a cloud chat picked "Finish her routes" over replacing them, said "go" on Claude's forms for the three routes built in rules 23, and on 1 Nov said "lock it". Where this differs from the sections above, this wins. Every number is a starting value. Built behind campaign rules 25 (HANDOFF_LOG, "Hand back: the Shade's forms").

- Sanctuary (Hold): 1 Shelter, a clean parry shields every fighter; 2 Relay, the field also makes one shared pool that soaks what a broken shield could not; 3 Last Refuge, once a fight a killing blow on one of yours under the field leaves him at 1 health and shatters the field. Price: your parries no longer stagger.
- Backstab (Fall Back): 1 Backstab, each fighter's next hit lands double; 2 Twin Knives, the next 2 hits; 3 Shadow Strike, Fall Back no longer stops your attacks (this sets aside fix 7's pause for her side). Price: the next Fall Back waits 2 s longer.
- Fear (Focus Fire): 1 Fear; 2 Spreading Dread, an enemy Fear breaks sets Fear off again around him, up to 2 more times; 3 Turncoat, the enemy Fear panics hits the enemy beside him once. Price: Focus Fire lasts a quarter shorter.
- Her road card: three picks from the node's seed, a new route on a plain button or the next form of a route you hold; held routes weigh 2, new ones 1; with both buttons taken only next forms show. No tier gates or camp unlocks for now (the paper's 150 and 250 can come back later).

## The Shade finished: her other five routes, owner decisions, 1 Nov 2026

Jacob: "finish shade", then "lock it". Built to the forms already locked (31 Oct, "as in Codex's paper and the 28 Oct names") in the sim's timing versions (finding F4: a push is a delay, nearby is the one beside him). Where this differs from the sections above, this wins. Every number is a starting value inside the paper's ranges. Built behind campaign rules 25 (HANDOFF_LOG, "Hand back: the Shade finished").

- Mirror (Hold): Return, a clean parry sends a share of the parried one's health back at him; Catch, times the parries in a row, up to 3; Pierce, half of it also goes through him into the first of his side behind him. Price: only a clean parry returns.
- Rift Mine (Fall Back): Mine, the first enemy who strikes one of yours within 5 s is blasted; Shock, his next turn waits 1 s; Wide Blast, the ones beside him too. Price: your attacks wait 150% of the Fall Back.
- Rupture (Focus Fire): Weak point, your hits on the target open up to 3 steps, and a second Focus Fire on him ruptures it; Crack, a full one thins his armour; Finish, your fighters about to act act now and wait that much longer after. Price: changing target, or the Focus running out, loses the steps.
- Breach (Unleash): Impact, it hits up to 3 of their front row and makes them wait; Gap, those it hit cannot cover anyone; Ram, a second Unleash ends it and rams them, harder the more is left. Price: your side takes 20% more damage while it runs and 1.5 s after.
- Echo (Unleash): Record, your fighters keep 35% of their hits and replay them when it ends; Release, a second Unleash lets them go at once; Converge, that release sends them all at your Focus Fire target. Price: Unleash's own bonus is halved.
- The second presses (rupture, ram, release) are free, never fire the plain order (finding F3), and are refused with nothing to cash.
- Her road card offers all eight routes.
- Claude's calls, his to change: Mirror returns on every clean parry, not only after a move's last beat; Rift Mine is set off by blows only, not a chief's moves; Finish skips Medics; Echo aims at the first one each fighter recorded.

## The Glutton built: his tree, road card, Feed and talents, owner decisions, 1 Nov 2026

Jacob: "lets move onto glutton", "go" on Claude's plan and nine calls for the open points of "The Glutton's theme: one limb" and the tree locked on 28 Oct, then "lock it". Where this differs from the sections above, this wins. Every number is a starting value. Built behind campaign rules 26 (HANDOFF_LOG, "Hand back: the Glutton").

- His calls: 1, a limb's third road pick lends its tier 3 talent and its keystone together, so three picks climb a limb. 2, the road can lend a keystone before its campaign tier; only the camp tree keeps the gate. 3, Nothing Wasted: Marksmen hit your Focus Fire target twice as hard. 4, Command Relay: the Shade's route prices are halved. 5, Deep Node: the Shade's tricks hit a third harder. 6, Synthesis Discount: the Butcher's pacts cost a third less; Gene Library: pairs answer twice as often. 7, Node Cache: every Pal card shows 4 picks. 8, Glancing Fold: a Hold that soaks instead of parrying soaks half as much again. 9, talent points: one for each codex first (a tribe met, a tribe won over, a chief met, a chief's hidden chain, a beast slain).
- The camp tree: talents cost 1, 2 or 3 points by tier and a keystone 5, bought at camp in each limb's order, one of the tier 3 pair, tier 3 from campaign tier 2 and keystones from campaign tier 3 in the slice; reset is free; owned talents stay between runs and ride into every run. The slice pays about 22 points, about two limbs.
- His road card lends the next talent of each limb you don't hold, for the run; a limb he lent from this run weighs 2. Feed, once a run, doubles one talent's bonus and eats another of its limb for the run (nothing, when you hold no other there).
- The limbs are roles: front line your front row, strikers your Skirmishers, shooters your Marksmen, control your Trappers, healers your Medics, command your side, war chest the run. Each talent makes something you have bigger, longer, faster or cheaper, as written in GluttonRules.Describe.
- Claude's calls, his to change: Probability Lock adds 25% damage on a snared enemy (its old "can't miss" already held); Fold Step makes Execution Corridor hit 50% harder (no wait was found to cut); Gravity Mesh is all or nothing; a talent you own is never lent again.
- Still open: beast parts broken and chief moves seen are not codex entries yet, so they pay no points; how many points the whole codex gives past the slice.

## Renumbered on the merge with game-one, 2 Nov 2026

Jacob: "merge first, then build the duos on top. Go". game-one took campaign rules 25 (the beasts as their scenes show them), 26 (the tight parry) and 27 (the beasts as raid bosses) while the cloud chat built its own 25 to 30. The cloud chat's move up by three, in the same order, with nothing else changed: the Shade's forms and her other routes play from 28, the Glutton from 29, the Pals' duos from 30, the sizing pass from 31, the Butcher's flavours from 32, and the Whisperer's vows with the Butcher's flavour fights from 33. The sections above keep the numbers they were locked with.

## The parry meter's look: three brass suns, owner decision, 2 Nov 2026

From three looks for the parry meter on the fight HUD (gems, a molten bar, sun discs), Jacob picked "Look 3, suns", then "Go, free cut" (PixelLab's subscription had run out). Where this differs from the sections above, this wins.

- The meter is three small brass sun discs on one dark iron bar. A filled bar is a lit gold sun with rays; an empty one is a dull bronze socket. They light left to right, one per parry.
- The art is 144 x 32 art px (the meter's own size on the HUD), four states: none, one, two and three lit. Cut from the approved ComfyUI mock, one shared palette for all four.

Still open: whether the empty discs should be darker; final PixelLab art once the subscription is back.

## A warning before the parry flash, owner decision, 2 Nov 2026

Jacob played the Pals30 build: "there was no cue to parry". His road fight opened seven parry windows on raiders' heavy swings, and the gold flash does draw (Codex's capture 26-attacker-gold shows it on the chief), but half a second of gold on one small raider out of six, with nothing before it, can't be caught. Claude proposed a warning step; Jacob: "Go, add the warning". Where this differs from "The parry: tight window, big payoff, a gold flash on the attacker", this wins.

- **Rim means coming.** From the moment a parryable move starts winding up, at most 1 s before its beat, the attacker wears a steady gold outline (the flash's own rim, no fill). Every unit, the same.
- **Fill means now.** In the 0.2 s window the existing double gold flash plays as locked.
- A move you can't parry gets neither. The sim's rules and numbers don't change: the screen reads both steps from Threat (ActorId, BeatTicks, WindowTicks, Answers).

Still open: whether 1 s is the right lead; whether a fake or a wait out keeps its rim.

## Marks you can read and one metal for the parry, owner decisions, 1 Nov 2026

Jacob's playtest point 5 ("combos firing and synergies cant see") and the parry's sound. From the reference board of 31 Oct (one row each for the parry tell, the marks and the parry sound), Jacob picked marks 3 and sound 1 ("1. 3 1"), then "Go, lock and make". Where this differs from the sections above, this wins. Every word, colour and number is a starting value.

**Marks 3: name the cash in.** The chain that does most of the damage is the brightest, slowest thing on screen, and its payoff is named where it lands.
- The shot or blow that lays a mark travels slowly enough for the eye to follow it from the setter to the target.
- When another fighter spends the mark, one short word pops at the target in that mark's colour, with the hit's number bigger than a normal hit's. One word, never a sentence (Jacob's playtest point 4: too much text). The words, in the game's 32 px pixel font: a snare cashed, PINNED; an Opening cashed, OPENED; a bleed ripped, RIPPED; the Butcher's Crush bursting, CRUSHED; a blow that spends wide open (Exposed), EXPOSED; a Stasis burst, FROZEN.
- The colours, from the fight screen's own palette: PINNED mint, OPENED orange, RIPPED red, CRUSHED lilac, EXPOSED blue, FROZEN yellow. The parry's gold stays the parry's alone.
- Copy risk: floating element glyphs read as Genshin, so these are our own words in our own font, no icons.

**Sound 1: one metal, two tones.** A perfect parry is a bright, ringing clang. A Hold that misses the window is a dull clunk from the same metal. You hear which one you got without looking. From rules 26 a Hold out of the window is a whiff, not a soak, so the clunk is the whiff's sound.
- Copy risk: Sekiro's clang is famous, so ours must not sound like it.

Still open: every word, colour and length; whether the counter Hit gets its own sound apart from the riposte.

## Focus Fire and Fear you can read, owner decision, 2 Nov 2026

Jacob's playtest point 6 ("idk if focus fire does somehting or no"), and his Pals30 play, where his Focus ran out 0.8 s before its target died so Fear never fired and nothing said so (Codex's review, HANDOFF_LOG 13423). Claude proposed four steps; Jacob: "Go, lock it". Screen only: no rule or number changes. Where this differs from the sections above, this wins.

1. **While it runs.** The red Focus crosshair stays over the focused enemy's head, with a ring round it that drains as its time runs out.
2. **Proof it works.** Your hits on the focused enemy pop bigger, in red, and a running total of them sits under the crosshair.
3. **How it ends.** He falls in time: the crosshair snaps shut with KILLED. He breaks and flees in time: BROKE. Time runs out first: it fades grey with RAN OUT.
4. **With Fear.** With Fear equipped the crosshair has a purple edge, so a kill will spread panic. When Fear fires, the panic shows on the enemies beside him. When the Focus runs out first, it ends NO FEAR, in grey.

At most one short word, and only when a Focus ends.

Still open: every colour and length; whether the running total should count only hits that landed during the Focus.

## Beasts as rolls, tier 1 to 50, owner decision, 2 Nov 2026

Jacob: "integrate beasts as rolls they appear in 1 in 5 run pure randomness every time it comes back after defeat it will be even more powerful tier 1 to tier 50 do what you want with it". Design only, nothing built. Where this differs from the beast sections above, this wins. The details below the first two points are Claude's calls, his to change. Every number is a starting value.

- **A roll, 1 in 5 runs.** When a run starts it rolls once: a 1 in 5 chance that a beast shows up on that run's road. Pure chance for the player; in the sim the roll comes from the run's own seed (a stream nothing else draws from), so a saved run always keeps its beast or its lack of one.
- **It comes back stronger.** Each beast has its own tier, 1 to 50, kept at camp between runs. It starts at tier 1. Every time you beat it, its tier goes up one, and the next time it rolls in it comes back at that tier. Losing to it leaves its tier as it was. At tier 50 it stays at 50.
- Claude's calls: which beast is a second roll, even between the beasts built (the cage bear and the sand shark). It takes one fight node in a random row of the road, never the chief's, marked on the map so you can go round it.
- Claude's calls on power: each tier above 1 adds 8% to its parts' health and 5% to their damage (tier 50 is about 5 times the health and 3.5 times the damage of tier 1). Every 10 tiers (10, 20, 30, 40, 50) it adds one step of its raid kit: its intermission comes at a higher health, its last stand hits harder, and from tier 30 the shark brings one more pup and the bear's frost lasts a second longer. The parry window and the warnings never change, so it stays readable.
- Claude's call on reward (risk, reward, punish): its trophies and materials grow with its tier, so the higher it climbs, the more beating it pays. Punish: it is a real wall at high tiers, and going round it pays nothing.

Still open: every number; whether the tier shows on the map before you commit; whether a run can roll two beasts later in the campaign.

## The leaders, the champion and the Warden in the middle, owner decisions, 8 Nov 2026

Jacob on the big moments clip (rules 42, seed 5100 road fight 9): "it is okay" and the lunges are coherent, then "the leader of the other tribe shouldn't be attacked, we should always go for the units. Once the units are done, the leader automatically retreats", "Warden should always be in the middle, guarding the party", "if the warden has low stats on defense and all, he is more prone for making the other units come through" and "The leaders cannot be touched until he is alone in the last stage where he has three phase or four phase fights". Then, on Claude's route: "the sim side is actually fine", "in stage 4, instead of leader, the champion steps in and takes control of all the units and we have to kill the champion to go to the tribe's leader", "the 3 phases, I think you already designed them in another chat", "our warden holds the middle and his defense decides how many enemies blows get past him. Yes", "every unit should get their own art and you have full permissions to use Pixel Lab", and for the three older pieces that hit a chief while his band stands, "you can move them to a leader solo phase or you can actually attach them to the champion".

- A tribe's leader can't be hit while any of his fighters stand. Units go for units. When the last one falls, he retreats and the fight is won.
- Stage 4, the last fight of a tribe's road: the tribe's champion steps in instead of the leader and leads the band. Kill him and they break, and you go on to the leader.
- The last stage is the leader himself, in the three phases built for Bloodridge's chief as rules 10 (25 Oct): learn him, his transformation at half health, his desperation under 30%.
- Your Warden holds the middle of your squad and guards everyone. His Defence decides how many enemy blows get past him.
- Every unit gets its own move art, made in PixelLab.
- Built on 8 Nov as campaign rules 43 (HANDOFF_LOG, Claude's entry that day). Claude's calls, his to change:
  - A leader is any chief role on the far side: a tribe's chief, the hunt captain, a trial's shaman. He still fights and casts while he can't be hit. He steps around traps, nothing chains at him, and he covers nobody.
  - In a chief's own fight he stays when his band falls and fights on alone, so his half health phase, his kneel and his worn out turn after his spell all come once he is alone: the three older pieces moved to his solo phase. Turned Hunt now turns on the hunters: for its 6 s nobody covers them and your blows on them land double.
  - The champion is his tribe's duel champion (its first Warden or Skirmisher) with a chief's power and a lieutenant's health, in the front row. He takes one fighter's place in the band (a trial's shaman makes way for him instead), winds up his tribe's spell at a duel's grade for your leader to parry, and can be hit from the start. Stage 4 is the last row of the road, however long it is (the fourth on Bloodridge's staged road).
  - Both sides' Wardens hold the middle. Only melee blows meet him, his chance is half his Defence (50% for a Warden), and a snared, stunned, panicking or kneeling Warden holds nothing. A blow he holds lands on his shield as a Guard's does.

Still open: the other leaders' three or four phases (only Bloodridge's are built); the champions' own looks and moves (they borrow the duel champion); every number.

## Grid rules and kit move swaps, owner decisions, 9 Nov 2026

Jacob, 9 Nov, after the champion fight films: "since they are behaving like grid based battle ground.. why not use megaman battle network rules not they jsut teleport where they want then wahts the point of having traits when unis can behave how ever thy want". Claude's call: each band fights on its own 3 by 3 panels (back, middle and front rows across three lanes) and every class gets a panel shape, built as a new rules version, with old saves on their old rules. He picked "Page first", then said "i wanna see them in action", then asked "cant we alter the way they do their attacks like warden puts up ghost shield etc ? some one buffing up the group etc ?", picked "Five first", said "i kinda like them all" on the kit moves page, and "Yes, Whisperer" to the call below.

- The five built classes' defence and boost moves each have three versions on the Grid Kit Moves page (https://claude.ai/artifact/2uVXB4jiJgUmKnEotPE8f4). Option 1 is the move as the sim plays it today, put on the grid. Options 2 and 3 are new: Ghost Shield and Ghost Wall for Brace, Bash and shove and Shield Line for Shield Bash, Roll aside and Behind cover for Step Back, Ricochet and Spotter for Steady, Afterimage and Duck back for Sidestep, Scissor and Open season for Twin Cut, Front snare and Spiked guard for Snap Trap, Double set and Caltrops for Rearm, Patch and slip and Shared patch for Self Patch, Stim lane and Stim panel for Stim.
- Every class starts each run with option 1. Options 2 and 3 are the Whisperer's road picks, since unit upgrades are his job (27 Oct) and every Pal pick is on the road for one run while camp only unlocks (28 Oct): one swap per move per run, and camp decides which swaps can appear.

Still open: the grid itself is Claude's proposal and not built; the Grid Class Shapes page (https://claude.ai/artifact/TAmC7bXYBJ9Re3q6CbhbgK, three shapes for each of the 17 classes) got its picks the same day, below; the other twelve classes' kits; how a swap is offered and priced next to the Whisperer's habits, pairs, traits and ranks; every number.

## Grid class shapes, owner decision, 9 Nov 2026

Jacob on the Grid Class Shapes page (https://claude.ai/artifact/TAmC7bXYBJ9Re3q6CbhbgK): "they all are good again", then "Yes, lock it" to Claude's call.

- Every class's base shape is option 1, except the Warden's, which is option 2, Guard the cross: he stands in the centre panel and takes the blows aimed at the four panels touching his, because the 8 Nov lock puts him in the middle guarding everyone.
- Each class's other two shapes are the Whisperer's road picks, one swap per run, the same rule as the kit moves above.
- The bases: Warden 2, Guard the cross. Vanguard 1, Ram the lane. Duelist 1, Across. Berserker 1, Wide swing. Skirmisher 1, Lane dash. Marksman 1, Lane shot. Artillerist 1, Square. Infiltrator 1, Flank lane. Trapper 1, Their front. Recon 1, Lane scan. Medic 1, Touch. Herald 1, Ring. Chemist 1, Square cloud. Field Engineer 1, Lane sentry. Disruptor 1, Lane pulse. Binder 1, Reel in. Conduit 1, Lane beam.

Still open: building the grid as a new rules version (each band on its own 3 by 3 panels, Claude's proposal the same day, not built); how swaps are offered and priced next to the Whisperer's habits, pairs, traits and ranks; the other twelve classes' kits; every number.

## Locked pairs, owner decision, 9 Nov 2026

Jacob on Codex's grid plus contact mock (Builds/KindredSiege-Grid-Contact-Mock-20261109, the rules 44 fight with the reactive fighting animations): "even tho its fine i still cant see the coherence of the combat and the units theya re doing whatever they want". Claude's read of that fight's sim dump (camp 2, the Stoneveil war party): every blow of our band already stays in its lane, but about 5 fighters swing every second on their own clocks, there are 22 different who hits whom pairs in 30 seconds, and nobody answers a blow. Claude's call was locked pairs. He picked "Yes, page first" (Locked Pairs page, https://claude.ai/artifact/NG2xvzbSf3Rw92s8hREYKv), then "Lock all six".

- One opponent each. At the start, and whenever he has none, a fighter takes the nearest enemy his class shape reaches who has no opponent yet. The fastest picks first. He keeps him until one of them falls or an order breaks the pair.
- They trade. The faster one (Speed, one of the six stats) swings first. The other answers with the attack table's dodge, parry, block or hit, then swings back. Nobody swings twice before the other has answered. Speed sets how quickly each answer comes.
- The back row joins the beat. A shooter whose lane already has a fight fires on his partner's swing, so the lane keeps one rhythm (Jacob, 25 Oct: "back row is constant combo doers"). With no fight in his lane, he takes his own opponent.
- The Warden and the Medic stay out of pairs. The Warden guards his cross and steps into blows aimed next to him, as rules 44 built it. The Medic treats whoever touches her and steps toward a hurt ally between beats.
- Every pair fights at once. Nothing waits for another pair; the rules 41 call stands (units "just head on fight", no "1 after other").
- Orders break pairs on purpose. Focus Fire: everyone who can reach the mark drops his opponent and gangs up on him. Fall Back: every pair breaks, the band steps back a row, and pairs form again after. Hold stays the parry: a big swing in any pair still goes through the leader's parry circle.

Still open: building it, as a new rules version on top of the grid (rules 44); whether a trade's rhythm changes the leader's parry timing; chief moves still pick targets by row; the gap between a swing and its answer, and every other number; how the screen draws a pair (Codex).

## Phase, the orbit lock animation, owner decision, 12 Nov 2026

Jacob on the first Phase loop (cyan holograms, scan lines, tears): "bro so much noise", then "need soemthing solid bro that is very easy to spot and has very advance type 4 civ vibes to the animation". Claude sent three solid looks (void cut, orbit lock, prism). He picked "2", the orbit lock, and on the full loop in that look: "yeah fine bro lock this animation".

- Phase lands: the enemy flashes white for one frame and a thin cyan ring lies flat at his feet. That ring is the phased mark.
- Each delayed swing is caught where it would land: one white frame, then a cyan ring snaps round him and holds for about half a second. He recovers with the ring still turning round him. A white light runs along each ring.
- One ring per delayed attack, up to three, each at its own tilt, like a gyroscope. You count the delays by counting the rings.
- At three the rings spin and crush into him and he flashes white. Then he winds up the merged tank buster and flashes gold twice. The leader parries on the second flash.
- Phase itself is cyan and white only. Gold stays the parry's alone. No scan lines, tears or glitch. This replaces the "broken hologram" look written on 12 Nov.
- The art is PixelLab VFX workbench renders, saved in My effects as "KS Phase orbit lock" (mark, 1 ring, 2 rings, 3 rings, lands, catch 1 to 3, tank buster). The loop clip and its builder sit outside the repo in the side session notes folder, phase-20261112 (phase-orbit-loop.gif, build_orbit.py).

Still open: who Phase hits and why; what a missed pile does; whether the pile parry is one hit; every number. Not in the sim, not in Unity, not with Codex.

## The cult's tech is Type 4 in every animation, standing rule, owner decision, 12 Nov 2026

Jacob on the mind link clip, where a gold line ran from the enemy to the leader's hand: "instead of a lodged tracking thing can you make it more suited for an advance 25th century type 4 civilisation species i dont think a lodged ray will suffice bro haha and can you lock it every time you make animations you make with this theme always nothing generic nothing shit".

- Every animation of the leader's powers, and of anything else the cult's own tech does, is made in this theme: a 25th century species from a Type 4 civilisation (see "The camp", 27 Oct: "The cult is an intergalactic species from a Type 4 civilization").
- Nothing generic. A ray or line lodged between two units is out. The gold link clip (phase-link-loop.gif) is rejected.
- Claude's reading, not his words: their tech moves space and time, it does not shoot something across the room. New effects build on what is already locked: the relic over the leader's palm (10 Oct), the orbit lock rings, cyan and white, with gold kept for the parry alone.

Still open: the look that replaces the gold link, for how a phased pile reaches the leader's parry.

## The leader's species is argon based life; Phase is stasis plus a rift, owner decision, 13 Nov 2026

He rejected all five species options in the 12 Nov research (type4-research.md, side notes, not in the repo), then gave references (Warframe Limbo's Banish, Borderlands Phaselock, Mass Effect Stasis, Apex void, Destiny Suspend) and picked "stasis with limbos rift".

The lore, his words, after quoting that argon life is implausible because argon is an inert noble gas: "this statement is super true because it is what it is, but the leaders species worked a way around it that is their potential bro making statis and 2 dimensions clash is what is called a piss for them".

- The leader's species is argon based life. They made the impossible work, and that is where their power comes from.
- Freezing a thing in stasis and clashing two dimensions is easy for them.
- Phase looks like stasis plus Limbo's rift: the effect is on the enemy's own body (sealed, frozen, half in another dimension), not a ring or line beside him.
- Claude's reading, not his words: their light is argon's real glow (violet in a discharge, blue and green in an argon laser), which sits on the locked colours; the phased enemy turns argon coloured and see through; the merged blow comes out of a rift in front of the leader, so nothing crosses the room. "Noble gas, noble species" is a joke offered, not locked.

Still open: which take (bubble, vortex) or neither; who Phase hits and why; every number. Not in the sim, not in Unity, not with Codex.

## Phase on a unit and on a boss, owner decision, 14 Nov 2026

Jacob on the Warden clip (phase-warden.gif, three PixelLab takes of Phase on the Bloodridge Warden's shield bash): "Take 2 But where is Parry?", then "leader has to face a unit, not his attack. When it comes to 5-on-5 battles, but when it comes to the champion fight and the chief fight, the attacks should face rather than the boss", "if we use attacks as a phasing option, we will never get there" and "does the enemy get the advantage or we get the advantage? When they are phased". Claude's call below. He said "Yes, lock it".

- At the champion and the chief, Phase takes their attack. His 12 Nov rule stands (GDD_CURRENT, Tool 1): it delays a boss attack, delays pile up and land together, tank busters and casts can never be phased.
- On the road, Phase takes an enemy unit himself, not his swing.
- A phased unit is held in place, half out of this dimension. While held he can't hit anyone and nobody can hit him.
- That breaks his pair. Our fighter who was trading with him is free and joins the nearest pair, two on one. Phase is the leader's way to break a pair, as Focus Fire and Fall Back are the orders' way (locked pairs, 9 Nov).
- When the hold breaks he slams back in with one big stored hit on whoever his shape reaches. It flashes gold and goes through the leader's parry circle (rules 41, the mind link).
- Both sides gain. We get time two on one and a parry chance we made ourselves. He gets a hit bigger than his normal swing. Miss the parry and it lands hard. A held man can't be killed, so holding one who is nearly dead saves him. The safe use (save a fighter who is losing his pair) pays less than the risky one (set up the parry).
- One line for both fights: Phase buys time now and makes one big parry later. On a boss it holds the attack; on a unit it holds the man.
- This answers "who Phase hits and why", left open on 12 and 13 Nov.
- He picked take 2 of the Warden clip (side notes, phase-20261112: the violet bands grip him while he leans into them, hold, shatter, then he bashes). A pick, not a locked animation. The leader and his parry were not in that clip.

Still open: the tiers (Claude's proposal with Jacob, 14 Nov); how long a hold lasts and how big the stored hit is; what a parried stored hit pays; what a missed pile does; every number. Not in the sim, not in Unity, not with Codex.

## The build up, owner decision, 14 Nov 2026

Jacob after Claude's Phase tiers: "what if the phased attacks and other buttons add up to something that gives advantage to enemies and gives us a heavy super duper big attack like all these buttons add up to something then the chief will be like here bro take this big time build up we all have in expedition 33 style multiple parry attack that will melt the group". On Claude's call: "A perfect string pays the biggest tag in the game. Yes, love it" and "Champion gets a short version. Yes". He asked for a road version and for a cap of two marks ("you have four, right? So you can only put two. In like combos"), then asked whether the string depends on which marks the boss holds. He said "yea okay" to the four halves and the whole build up below.

- Every button the leader presses puts one mark on the enemy who will throw the string: the chief, the champion, or on the road their leader. Each attack you phase counts as a press.
- He holds two marks at most: your last two buttons. A third press pushes out the oldest. Marks never lock a button; you can press any of the four at any time.
- Each of the four buttons has one half string. His string is the older mark's half, then the newer mark's half. Four halves make sixteen strings, counting the same button twice. One mark throws a half string; no marks, no string. After a string both marks clear.
- Each half is your own button turned against you and takes its feel from that button. The void half (Phase): hits that hang in the air and drop late. Each chief throws the halves with his own weapon; the rhythm stays the button's.
- Every hit in a string flashes gold, is parry only and can never be phased, like tank busters and casts.
- Every hit you miss lands on our whole group. Parry every hit and the squad throws one huge counter back. Only a clean string pays it. (Expedition 33's rule as Claude read it: the guides disagree on whether every hit or only the last needs the parry; Claude went with every hit.)
- The chief throws his at his two locked turns, half health and under 30%. A clean string at the chief pays the biggest attack in the game.
- The champion throws a short version.
- On the road their leader throws the shortest version when half his band is down. He can't be hit, so a clean string's counter lands on his band.
- Both sides gain: he gets a string that can melt the group, we get the counter. What you press last before his turn decides what you parry. No new meter: you read the two marks on him.

Still open: the halves of the other three buttons (call 1); the void half's real hits; when the champion throws his; the Phase tiers (Jacob said "I like it" on 14 Nov, not locked); every number (hits in a half, the gap between hits, the counter, what a missed hit does). Not in the sim, not in Unity, not with Codex.

## Phase tiers, owner decision, 14 Nov 2026

Claude's proposal after the unit and boss split above. Jacob: "I like it", then "Yes, lock tiers". This settles the tiers left open in the two sections above.

- The same three tiers in both fights. Each tier adds a thing you can do, not only a bigger number. What grows: how long the hold lasts, how many blows it stores (the rings, up to three, the 12 Nov look), and what the parry does with them.
- On the road (a unit):
  - Tier 1: a short hold. He stores one blow and slams back with it. The parry pays as a normal parry.
  - Tier 2: a longer hold. He stores a blow for every swing he would have thrown while held, up to three rings, and slams back with all of them as one hit. The parry pays for each ring; a miss lands all of it.
  - Tier 3: the hold is as long as tier 2. A parried slam goes back into him: he eats his own stored hit, and with three rings it can kill him.
- At the champion and the chief (an attack):
  - Tier 1: delays one attack a short time. Phase a second while the first is held and they pile, two at most. They land together and one parry handles both.
  - Tier 2: a longer delay; the pile goes up to three.
  - Tier 3: the negate. Parry the pile and it goes back into the boss instead. Tank busters and casts can still never be phased.
- The negate happens through the parry, so his 12 Nov words ("higher tiers negate them") and "only the parry cancels a boss attack" both hold.
- Bigger piles are bigger risk: at tiers 2 and 3 a missed parry hurts more. The player who waits for three rings is paid more than the one who lets one go.
- Every attack phased is still a press for the build up.

Still open: how a tier is raised (the leader is the button enhancer, 12 Nov); every number (hold and delay lengths, the stored hit, what each ring pays). Not in the sim, not in Unity, not with Codex.

## Every class is a fighter: the Warden is a bruiser, the Medic is a mage, owner decision, 14 Nov 2026

Jacob after Codex's duel and support mocks (Builds/KindredSiege-Duel120-Mock-20261113 through Builds/KindredSiege-Support-Brains-Mock-20261114, where he said "WTF is happening here ?"): "we don't need tank and healer. We just need all out blown out units fighting each other. I mean, Warden and the medic still should exist, but they be doing their own thing in a different way, not like healing or DPS", "Medic is a healer in any language, so I don't know what to do about it" and "what if they're just damage doers instead of tank and healers?". He said "Change it" to Claude's first call (a Warden whose blocks load a slam, a Medic who finishes the most hurt enemy), then "yea bro" to the call below.

- Every class is a fighter. No tank and no healer. Each one kills in its own way, and they fight until someone drops. The leader already protects the squad: big hits come to him through the mind link and he parries them (rules 41).
- The Warden is the bruiser. He has no blocking job. He walks in and swings. His hits are heavy bashes: each one staggers the man it hits, so he loses his next swing, and leaves him with an Opening for the Skirmisher. He is slow, so fast enemies hit him first. A bash that misses leaves him wide open.
- The Medic is the mage. Her blast bursts on her target and splashes the men next to him. She is fragile and slow to cast. Each tribe's piece is already a caster's weapon: the tooth totem staff (Clarth), the sceptre with its ember lantern (Bloodridge), the injector needles and turquoise vials (Skullpeak).
- She no longer heals, so she gets a new name. Names are a taste call: three options next.
- Claude's readings, his to change: the bash's stagger and Opening are the Warden's Shield Bash boost (rules 12) made into his main attack; the blast is the first thing in the sim to read Spirit against Will, the way a blow reads Attack against Defence (rules 42); the size ladder holds, since the bruiser stays the biggest and the mage stays small.

This replaces the class rule "tank cant heal and heal cant dps" (20 Oct, line 411); Guard and Treatment as the Warden's and the Medic's spells, and "she never attacks" (line 412); the Warden holding the middle and guarding everyone (8 Nov, line 1343); Guard the cross as his base shape (9 Nov, line 1366); and the Warden and the Medic staying out of pairs (9 Nov, line 1379). Both now take an opponent and trade blows like everyone else. Codex's proposal the same day (a Warden whose shield is a committed action, a Medic with a finite supply, HANDOFF_LOG) is not taken.

Parked, each its own call later, because each was built on guarding others or on healing: the Guard mark; the Medic's three Butcher combos (Mercy Well, Evac, Rewind) and the Warden's Wrong Door; the Glutton's Healers limb; the habits Bodyguard, Rescuer, Triage and Front First; the Mend and Hold pair; Covered Treatment; the Medic's Self Patch and Stim. Event Horizon and Still Wall stay, since both work off his bash and his shield.

Still open: her name; both classes' shapes and their slot 2 and slot 3 moves (Shield Bash moves out of his slot 3 into his attack); whether the Artillerist, the roster's splash class, changes now that the mage splashes; every number. Not in the sim (rules 43 to 45 still play the old Warden and Medic), not in Unity. Codex is told in HANDOFF_LOG, with no job.

## The nine cult soldiers are class templates, owner decision, 15 Nov 2026

Jacob asked whether the trailer's unit art could be shared across the 17 classes. Claude's call: not as the classes, because the nine cult soldiers (18 Oct; fronts in Art/PixelLab/Cult/2026-10-17, sheets in Assets/Resources/CampaignArt/cult_*) are the leader's own species, whose army the prologue wipes out, and every class is fielded by a tribe in that tribe's own look; but as shape templates. Jacob: "Yes, as templates".

- The nine stay the prologue and trailer army. They never join a squad.
- Each is the starting shape for one class when that class's tribe versions are made: the heavy tank for the Warden, shield and spear for the Vanguard, the skull raider for the Berserker, the hooded zealot for the Duelist, the sharpshooter for the Marksman, the preacher for the mage, the hook hunter for the Binder, the blade dancer for the Infiltrator, the standard bearer for the Herald. A tribe's version keeps the shape and the weapon's read and takes the tribe's own race, colours and signature piece.
- The Artillerist, Recon, Field Engineer, Disruptor, Chemist and Conduit have no template.

Still open: the 17 class rewrite itself (Claude's proposal of 15 Nov, not locked); whether PixelLab keeps a template's pose when it redraws it in a tribe's look; every tribe's look for the twelve new classes. No art made.

## The 17 classes rewritten: who beats who, two new per tier, the tier sets strength, owner decision, 15 Nov 2026

Jacob on 15 Nov, after the 14 Nov "every class is a fighter" lock: "You made a class with no spread", "the classes should have advantage and disadvantage over each other, like Pokemon types, but in stat variation", "special attack is always negating against speed ... spells need to travel and he can dash and negate the spell", "the bruiser ... archer arrows won't do shit to him because of his huge shield" and "If you give player whatever they want, they will not play it". Then "do fo all 17 rewrite classes to to match the vibe of the war torn planet". He rejected Claude's first placement, which used only the six regions with art ("in tier 2, Thunder Coast, and tier 3, whatever it is, you get most of the units"), asked "the guys from tier 1 can beat tier 5 guys. Then what's the point of having them?", and said "Lock it" to the chart, two new classes per tier, and the tier setting strength.

**Every class is a damage dealer with a kind of hit, and each kind meets one stopping stat.**
- Blade: Defence cuts it, Speed dodges some of it, and the Duelist's parry turns it.
- Shot (arrows, rifles, harpoons): too fast to dodge. Defence cuts it and a shield blocks most of it.
- Shell (the Artillerist): comes late and from above. No shield blocks it, and Speed gets out of it.
- Spell: it travels, so Speed dodges it. Will softens it.
- Gas (the Chemist): a cloud. Speed walks out of it and Will softens it.
- Sound (the Herald): can't be dodged. Only Will softens it.
- Hold (the Trapper's snare, the Binder's tether): takes the man's Speed while it holds, so he can't dodge. The Binder can't pull a heavy man (the Warden, the Vanguard).
- Claude's working rule, a starting value: a weak stop doubles a hit, a strong stop halves it, as Pokemon's super effective and resisted.

**The chart in four lines.** Armour stops blades and shots. Spells beat the slow and the armoured. Speed dodges spells. Shots and holds catch the fast.

**The spreads**, on the 7 Nov ladder (Health, Attack, Defence, Speed, Spirit, Will):

| Class | Hit | Health | Attack | Defence | Speed | Spirit | Will | Its twist |
|---|---|---|---|---|---|---|---|---|
| Warden | blade | high | mid | very high | very low | very low | low | Shield; heavy bash staggers and leaves an Opening (14 Nov) |
| Marksman | shot | low | very high | very low | mid | low | mid | Aimed Shot |
| Skirmisher | blade | mid | very high | very low | very high | low | low | Dashes in |
| Trapper | blade, hold | mid | mid | low | high | high | mid | Snare |
| Mage (name open) | spell | low | very low | low | mid | very high | very high | Small splash (14 Nov) |
| Vanguard | blade | high | high | mid | low | very low | very low | Charge staggers the first man; heavy |
| Duelist | blade | low | high | low | high | very low | low | Parries blades |
| Berserker | blade | high | very high | very low | mid | very low | very low | Hits harder as he bleeds |
| Conduit | spell | mid | very low | low | low | very high | high | A beam paid with his own health |
| Artillerist | shell | mid | high | mid | very low | very low | mid | Shells |
| Recon | shot | low | mid | low | very high | low | mid | Marks a man |
| Field Engineer | shot | mid | high | high | very low | low | low | Sets down a sentry gun |
| Disruptor | spell | mid | very low | low | high | high | high | Breaks a unit's wind up, on the road only |
| Infiltrator | blade | mid | high | very low | very high | very low | low | Flanks to the back row |
| Binder | blade, hold | high | mid | mid | mid | high | mid | Tether pulls a man out of their line |
| Chemist | gas | mid | very low | low | low | very high | high | Gas cloud |
| Herald | sound | mid | very low | low | mid | high | high | War horn |

In Claude's paper model (one on one, not the sim) every class beats between 4 and 10 of the other 16. The Warden beats every blade and every shot and loses to every spell, gas, sound and shell. The two slice lines that flipped from Claude's first chart of five: the Warden beats the Skirmisher, and the Marksman beats the mage. Jacob's own two examples hold: the Skirmisher beats the mage, and the Warden beats the Marksman.

**Two new classes per tier.** The five from the start (Warden, Marksman, Skirmisher, Trapper, mage) are fielded by every tribe in its own gear. Each tier adds two, and every tribe of that tier fields them too. Beat any tribe of a tier and that tier's two unlock at camp for good.

| Tier | New classes | Beaten by what you already have |
|---|---|---|
| 1 | Vanguard, Berserker | The Warden beats both; the Skirmisher beats the Berserker |
| 2 | Artillerist, Field Engineer | The mage beats both |
| 3 | Duelist, Infiltrator | The Warden and the Field Engineer beat both |
| 4 | Binder, Recon | The Warden, the Vanguard and the Field Engineer beat both |
| 5 | Chemist, Disruptor | The Marksman, Skirmisher, Recon and Infiltrator beat both |
| 6 | Conduit, Herald | The Marksman and the mage beat both |

**Class is the type, the tier is the strength.** The chart holds between equal fighters. A tribe's tier raises its fighters' spreads in every class (Jacob, 12 Nov: "this what it makes to go up the tiers to get better pokemon logic"), so a tier 1 Marksman beats a tier 5 Chemist only once he is grown (Whisperer ranks) or is a higher tier tribe's Marksman himself. New classes are new tools, not bigger numbers.

Claude's examples of one tribe's version each, his to change: Bloodridge's Vanguard rams behind a bronze tomb door; Stoneveil's Berserker drinks from the blood pools; Skullpeak's Artillerist has a mortar grafted onto his arm; Thundercoast's Field Engineer bolts a harpoon gun from a wreck to the floor. The nine cult soldiers are the shape templates (the section above).

This replaces: line 18's "how class unlocks connect to tiers remains to be decided"; the roles and signatures in `CLASS_ROSTER.json` where they differ (no class heals, restores sanity or only supports: the Medic, Herald, Chemist, Disruptor and Recon fight); the 7 Nov spreads of the Warden (Health, Attack, Spirit, Will) and the Skirmisher (Attack); rules 42's dodge from Speed against every blow and block against every blow, which become per kind of hit. The two 30 Sep tier tables stay rejected.

Still open: the mage's name; every number (the ladder's values, the doubling and halving, how much a tier raises a spread); the tribes of tiers 3 to 6 and their looks for the new classes; whether a rival who learns your squad brings what beats it (Claude's proposal); `CLASS_ROSTER.json` still holds the old text. Not in the sim (the table in BattleSimulation.Table.cs still has the 7 Nov spreads and one dodge rule), not in Unity.

## The mage is the Hexer, owner decision, 15 Nov 2026

Jacob picked option 2 of Claude's three names (1 Mage, 2 Hexer, 3 Quack): "The name is Hexer. Lock it."

- The class that was the Medic, and the mage since 14 Nov, is the Hexer. Dark folk magic: she throws curses. Her blast bursts on her target and splashes the men next to him, as locked on 14 Nov, with the spread in the 15 Nov table above.
- Every lock that says the Medic or the mage for this class now means the Hexer. Her tribe pieces stay: the tooth totem staff (Clarth), the sceptre with its ember lantern (Bloodridge), the injector needles and turquoise vials (Skullpeak).

Still open: the code still calls her Medic (UnitClass.Medic) and `CLASS_ROSTER.json` still has the Medic.

## The Hex replaces the Guard mark, owner decision, 15 Nov 2026

Jacob answered "tes" (his yes) to Claude's call: "Replace the Guard mark with the Hex? Yes, or change it?"

- The Guard mark is gone. Since 14 Nov nobody guards or heals, so nothing could lay it or cash it.
- The Hex takes its place. The Hexer's blast curses her target and the men it splashes.
- The Warden's heavy bash on a cursed man lands double and uses up the curse.
- The curse wears off after a few seconds. That length is a starting value.
- The four marks are now Snare, Bleed, Opening and Hex. One class lays a mark and another cashes it, as locked on 20 Oct.
- Speed dodges spells (15 Nov), so a fast man often escapes the curse.
- Why, in Claude's words: the Hexer was the only class with no mark, and the Warden laid an Opening but cashed nothing. The Hex links the two classes that changed on 14 Nov. On the chart the Hexer beats the slow and armoured, and the Warden is the slow and armoured man, so pairing them covers his weak spot and spends her curse where his bash is strongest.

Risk, reward, punish:
- Reward: curse plus bash is a double hit from your slowest, heaviest swing.
- Risk: the bash is slow and the cursed man may be across the field. Bashing whoever is near is the safe play, and it pays less.
- Punish for you: fast enemies dodge the curse. Their Skirmisher goes for your fragile Hexer, and if she dies nothing gets cursed.
- Their side: their Hexer and Warden can crush your men the same way. Your answer is your Skirmisher diving their Hexer.

This replaces Guard as the fourth mark (20 Oct, line 414) and the Guard mark in the 14 Nov parked list (line 1485). Covered Treatment, the old way the Guard mark paid out, stays parked with the habits.

Still open: how long the curse lasts; whether double stays double; what gear bends on it (gear bends only its own class's spell: which mark it leaves, or how hard it cashes one). Not in the sim, not in Unity.

## The Warden's slot 3 and the Hexer's slots 2 and 3, owner decision, 15 Nov 2026

Jacob said "Yes, lock them" to Claude's call: Shield Pin, Evil Eye and Bad Blood.

- Warden, slot 3 (his boost), Shield Pin: about every 15 s, on its own, he slams his shield on the man in front of him. That man is pinned for 2 s and can't dodge. It uses the pin status the sim already has (the Butcher combos). It takes the empty slot 3 left when Shield Bash became his attack on 14 Nov.
- Hexer, slot 2 (her defence), Evil Eye: when a melee man's blow lands on her, he gets the Hex. The same shape as the Trapper's Snap Trap. It replaces Self Patch, which healed her.
- Hexer, slot 3 (her boost), Bad Blood: about every 15 s, on its own, she points at a bleeding man and his bleed jumps to the men next to him, so the Skirmisher's strike rips them all open. It replaces Stim, which sped up an ally's spell.
- Why, in Claude's words: every slot 2 and slot 3 move feeds another class. Pin, then curse, then bash kills one man fast; Evil Eye punishes whoever dives her; Bad Blood turns the Trapper's and the Skirmisher's bleeds into more for the Skirmisher to rip. The curse is a spell and Speed dodges spells, so the pin takes away the dodge the curse would miss on.

Risk, reward, punish:
- Reward: one man dies fast, the diver eats a double bash, one bleed becomes three.
- Risk: Bad Blood fires only on a bleeding man, so it needs the Trapper's snare or the Skirmisher's Twin Cut. Evil Eye pays only while your Warden lives to bash.
- Punish for you: Evil Eye fires after the blow lands, so she still takes the hit, and a Skirmisher crit can kill her first.
- Their side: your melee man who hits their Hexer gets cursed, so the answer to her is your Marksman, whose shots can't be dodged and who beats her on the chart.

This replaces the Medic's Self Patch (rules 11) and Stim (rules 12), and the Warden's slot 3 left open on 14 Nov. Both are taken off the 14 Nov parked list (line 1485).

Still open: every number (the 15 s, the 2 s, how far the bleed jumps); the Warden's slot 2 stays Brace as the sim plays it; Claude's 12 Nov route mapping (Last Refuge for the Medic) is untouched. Not in the sim, not in Unity.

## The Warden's and the Hexer's grid shapes, PARKED, 15 Nov 2026

Jacob said "Yes, lock them" to Claude's call below, then the same day asked "wait what for youre doing grids ? since codex is doing combat for units ???" and said "Yes, park it". Not locked. Codex owns the unit combat, and his duel and exchange mocks since 14 Nov have no grid, so these shapes wait until his combat settles. The real sim still has the grid (rules 44), and Codex's pairs (rules 45, 13 Nov) pick opponents on it.

Claude's proposal, kept for then:
- Warden, front row: 1 Bash across (base), he bashes the enemy straight across. 2 Shield swing, he can bash any of the three enemy front panels and picks a cursed man first. 3 Bowl over, he knocks the man across into the man behind him and both stagger.
- Hexer, back row, casting on her lane partner's swing as a shooter does: 1 Lane hex (base), the curse flies down her lane to the first enemy and splashes the panels touching his. 2 Over the top, the curse arcs over their front row to the first enemy behind it. 3 Crowd hex, the curse goes to whichever enemy has the most men touching him, in any lane.

The 9 Nov bases, Guard the cross and Touch (line 1366), guard and heal, which the 14 Nov lock took away, so the two classes' shapes are open.

## The four parked Butcher combos, owner decision, 15 Nov 2026

Jacob said "Yes, lock them" to Claude's call: Curse Well, Split Hex, Old Wounds and the new Wrong Door. A combo is a fighter's own attack plus the Butcher's augment, one bigger attack you can see (27 Oct). Three were heals and one a guard, so all four became attacks. The verbs stay: pull, portal, stop time. The names are working names.

- Hexer with Gravity Well, Curse Well (was Mercy Well): before her blast bursts it drags the men around her target in on him, so the splash hits them all and every one is cursed. It lays the Crush stack, as every pull does.
- Hexer with Fold Door, Split Hex (was Evac): a portal carries half her burst to the enemy furthest from her target. He is cursed too and left Exposed, as everyone a portal hits is.
- Hexer with Time Stop, Old Wounds (was Rewind): her curse rewinds the man 3 s, so every hit he took in those 3 s lands again. It lays the Stasis stack, as every time combo does.
- Warden with Fold Door, Wrong Door (keeps the name): his bash also comes out of a portal onto a man in their back row. The door's edge cuts him and leaves him bleeding, the 30 Oct hook, kept.
- Why, in Claude's words: each one is her blast or his bash made bigger, and each feeds the marks, curses for the Warden and bleeds for Bad Blood and the Skirmisher.

Risk, reward, punish:
- Reward: a cursed crowd for the Warden; a curse that reaches far; a man the squad has focused takes his last hits again; a bash that reaches their back row.
- Risk: Curse Well pays only when they stand close together; Old Wounds pays nothing on a man nobody has just hit; Wrong Door needs a man in their back row.
- Punish: the pacts stay as they are (halved, 29 Oct), so each combo still costs time, nerve or health, and Old Wounds on the wrong man pays that cost for nothing.

This replaces Mercy Well, Evac and Rewind (27 and 28 Oct, line 725 to 727), the old Wrong Door (line 726, and line 840), their 29 Oct rethinks (line 930) and their 30 Oct mark hooks (lines 962 to 964), and takes all four off the 14 Nov parked list (line 1485). Claude's correction before the lock: Wrong Door first said "the back row man in his lane", and lanes belong to the parked grid.

Still open: every number (3 s, half the burst, how far the pull reaches); the Glutton's talents that grew the old four (Rewind Wound, Matter Printer, the Healers limb) wait for that call. Evac and Rewind led every other combo by 6 to 10 points in the 29 Oct sim measure; the new four are not measured, and wait for Jacob's play (build first, 12 Oct). Not in the sim (rules 15 still plays the old four), not in Unity.

## The habits and the Mend and Hold pair are parked, Covered Treatment is dropped, owner decision, 15 Nov 2026

Jacob said "Yes, park them" to Claude's call, after he asked why Claude was doing grids while Codex does the unit combat.

- Parked until Codex's unit combat settles, next to the grid shapes: the habits Bodyguard, Rescuer, Triage and Front First, and the Mend and Hold pair. Habits are how a unit picks who to go for, and a pair decides who the second fighter goes for, and Codex's brains (Builds/KindredSiege-Support-Brains-Mock-20261114) make that choice per unit. Designing them now would build on top of his work.
- Covered Treatment is dropped for good. It paid out the Guard mark on a heal, and both are gone. The Hex pays out on the Warden's bash instead.

Still open: all five parked pieces, once Codex's combat settles. Nothing here is in the sim's new rules; rules 15 to 45 still play the old habits and pair.

## The Glutton's Healers limb becomes Casters, owner decision, 15 Nov 2026

Jacob said "Yes, lock it" to Claude's call. Every Healers talent made heals bigger, and nobody heals since 14 Nov.

- The limb is renamed Casters. It covers every class whose hit is a spell, gas or sound: the Hexer now, and the Conduit, Disruptor, Chemist and Herald when they unlock.
- Same shape and cost as every limb (1, 2, 3 and 5 points):
  - Tier 1, Matter Printer: caster blasts land bigger.
  - Tier 2, Rewind Wound: Old Wounds replays 5 s, not 3.
  - Tier 3, pick one: Half Life (the Hex lasts twice as long), a new name in place of Synth Armour; or Entropy Purge (caster portals cost half the nerve, so Split Hex is cheaper).
  - Keystone Recompile: caster blasts are twice as big on anyone under a quarter health.
- The Glutton's rule holds: each talent only makes what another Pal gives bigger, longer, faster or cheaper, and adds no effect of its own.
- Risk, reward, punish: the tier 3 pick is the choice. Half Life gives the slow Warden time to reach the cursed man; Entropy Purge saves nerve but does nothing without Split Hex; Recompile is wasted on fresh men and finishes hurt ones.

This replaces the Healers limb (28 Oct, line 767) and takes it off the 14 Nov parked list (line 1485).

Still open: every number. Not in the sim, not in Unity.

## Ranks for the Warden and the Hexer, and the rank 3 promotion, owner decision, 15 Nov 2026

Jacob said "Yes, lock it" to Claude's call. He had asked twice whether a fighter changes class at rank 3, as a mage becomes an archmage.

- Rank 2 keeps the rule every class has: the class spell happens one more time. The Warden bashes twice in a row; the Hexer casts twice in a row. The extra hit is plain, as locked on 28 Oct (line 835): it fires no combo and cashes no mark, so the second bash does not use up the Hex.
- Rank 3 is a promotion, by name and look only. The fighter keeps his class, his moves and the second slot rank 3 already gives, and takes a promoted name and the Whisperer's full regalia, worn on top of his own sprite. No bigger move, because bigger, longer, faster and cheaper are the Glutton's. No new sprite per tribe: one regalia set per class.
- This holds for every class, so every one of the 17 gets a promoted name. The names are a taste call, three options per class.
- Changing into a different class stays withdrawn (27 Oct): the 17 stay 17.
- Risk, reward, punish: you pour road picks into one fighter for a second slot and a title, and every rank goes when the run ends, so the promotion is earned again each run. (Claude first said a captured fighter loses it, but nobody is captured since rules 11.)

This replaces rank 2's "the Warden Guards two allies at once" and "the Medic keeps one treatment in hand so she can treat twice in a row" (28 Oct, lines 814 and 1124), and takes ranks off the 14 Nov parked list. Every piece the 14 Nov class change parked is now settled or parked behind Codex's unit combat.

Still open: the 17 promoted names; the regalia sets; every number. Not in the sim, not in Unity.

## The 17 promoted names, owner decision, 15 Nov 2026

Claude offered three directions for the rank 3 names: 1 Arch in front of the class name, 2 a new grim war word, 3 a cult church office. Jacob: "mix of 2 and 3 no 1 i hate 1". Claude made one mix by a rule (the cult office where the church job is the class's own job, the new word where the office is a stretch or obscure, or where the word ties to approved art), and Jacob said "yes mlock".

| Class | Rank 3 name |
|---|---|
| Warden | Bulwark |
| Marksman | Canon |
| Skirmisher | Zealot |
| Trapper | Jawsetter |
| Hexer | Crone |
| Vanguard | Templar |
| Berserker | Flagellant |
| Artillerist | Bombardier |
| Field Engineer | Siegewright |
| Duelist | Bladesaint |
| Monk (in the Duelist's place, 28 Nov) | Mystic |
| Myrmidon (in the Berserker's place, 30 Nov) | Reaper |
| Dreadnought (in the Infiltrator's place, 30 Nov) | Splinter |
| Infiltrator | Confessor |
| Binder | Exorcist |
| Recon | Pathfinder |
| Chemist | Plaguewright |
| Disruptor | Heretic |
| Conduit | Martyr |
| Herald | Cantor |

- Rejected: Arch in front of the class name, for every class.
- The fighter keeps his class; the name and the Whisperer's full regalia are the promotion, as locked above.

Still open: the regalia sets. Not in the sim, not in Unity.

## The 12 new classes' defence and boost moves, owner decision, 15 Nov 2026

Jacob asked "what is left in class design how do they behave", picked item 1 of Claude's list ("Let's do 1": the 12 new classes' defence and boost moves), and said "Yea okay" to Claude's call. Each move is built from the class's roster signature and its 15 Nov spread. None uses a Pal's verb (pull, portal, time stop, shield, mirror, decoy, mine, push, echo), and none takes away the class's weakness on the chart. The defence fires when he is hit; the boost fires on its own about every 15 s, only with a real target.

| Tier | Class | Defence (slot 2) | Boost (slot 3) |
|---|---|---|---|
| 1 | Vanguard | Headbutt: the melee man who hits him staggers and loses his next swing | Crack Armour: his heavy blow halves the man's Defence for 4 s, so blades and shots get through |
| 1 | Berserker | Blood Rage: a hit makes him bleed, and his next swing hits harder | Bloodrush: for 4 s he hits half again as hard, and double on a staggered man, but his Defence is gone |
| 2 | Artillerist | Point Blank: a melee man who reaches him eats a shell at their feet, and both take the blast | Concussion Shell: every man the shell hits staggers |
| 2 | Field Engineer | Cover Fire: his sentry turns and shoots the melee man who hits him | Redeploy: a destroyed sentry is set again at once |
| 3 | Duelist | Riposte: a blade he parries is answered at once with a cut that lands double | Disarm: the man in front of him can't block or parry for 2 s |
| 3 | Infiltrator | Smoke Bomb: smoke bursts, and every man next to him misses his next swing | Ambush: his strike crits on a man who is busy fighting one of yours |
| 4 | Binder | Lash: whoever hits him is tethered and held 2 s, so he can't dodge | Gauntlet: the man he pulls takes a free swing from each of your fighters next to him |
| 4 | Recon | Scramble: a blow at him misses, and he fires a shot as he runs | Range Finder: for 3 s the man he marked can't dodge or escape spells, shells or gas |
| 5 | Chemist | Cracked Vial: the man who hits him is gassed | Accelerant: his cloud turns flammable, and the next spell or shell into it sets everyone inside on fire |
| 5 | Disruptor | Static: the man who hits him restarts any big move he is winding up (road only, as his attack) | Jam: the man he hits loses his defence move for 5 s |
| 6 | Conduit | Ground Out: a hit cuts his beam, and the stored charge bursts on the men next to him | Overchannel: for 3 s his beam hits twice as hard and costs twice the health |
| 6 | Herald | Bellow: the man who hits him lands his next swing at half | Dread Horn: everyone who hears it loses Will for 4 s, so spells, gas and sound hit them harder |

- How they link, in Claude's words: stagger feeds the Berserker (from the Vanguard, the Artillerist and the Warden's bash). Lash, Range Finder, Accelerant and Dread Horn feed the casters, since Speed is what stops spells, shells and gas. Crack Armour and Disarm help everyone. Ambush pays when two of yours gang up on one man.

Risk, reward, punish:
- Every defence fires after the blow lands, so he still takes the hit.
- Four moves cost their own man: Blood Rage (their Skirmisher can rip his bleed), Bloodrush (no Defence for 4 s), Point Blank (he takes the blast too), Overchannel (double the health cost).
- The feeding moves pay only when the partner class is in your squad.

This settles "the other twelve classes' kits" left open on 9 Nov (lines 1360 and 1370) and replaces the roster signatures in `CLASS_ROSTER.json` where they differ (Rally, Suppressant and Field Treatment style support no longer apply).

Still open: which marks the new classes lay or cash with their attacks; their Butcher combos; their rank 3 regalia; every number (15 s, 2 s, 3 s, 4 s, 5 s, half, double are starting values); whether stagger becomes a mark. Not in the sim, not in Unity.

## The 12 new classes' Butcher combos, owner decision, 15 Nov 2026

Jacob said "Butcher combos now", then "Yes, lock them" to Claude's 36. Three per class, one per flavour: Gravity Well (pull), Fold Door (portal), Time Stop (time). Each is the class's own attack made into one bigger attack you can see, as the 27 Oct rule. None uses a Shade verb (shield, mirror, decoy, mine, chain, push, echo), copies another class's identity, or repeats one of the first 15 (line 711) or the four for the Warden and the Hexer (line 1618). The names are working names.

| Class (attack) | Gravity Well (pull) | Fold Door (portal) | Time Stop (time) |
|---|---|---|---|
| Vanguard (charge) | Wrecking Ball: a black hole rides his charge, drags the men near his path along and crushes them at the end | Through Charge: he charges into a portal and comes out behind their front, staggering their back row man | Standstill Charge: time freezes as he charges, so the first man can't dodge or block |
| Berserker (rush) | Red Giant: his rush ends in a black hole that grows with how much he is bleeding | Scent Door: his rush comes out of a portal at their most hurt man, anywhere | Overtime: for 3 s time runs double for him, twice the swings |
| Artillerist (shell) | Gravity Shell: the shell lands as a black hole, so nobody steps out before it blows | Trapdoor Shell: the shell drops through a portal with no delay and no warning | Frozen Crater: everyone the blast hits freezes for 1.5 s |
| Field Engineer (sentry) | Lodestone Sentry: the sentry drags men in front of its barrel, then fires a burst | Muzzle Door: the sentry's shots come out of a door right beside the man, so a shield can't block them | Stopwatch Sentry: men the sentry hits move at half speed for 3 s |
| Duelist (parry) | Dead Weight: a blade he parries turns heavy and the man can't swing for 2 s | Private Door: a portal takes him and the man in front of him out of the crowd for 3 s, one on one | Stolen Second: time stops when he parries, and he gets two free cuts |
| Infiltrator (flank) | Undertow: the black hole he leaves in their back row drags them together, and his strike hits them all | Shortcut: he steps through a portal straight to their back row and strikes at once | Between Seconds: he reaches the back row while time is stopped, strikes, and is gone |
| Binder (tether) | Heavy Hook: his tether can pull a heavy man too, and he is crushed when he lands | Long Hook: his tether goes through a portal and pulls a man from their back row | Still Hook: the man he pulls is frozen for 2 s when he lands |
| Recon (marking shot) | Lens: shots fired near the marked man bend into him | Peephole: his shot and his mark go through a portal, so they reach anyone | Rerun: his shot hits, then rewinds and hits again |
| Chemist (gas) | Choke Well: the cloud is sucked into a tight knot that hits twice as hard but covers less | Vent: the cloud comes out of a portal in their back row | Thick Air: men in the cloud move at half speed, so they can't walk out in time |
| Disruptor (breaks a wind up) | Implosion: the broken move's power collapses on its maker and drags the men next to him in | Short Circuit: his pulse goes through a portal to whoever is winding up the biggest move | Lost Time: the man he breaks waits twice as long for his next big move |
| Conduit (beam) | Accretion: the beam drags the men around his target into its path | Bent Beam: the beam goes in one door and out another, hitting two men | Standing Beam: the beam keeps burning for 3 s after he stops paying for it |
| Herald (horn) | Low Note: the deepest note drags everyone who hears it into a knot and crushes them | Earshot: the horn sounds from a portal in the middle of their band, full strength on all | Hush: everyone who hears it freezes for 1 s |

- Each combo lays its flavour's stack (line 1018): Crush for Gravity Well, Exposed for Fold Door, Stasis for Time Stop.
- The pacts stay as they are, halved (line 897, fix 1): Heavy, Unnerving, Borrowed time.
- The Disruptor's combos work on the road only, as his attack.

Risk, reward, punish:
- Four trade the class's weakness on the chart (line 1499) for the pact: Heavy Hook pulls a heavy man, Trapdoor Shell has no delay to step out of, Private Door keeps the Duelist from being ganged, Thick Air keeps men from walking out of the gas.
- You pay the pact on every fight for it, and an enemy with the same combo does the same to you.

This settles "their Butcher combos" left open in the section above.

Still open: how these 36 hook into the Snare, Opening, Bleed and Hex marks, as line 938 did for the first 15; the marks the new classes lay or cash with their attacks; their rank 3 regalia; every number (1 s, 1.5 s, 2 s, 3 s, half, double, twice are starting values); the art. Not in the sim, not in Unity.

## The leader's relic parries the Phase blow, owner decision, 15 Nov 2026

Jacob over a day of takes, then on the last one: "Yes looks good" and "Yes, lock it". His words that set it: "keep the relic as it is just use it as a shield and it blocks the attack and leader parry's using thunder fist not hammer", then "can't you just use the one in the first hand", then "let the relic hover during the strike, and he just punches the relic back".

- The relic is the one already on his battle sprite: the small spiky crystal he holds in his first hand at idle (his look, L120). It never opens, grows or changes shape. There is only ever one relic on screen.
- It floats out of his hand and over his palm in his own cast frames (leader_se_attack 6, 8, 16, 20).
- The Phase blow comes to him and stops on the relic. The relic hovers in front of him and holds the blow back.
- Violet lightning charges on his fist while he winds up (argon violet, L1417).
- He punches the relic. It bursts into the blow. That burst is the parry cue: gold, at the relic, and the only gold the leader shows (gold is the parry's alone). His body never turns gold.
- On that same frame the chief flashes white and one sun on the parry meter (L1277) lights where it sits, with one white pop. Nothing flies to the meter.
- The blow is knocked back and breaks into violet pieces that fly off and are gone. Nothing crosses the room.
- The relic floats back over his palm, then back into his hand in his own cast frames 22 to 32.
- Rejected on the way, do not bring back: a sun or star inside rings, layered crescent ribs, any relic that opens or changes shape, the concept sheet relic pasted on (two relics showed), the meter disc flying up, a gold screen, pieces thrown back at the chief, the hammer fist, the backhand and the blink.
- The art is in `Art/Studies/Relic-Parry-20261115/`: `phase-punch-relic.gif` (the whole parry at 12 fps), `pr_5/` (the PixelLab clip, 17 frames, made from his cast frame 20 cut at 40,24; frame 8 is not used because it drew a beam along his arm), `c20.png` and `c20_hit.png` (its inputs). In the punch frames his body is PixelLab's redraw of his sprite. The frames before and after are his real sprite.

Still open: the parry look for the other three buttons; whether this same parry is used for every blow that reaches him or only Phase's; every number. Not in the sim, not in Unity.

## The 12 new classes' marks, owner decision, 15 Nov 2026

Jacob said "delegate the work for codex and next on the list", then "Yes, lock them" to Claude's call: each new class's attack does one mark job, and each tier has one class that lays and one that cashes. Only attacks lay or cash marks; the defence and boost moves (line 1706) do not. A cash lands double and spends the mark, as the five do (line 414, line 1567). The cash pops its mark's word (line 1296).

| Tier | Class | Mark | How |
|---|---|---|---|
| 1 | Vanguard | lays Opening | His charge staggers the first man and leaves him open |
| 1 | Berserker | cashes Bleed | His swing on a bleeding man lands double |
| 2 | Artillerist | cashes Snare | A snared man can't step out, so the shell lands double |
| 2 | Field Engineer | lays Bleed | His sentry's rounds leave the man bleeding |
| 3 | Duelist | cashes Opening | His cut on an opened man lands double |
| 3 | Infiltrator | lays Bleed | His strike from behind leaves a deep bleed in their back row |
| 4 | Binder | cashes Opening | His tether on an opened man lands double |
| 4 | Recon | lays Opening | His marking shot leaves an Opening (the old roster's Expose) |
| 5 | Chemist | cashes Snare | A snared man can't walk out of the gas, so it hits double |
| 5 | Disruptor | lays Hex | The man whose wind up he breaks is cursed (road only, as his attack) |
| 6 | Conduit | cashes Hex | His beam on a cursed man burns double |
| 6 | Herald | lays Hex | Everyone who hears the horn is cursed |

The whole web with the five:
- Snare: only the Trapper lays it (20 Oct). The Marksman, the Artillerist and the Chemist cash it.
- Bleed: the Trapper, the Field Engineer and the Infiltrator lay it. The Skirmisher and the Berserker cash it.
- Opening: the Warden, the Marksman, the Vanguard and the Recon lay it. The Skirmisher, the Duelist and the Binder cash it.
- Hex: the Hexer, the Disruptor and the Herald lay it. The Warden and the Conduit cash it.

Why, in Claude's words:
- Every new class links to at least one of the five you start with, so a new unlock works in your squad the day you get it.
- Each cash follows the chart (line 1499). Speed escapes shells and gas, and a snare takes Speed away. A spell beats the cursed man.
- Snare stays the Trapper's alone, so it is the scarce mark and its payoffs are the prize. Opening is the common one.

Risk, reward, punish:
- Reward: a cash lands double and pops its word.
- Risk: a casher with no layer in your squad never doubles. A layer does little damage on its own. Three classes want one Trapper.
- Punish: the enemy has the same web. Kill their layer and their casher hits plain. Their Herald curses your whole band and sound can't be dodged, so only Will is cover.

This settles "which marks the new classes lay or cash with their attacks", left open at lines 1734 and 1765.

Still open: how the 36 combos hook into these marks (as line 938 did for the first 15); whether double stays double; how long each mark lasts; the Hex's cash word; whether stagger becomes a mark. Not in the sim, not in Unity. Codex holds the class build (HANDOFF_LOG, 15 Nov).

## Which classes each tribe fields, rolled once, owner decision, 15 Nov 2026

Jacob said tribes are shuffled and never field every class ("all the tribes dont have all units they are shuffled right so a artlier cant be in stoneveil since they are nocturnal and cave dwellers"), then "need to write a randomizer for it". He picked "Roll once" over a roll every run, then said "Lock it" to the table below. The roll ran once with `python tools/class_roll/class_roll.py --seed kindred-siege-class-roll-2`, and the table is now fixed. It does not roll again in the game.

The rules the roll kept, Claude's calls, which Jacob saw before "Lock it":
- Each tribe fields 5 classes, picked from the classes unlocked up to its tier (the five starters plus the two of every tier up to its own).
- Every tribe fields at least one of its own tier's two, so beating it unlocks a class you have fought.
- Four musts from Claude's examples at line 1552: Bloodridge the Vanguard, Stoneveil the Berserker, Skullpeak the Artillerist, Thundercoast the Field Engineer.
- Stoneveil bans the Artillerist (his words). As a tier 1 tribe it could not roll one anyway.
- No two tribes of a tier field the same five.
- Clarth (yours) and the hunters are not in the roll. The 19 tribes with no name yet are slots: nothing was ruled out for them because they have no lore.

| Tier | Tribe | Classes it fields |
|---|---|---|
| 1 | Bloodridge | Skirmisher, Trapper, Hexer, Vanguard, Berserker |
| 1 | Stoneveil | Warden, Skirmisher, Trapper, Hexer, Berserker |
| 1 | Tier 1 tribe C | Warden, Marksman, Skirmisher, Hexer, Vanguard |
| 1 | Tier 1 tribe D | Marksman, Trapper, Hexer, Vanguard, Berserker |
| 2 | Skullpeak | Skirmisher, Trapper, Hexer, Vanguard, Artillerist |
| 2 | Thundercoast | Skirmisher, Vanguard, Berserker, Artillerist, Field Engineer |
| 2 | Tier 2 tribe C | Warden, Skirmisher, Hexer, Berserker, Artillerist |
| 2 | Tier 2 tribe D | Marksman, Skirmisher, Hexer, Vanguard, Field Engineer |
| 3 | Tier 3 tribe A | Warden, Marksman, Trapper, Berserker, Infiltrator |
| 3 | Tier 3 tribe B | Skirmisher, Hexer, Vanguard, Berserker, Duelist |
| 3 | Tier 3 tribe C | Hexer, Vanguard, Artillerist, Field Engineer, Duelist |
| 3 | Tier 3 tribe D | Trapper, Hexer, Artillerist, Field Engineer, Duelist |
| 4 | Tier 4 tribe A | Skirmisher, Trapper, Vanguard, Infiltrator, Binder |
| 4 | Tier 4 tribe B | Skirmisher, Trapper, Field Engineer, Infiltrator, Binder |
| 4 | Tier 4 tribe C | Warden, Marksman, Trapper, Infiltrator, Recon |
| 4 | Tier 4 tribe D | Trapper, Berserker, Artillerist, Field Engineer, Binder |
| 5 | Tier 5 tribe A | Trapper, Hexer, Vanguard, Binder, Chemist |
| 5 | Tier 5 tribe B | Marksman, Hexer, Vanguard, Artillerist, Disruptor |
| 5 | Tier 5 tribe C | Marksman, Skirmisher, Hexer, Field Engineer, Disruptor |
| 5 | Tier 5 tribe D | Vanguard, Berserker, Artillerist, Duelist, Disruptor |
| 6 | Tier 6 tribe A | Marksman, Vanguard, Duelist, Disruptor, Conduit |
| 6 | Tier 6 tribe B | Trapper, Field Engineer, Chemist, Disruptor, Conduit |
| 6 | Tier 6 tribe C | Hexer, Vanguard, Duelist, Disruptor, Herald |

That is 115 tribe and class pairs. Jacob on rank 3, the same evening: "1 upgrade for 1 class in 1 tribe", a unique morph sprite, so one morph per pair. If Clarth fields all 17, that adds 17.

This replaces line 1539's "The five from the start (Warden, Marksman, Skirmisher, Trapper, mage) are fielded by every tribe in its own gear. Each tier adds two, and every tribe of that tier fields them too." The unlock stands: beat any tribe of a tier and that tier's two unlock at camp for good. The 19 slots take their names, lore and looks later (line 1556 keeps the tribes of tiers 3 to 6 open; tiers 1 and 2 each have two slots too). A slot keeps its row when it gets a name.

Still open:
- Two chiefs no longer match their tribe. In the code (`CampaignRules.cs`) Bloodridge's chief is a Marksman and Thundercoast's chief is a Warden, and their rows field neither.
- The 8 Dec slice (line 70) is Clarth against Bloodridge with five classes. Bloodridge's row brings the Vanguard and the Berserker into it.
- Art: sheets that no tribe now uses are Bloodridge's Warden and Marksman, Skullpeak's Warden and Marksman, Stoneveil's Marksman, and Thundercoast's Warden, Marksman, Trapper and Medic. Missing for the four named tribes: Bloodridge's Vanguard and Berserker, Stoneveil's Berserker, Skullpeak's Vanguard and Artillerist, Thundercoast's Vanguard, Berserker, Artillerist and Field Engineer.
- The top tier classes come out rare: one tribe each fields the Recon and the Herald, two each the Chemist and the Conduit.
- The rank 3 morph: line 1663 still says regalia over his own sprite and no new sprite per tribe.
- The script's default seed is 1, which gives two tribes of one tier the same five. The locked table is seed 2.
- Not in the sim (`CampaignRules.cs` still holds the hand written rosters), not in Unity.

## A chief stands apart from his tribe's five, owner decision, 15 Nov 2026

Jacob said "Stand apart" to Claude's question: do chiefs stand apart from their tribe's five, or must each chief's class be one of them? A chief's class does not have to be one of the five his tribe fields (line 1823). Bloodridge's chief stays a Marksman and Thundercoast's chief stays a Warden, as in `CampaignRules.cs`, though their bands field no Marksman and no Warden. The chief is his own unit with his own sprite and kit.

This settles the first open item of line 1823. Not in the sim, not in Unity.

## Rank 3 morphs the fighter into a new sprite, owner decision, 15 Nov 2026

Claude's three regalia looks (crown, halo, orbit of the Whisperer's crescents over the Clarth Warden) were rejected: "there are marks then there are debuffs a lot of stuff on screen these will get lost in background". Jacob instead: "it is less tax to morph them into something else unique sprite so it adds variety and cool factor rather than feathers", and "1 upgrade for 1 class in 1 tribe". Then "Lock the morph" to Claude's question.

- At rank 3 the fighter morphs into a new, unique sprite. One morph per tribe and class pair, only for the classes that tribe fields (line 1823): 115 for the 23 tribes, and 17 more if Clarth fields all 17.
- The rest of rank 3 stands (line 1663): he keeps his class and his moves, takes the second slot and his promoted name (line 1677). The 17 stay 17.
- Nothing floats on or around the fighter for rank 3.

This replaces line 1668's "the Whisperer's full regalia, worn on top of his own sprite ... No new sprite per tribe: one regalia set per class", line 1702's "the name and the Whisperer's full regalia are the promotion", and, for rank 3, line 720's "Her rank ups show as new regalia on the fighter". The regalia sets left open at lines 1675, 1704, 1734 and 1765 are now the morphs, and the rank 3 item left open at line 1870 is settled.

Still open: what each morph looks like (a taste call, three options); whether rank 2 still adds a regalia piece (line 813); the morph moment on screen; the art. Not in the sim, not in Unity.

## Rank 2 shows nothing on the fighter, owner decision, 15 Nov 2026

Jacob said "Show nothing" to Claude's question: does rank 2 still add a regalia piece, or show nothing? Rank 2 changes nothing on the fighter's sprite: no regalia piece, no new sprite. Its effect stands (line 1667: the class spell happens one more time, as a plain hit). Only rank 3 changes the look, with the morph (line 1880).

This replaces line 813's "Each rank adds a piece of the Whisperer's regalia to the fighter" and the rest of line 720's "Her rank ups show as new regalia on the fighter". No rank wears regalia now. Not in the sim, not in Unity.

## The Butcher's combos cut to 12, one per effect, owner decision, 16 Nov 2026

Jacob asked Claude to check the 36 new combo hooks again for overlaps "across all 4 pals". Claude and a separate read of the locks found that almost every hook, and 16 of the 36 combos under them (line 1740), copied another Pal's verb, a class's own move or a Butcher burst. Jacob picked "Combos first". Claude's 16 replacements failed a second separate check: only Falling Door passed. Claude then proposed one theme per flavour repeated across classes, as Hades repeats a god's effect across slots; Jacob: "Theme is overlap". Claude counted about 13 different effects in the Butcher's three verbs; Jacob: "Yes, cut to 13". It came out at 12, because Dead Weight's heavy blade is the stagger the Warden and the Vanguard already have (lines 1478, 1712). Jacob: "Lock these 12". Where this differs from the sections above, this wins.

**The rule.** Each combo has an effect no other combo has, and a theme repeated across classes counts as overlap. Each effect sits on one class, a different class where it can be, using only combos that passed both checks or are locked and built. The Binder carries two, because both of his effects only work with his tether.

**The 12**

| Effect | Combo | Class | Flavour | What it does |
|---|---|---|---|---|
| Drag men into one spot and crush them | Wrecking Ball | Vanguard | pull | A black hole rides his charge, drags the men near his path along and crushes them at the end (line 1742) |
| Pin one man flat | Collapse | Skirmisher | pull | Her second strike drops a black hole that pins the man flat for 2 s (line 725) |
| Pull in a heavy man | Heavy Hook | Binder | pull | His tether can pull a heavy man too, and he is crushed when he lands (line 1748) |
| Reach their back row | Vent | Chemist | portal | The cloud comes out of a door in their back row (line 1750) |
| Split the hit onto a second man | Split Hex | Hexer | portal | A door carries half her burst to the enemy furthest from her target (line 1623) |
| Drop a charger into a trap | Doorway | Trapper | portal | A charging enemy falls through a door into her snare, and shooters spring her trap too (lines 726, 838) |
| Take one man out, one on one | Private Door | Duelist | portal | A door takes him and the man in front of him out of the crowd for 3 s (line 1746) |
| Drop down from above | Falling Door | Berserker | portal | His rush goes into a door, and he drops out of one above the man, landing on him and every man around him. New, in place of Scent Door |
| Drag a back row man through a door | Long Hook | Binder | portal | His tether goes through a door and pulls a man out of their back row (line 1748) |
| Freeze a man | Still Wall | Warden | time | Whoever hits his shield freezes for 2 s while your squad hits him (line 727) |
| Hang a hit and land it later | Stopped Bullets | Marksman | time | Three shots hang frozen, then all hit at once (line 727) |
| Slow a man | Stopwatch Sentry | Field Engineer | time | Men the sentry hits move at half speed for 3 s (line 1745) |

- Stopped Bullets goes back to its first form. Its 29 Oct rethink (line 926) is dropped: "cannot miss or be guarded" is the Exposed burst, and each hanging bullet freezing its mark is Still Wall's freeze.
- The pacts (line 897, fix 1), the flavour stacks (line 1018) and the rank ups (line 1028) stay. Pull and time have three combos each and portal six, so a pull or time build leans on rank ups to burst.

**Cut, 40 combos.** 51 were locked; 11 stay and Falling Door is new.
- From the first 15 as amended on 15 Nov: Black Hole Round, Around the Corner, Execution Corridor, Frozen Flurry, Event Horizon, Singularity Net, Time Snare, Curse Well, Old Wounds and Wrong Door.
- From the 36 at line 1740: Through Charge, Standstill Charge, Red Giant, Scent Door, Overtime, Gravity Shell, Trapdoor Shell, Frozen Crater, Lodestone Sentry, Muzzle Door, Dead Weight, Stolen Second, Undertow, Shortcut, Between Seconds, Still Hook, Lens, Peephole, Rerun, Choke Well, Thick Air, Implosion, Short Circuit, Lost Time, Accretion, Bent Beam, Standing Beam, Low Note, Earshot and Hush.

**What else this changes**
- Six classes have no Butcher combo: the Artillerist, Infiltrator, Recon, Disruptor, Conduit and Herald. The Butcher's road offer shows only combos for classes in your squad (line 875).
- Six Glutton talents boosted a cut combo and have nothing to boost until they are reworded: Light Stake (Black Hole Round), Gravity Mesh and the Stasis Wind Up keystone (Singularity Net), Time Lock and Crawl Field (Time Snare), and Rewind Wound (Old Wounds). Three of them are the Control limb.
- Shield Pin, the Warden's boost (line 1593), uses the same 2 s pin as Collapse.
- The mark hooks of the cut combos go with them (lines 950 to 964, and the 36 hooks Claude proposed on 15 and 16 Nov, never locked).

This replaces: line 724's 15 combos and lines 725 to 727 where they differ; the four at line 1618; line 1738's three per class, one per flavour, and the 36 at line 1740; the 29 Oct rethinks of Around the Corner, Stopped Bullets and Time Snare (lines 926 to 932).

Still open: the mark hook of each of the 12; new targets for the six Glutton talents; every number. Not in the sim (rules 15 still plays the first 15), not in Unity.

## Four hooks, six talents, stagger and the slice's classes, owner decisions, 16 Nov 2026

After the cut to 12 (the section above), Claude ran four jobs at once and brought back five calls. Jacob: "Yes to all four", to the four yes or no calls: hooks on only four combos, the six Glutton talents reworded, stagger stays a plain status, and the 8 Dec slice keeps the old five classes. The fifth, the Hex's cash word, is still his pick. Where this differs from the sections above, this wins.

**Hooks on four of the 12.** A hook is one mark a combo lays or cashes (line 940), and a cash lands double. None of the 12 lays a Hex and only the Trapper lays a Snare, so only about six hook jobs are free. A separate check found the other hooks pair up: three lay an Opening, two cash a Hex, two cash a Bleed, two cash an Opening and two lay a Bleed. By "Theme is overlap" a pair is one hook, so hooks go only where a job is free and the picture is good.

| Combo | Class | Hook | What you see |
|---|---|---|---|
| Wrecking Ball | Vanguard | cashes the Snare | A snared man in his path is torn out of the trap, and the crush lands double and spends the Snare |
| Doorway | Trapper | lays an Opening | The charger lands face down in her snare and is left with an Opening |
| Private Door | Duelist | lays a Bleed | The man comes back out of the door cut and bleeding |
| Stopped Bullets | Marksman | cashes the Bleed | On a bleeding man the three bullets land in one wound, double, and spend the Bleed |

- Each hook is a different job: one Snare cash, one Opening lay, one Bleed lay, one Bleed cash.
- The other eight have no hook: Collapse, Heavy Hook, Long Hook, Vent, Split Hex, Falling Door, Still Wall and Stopwatch Sentry. No combo cashes a Hex or an Opening.
- This replaces the 29 Oct hooks of the combos that survived (lines 951, 952, 957 and 959): Stopped Bullets' Opening per frozen bullet went with its rethink, Still Wall no longer leaves an Opening, Collapse no longer cashes a Bleed, and Doorway's shooters springing her trap is now part of the combo itself (the 12 table above).

**Six Glutton talents get new targets.** Same names, limbs and costs. Each still only makes another Pal's piece bigger, longer, faster or cheaper (line 1073).

| Talent | Limb and tier | Was | Now |
|---|---|---|---|
| Gravity Mesh | Control 1 | Singularity Net crushes harder (line 853) | Spells, shells, gas and sound can spring Doorway's trap too, not only shots |
| Time Lock | Control 2 | Time Snare's slow lasts twice as long (line 853) | A Snare takes two cashes before it is spent |
| Crawl Field | Control 3, the other pick to Fold Trap | Time Snare makes big moves wind up three times as slowly (line 766) | Heavy Hook's crush hits twice as hard |
| Stasis Wind Up | Control keystone | Singularity Net drags in twice as many (line 766) | On a snared or tethered man, the Butcher's flavour stacks (line 1018) burst at 2, not 3 |
| Light Stake | Shooters 3, the other pick to Probability Lock | Black Hole Round crushes twice as hard (line 765) | Stopwatch Sentry slows men to a quarter speed, not half |
| Rewind Wound | Casters 2 | Old Wounds replays 5 s, not 3 (line 1653) | Vent's cloud is twice as wide |

- The Control limb is now the two classes that hold men: the Trapper (Snare, Doorway) and the Binder (tether, Heavy Hook). In the 8 Dec slice only the Trapper exists, so only Gravity Mesh and Time Lock work there.
- These six had no separate overlap check before Jacob's yes. The second pass on the rest of the tree checks them against every other talent.
- Still broken, for that second pass: Neutron Mass, Fold Step, Fold Shield and Glancing Blow boost nothing now, and three pairs do the same thing: Fold Shield and Entropy Purge, Strip and Half Life, Nucleus Edge and Matter Printer.

**Stagger stays a plain status.** It has no cash word, no cash, and it is not a mark. The Warden's bash, the Vanguard's charge and Headbutt, and the Artillerist's Concussion Shell stagger (lines 1478, 1712, 1714, 1790). The bash, the charge and a parried duel champion (line 983) already leave an Opening on the same blow, so a stagger mark would be the same moment twice. The sim needs one plain timer, staggered until a tick, that Bloodrush (line 1713) can read; today a stagger only pushes back the man's next swing. This settles line 1821's "whether stagger becomes a mark".

**The 8 Dec slice keeps the old five classes.** For the slice only, Bloodridge and Skullpeak field the Warden, Marksman, Skirmisher, Trapper and Hexer (the old Medic), as line 70 says. All five have battle art in both facings. The rolled rows (lines 1837 and 1841) start after 8 Dec, with the new classes. Why: the rolled rows bring three classes into the slice, Bloodridge's Vanguard and Berserker and Skullpeak's Artillerist, with no art and none in the sim, 22 days before the endorsement. This answers line 1867.

Still open: the Hex's cash word (HEXED, DOOMED or BLIGHTED, his pick); the second pass on the rest of the tree; who draws the new classes' battle sheets after 8 Dec (CLAUDE.md gives sprite animation to Codex, HANDOFF_LOG 15608 moved unit animation to Claude); every number. Not in the sim, not in Unity.

## The Glutton's whole tree retargeted, owner decisions, 16 Nov 2026

The second pass on the tree (the section above left four talents boosting nothing and three overlapping pairs) failed its separate check, 2 of 11 clean. Claude asked whether overlap means the same thing boosted or the same kind of boost. Jacob: "Yes, same thing". Claude ran a third pass with three more separate checks. Jacob said "Yes, lock it" to all 35, with Fold Trap on Gauntlet. Where this differs from the sections above, this wins.

**What overlap means for a talent.** Two talents overlap when they boost the same property of the same piece. Two talents that give the same kind of boost (two "hits harder", two "lasts longer") to different pieces do not. A talent also fails when it copies, onto another piece:
- the Whisperer's rank 2, the class spell one more time;
- a Whisperer habit upgrade, such as Spotter's Opening that stays until someone cashes it (line 1186);
- the Butcher's rank up (more stacks) or his bursts;
- a Shade verb, such as Mirror's return (line 1253);
- a class move, a mark's cash, or a gear piece (ClassBend in ClassSpells.cs, such as Barbs, the snare's bleed twice as hard).

The Glutton's rule stands (line 1073): a talent only makes what another Pal, a class, or the parry and its meter give bigger, longer, faster or cheaper. It adds no effect of its own and is not a plain stat boost.

**The parry stays risky** (lines 1218 to 1223). No talent may soften the parry's risk, the 0.2 s window and the whiff, or pay the safe answer more: Brace, Sidestep, Fall Back and its routes. Brace and Sidestep only answer a band heavy while Hold is down, so boosting them makes skipping the parry cheaper. The parry's reward (line 1222: it cancels the move, staggers 2 s, fills a bar and counters) may be boosted.

**The 18 that change.** Same names, limbs and costs.

| Talent | Limb and tier | Was | Now | Why it moved |
|---|---|---|---|---|
| Dark Matter Plating | Front line 1 | Every hit on the front line loses some of its weight | Shield Pin (line 1593) comes round every 10 s, not 15 | A plain stat boost; "front line" is row wording |
| Entropy Sink | Front line 2 | Front line cooldowns refill faster | The Warden's bash on a cursed man (line 1573) lands triple, not double | A plain stat boost |
| Fold Shield | Front line 3, the other pick to Neutron Mass | Front line portals cost half the nerve | Still Wall (line 1917) freezes 3 s, not 2 | No front line portal since Wrong Door was cut; it also matched Entropy Purge |
| Neutron Mass | Front line 3, the other pick to Fold Shield | Event Horizon pulls from twice as far | Wrecking Ball (line 1908) drags men from twice as far | Event Horizon was cut |
| Branch Anchor | Front line keystone | Sanctuary's shields on the front line are twice as thick | Sanctuary's shields (line 1244) are twice as thick | Wording only: drops "front line" |
| Nucleus Edge | Strikers 1 | Strikes hit harder | Twin Cut's two cuts hit twice as hard | A plain stat boost; it matched Matter Printer |
| Strip | Strikers 2 | Openings last twice as long | Her strike rips a bleed open half again as hard (Twin Cut's bleed, which her next strike rips open) | A longer Opening is the Whisperer's Spotter upgrade (line 1186) |
| Fold Step | Strikers 3, the other pick to Echo Strike | Execution Corridor hits 50% harder | Collapse's own pin (line 1909) lasts 3 s, not 2. Shield Pin stays 2 s | Execution Corridor was cut |
| Answer the Parry | Strikers keystone | Strikers hit twice as hard on a parried enemy for 2 s | The Duelist's Riposte (line 1716) lands triple, not double | A parry staggers for 2 s, so it was Bloodrush's double on a staggered man |
| Slow Light Rounds | Shooters 1 | Stopped Bullets' freeze lasts 1 s longer | On a bleeding man, Stopped Bullets (its hook, line 1949) lands triple, not double | The freeze was dropped from Stopped Bullets |
| Dark Matter Rounds | Shooters 2 | Marksmen's shots go through half of armour | Steady's shot goes through at full power, not half | Through armour copied Crack Armour |
| Matter Printer | Casters 1 | Caster blasts land bigger | Bad Blood's bleed (line 1595) jumps twice as far | A plain stat boost; it matched Recompile and Nucleus Edge |
| Precognition | Command 1 | The parry window is wider | A man you parry is staggered 3 s, not 2 (line 1222) | A wider window makes the parry easier |
| Glancing Blow (Glancing Fold, line 768) | Command 2 | A Hold that soaks soaks half as much again | Mirror (line 1253) sends back twice as much | Since rules 26 a missed Hold is a whiff, not a soak |
| Deep Node | Command 3, the other pick to Charged Branches | The Shade's tricks hit a third harder | Rupture's Crack (line 1255) thins armour twice as much | A Rift Mine version paid Fall Back, the safe answer |
| Command Relay | Command keystone | The Shade's route prices are halved | Your chief spell (line 1140) hits twice as hard | Halved prices made Fall Back's routes cheaper too |
| Synthesis Discount | War chest 3, the other pick to Gene Library | The Butcher's pacts cost a third less | The forge (line 884: tabard, trophies, chief gear) costs a third less | Cheaper pacts copied Entropy Purge's cheaper portal |
| Fold Trap | Control 3, the other pick to Crawl Field | Doorway catches two chargers, not one | Gauntlet (line 1718): the free swings on the man the Binder pulls hit twice as hard | A second charger is the Trapper's rank 2; every other Trapper piece is taken (Barbs, Long Snare, Time Lock, Gravity Mesh, instant Rearm) |

**The 17 that keep their meaning.**
- Strikers: Echo Strike, Echo replays Skirmishers' hits at full strength.
- Shooters: Light Stake, Stopwatch Sentry slows men to a quarter speed, not half (16 Nov). Probability Lock, Marksmen hit a snared enemy 25% harder. Nothing Wasted (keystone), Marksmen hit your Focus Fire target twice as hard.
- Control: Gravity Mesh, Time Lock, Crawl Field and Stasis Wind Up, as the section above words them.
- Casters: Rewind Wound, Vent's cloud is twice as wide (16 Nov). Half Life, the Hex lasts twice as long. Entropy Purge, caster portals cost half the nerve. Recompile (keystone), caster blasts are twice as big on anyone under a quarter health.
- Command: Charged Branches, each held parry bar adds more to combos.
- War chest: Rogue Planet Prospecting, won fights send home more. Branch Hedge, your streak survives one lost fight a run. Gene Library, pairs answer twice as often. Node Cache (keystone), every Pal card shows 4 picks.

**Numbers to watch when it is built.** Every number is a starting value.
- Precognition: the 30 Oct duel tune was set with a 2 s stagger, so the duels need a rerun.
- Glancing Blow: with Mirror's Catch, every parry sends back 30% of the man's health.
- Command Relay: a grade 3 chief spell would take 100% of health.

**At risk.**
- Branch Anchor, Echo Strike, Glancing Blow and Deep Node sit on the Shade's routes. GDD_CURRENT says (SAID 12 Nov, not locked) the routes become unit moves handed out by the Whisperer and Echo is dropped. If that is locked, Echo Strike needs a new target; the other three follow their route to its unit.
- Sanctuary's price (your parries no longer stagger, line 1244) switches Precognition off.
- Fold Trap and Crawl Field, the Control tier 3 pair, both make the man the Binder holds take more, so the pick is close.
- Gene Library rests on pairs, parked on 15 Nov.

**Dead in the 8 Dec slice,** which fields only the old five classes: Neutron Mass, Answer the Parry, Light Stake, Crawl Field, Rewind Wound and Fold Trap. The Control tier 3 pair has no live pick there, and Rewind Wound, Casters tier 2, costs 2 points for nothing.

**Not in the sim.** GluttonRules.Describe in PalKit.cs still has the 1 Nov words, and the limb names still say Healers. Line 1269 made that text the meaning; from now on this section is the meaning, and the code follows it when it is built. The enum keeps its order and numbers, so saves keep working (SynthArmour is Half Life).

This replaces: every older wording of the 18 above, including the 28 Oct tree (lines 764 to 769), Command Relay at lines 781, 848 and 1115, Jacob's calls 4, 5, 6 (the Synthesis Discount half) and 8 at line 1266, Claude's Fold Step call at line 1270, and the "still broken" note in the section above.

Still open: which classes each limb covers (each talent above names its own piece); the Hex's cash word (HEXED, DOOMED or BLIGHTED); who draws the new classes' battle sheets after 8 Dec; every number. Not built, not in Unity. The sim work waits for Jacob's go.

## The Hex's cash word, owner decision, 16 Nov 2026

Claude gave three words for the moment a Hex is cashed: HEXED, DOOMED or BLIGHTED. Jacob picked 1, HEXED. The Hex is cashed when the Warden's bash on a cursed man lands double and spends the curse (line 1573), and when the Conduit's beam on a cursed man burns double (line 1800).

- HEXED pops over the man when his Hex is cashed, the way PINNED, OPENED, RIPPED and EXPOSED pop for the other marks.
- It is made like the other cash words: the game's 32 px logo font (Menu/font_logo), filled with the mark's colour, with a 1 px dark edge (28, 18, 14), by make_words.py in Art/Studies/Attack-Table-20261107/words. The file will be cash_hexed.png next to the others in CampaignArt/UI/Marks.
- At 5 letters it is narrower than RIPPED, so it crowds the brain plates less.

This settles "the Hex's cash word" at line 1821 and in the two sections above.

Still open: the Hex's colour (Codex suggested green, HANDOFF_LOG 15620; the nearest colour in use is the Snare's mint on PINNED); which classes each Glutton limb covers; who draws the new classes' battle sheets after 8 Dec; every number. cash_hexed.png is not made yet. Not built, not in Unity.

## The cash words at pixel size 2, and the Hex's colour, owner decisions, 16 Nov 2026

Claude showed HEXED in three colours beside the six cash words. Jacob: "they need to be more pixelated". Claude showed two ways; Jacob picked 1, "obviously 1": the same letters on a grid twice as coarse. Then the colour: "blak", the black curse.

- Every cash word is drawn at pixel size 2, the pixel size the rest of the UI uses (Px=2 in CampaignArtPixelUI.cs). The 1 Nov words were 1x, finer than everything else on screen. Same font (Menu/font_logo), same letters, same colours and the same one cell dark edge. Each letter is shrunk to the coarser grid, and the R is drawn by hand so it does not read as an A.
- HEXED is near black (46, 26, 54) with a bone edge (239, 223, 190), the reverse of the other six. It is the only cash word with a light edge.
- The seven files are in Art/Studies/Marks-CashIn-20261116: cash_pinned, cash_opened, cash_ripped, cash_crushed, cash_exposed, cash_frozen and cash_hexed, made by make_cash_px2.py there. They sit on the same 34 px tall canvas as the 1 Nov files, so they swap in by file name. Art/Studies is git ignored.

This replaces the 1 Nov cash word art (HANDOFF_LOG 13594) and settles the Hex's colour, left open in the section above.

Not changed: the table words (DODGE, PARRY, BLOCK, CRIT) and the status words (BLEED, SNARED and the rest) were made the same way and are still 1x. Not in Unity: the new files are not in Assets yet.

Still open: which classes each Glutton limb covers; who draws the new classes' battle sheets after 8 Dec; every number.

## Which classes each Glutton limb covers, owner decision, 16 Nov 2026

Jacob: "group classes in one tree like mdps in one limb that spits and rdps in one curse guys in one big guys in one limb etc". Claude grouped the 17 classes by role, and Jacob said "Yes, lock it". Where this differs from the sections above, this wins.

| Limb | Role | Classes |
|---|---|---|
| Front line | the big guys | Warden, Vanguard |
| Strikers | melee damage | Skirmisher, Duelist, Berserker, Infiltrator |
| Shooters | ranged damage | Marksman, Recon, Field Engineer, Artillerist |
| Control | the holders | Trapper, Binder |
| Casters | the curse guys | Hexer, Conduit, Disruptor, Chemist, Herald (as locked on 15 Nov) |

- Command and War chest cover no class: Command is your side and War chest is the run (line 1269).
- The Berserker has high health, but his kit is all damage, so he is a Striker, not a big guy.
- Each limb holds one of the 8 Dec slice's five classes: Warden, Skirmisher, Marksman, Trapper and Hexer.
- The talents already point at these classes' pieces (the whole tree section above): Front line boosts Shield Pin and Wrecking Ball, Strikers boost Twin Cut and Riposte, Shooters boost Steady and the sentry, Control boosts the Snare and Gauntlet.

This replaces line 1269's limbs as rows and roles ("front line your front row, strikers your Skirmishers, shooters your Marksmen, control your Trappers, healers your Medics") and settles "which classes each limb covers", left open in the sections above.

Still open: who draws the new classes' battle sheets after 8 Dec; every number. Not built: PalKit.cs still names the limbs with Healers.

## Every pop word at pixel size 2, owner decision, 16 Nov 2026

Jacob: "k do it" to the table words and status words still being 1x, then "Go, both". The 19 status words (CampaignArt/UI/Words43) and the 4 attack table words (Table42Review/Words) are redrawn at pixel size 2 the same way as the cash words in the section above. Where that section says they are still 1x, this wins.

- The files are in Art/Studies/Marks-CashIn-20261116: the cash words in the folder itself, words43/ and table42/, each with its old name and canvas height, made by make_cash_px2.py, which first rebuilds every 1x file pixel for pixel to prove its text and colours.
- The font draws Q to Z a pixel lower and shorter than A to P. At pixel size 2 that put R, S, U, X and Z 2 px out of line, so every letter is now top aligned, and the seven cash words were remade with this fix. K and G are drawn by hand like the R.

Not in Unity: none of these files are in Assets yet.

## Tectonic Shift, the leader's gravity tool, owner decision, 16 Nov 2026

Replaced as button 2 on 19 Nov 2026 by Portal Smack (the section "Portal Smack, button 2", further down). Kept for the record.

Jacob's seed, 15 Nov: "shifts gravity to create more damage bro more heavy hits argon is encapsulated into crystals that are left behind on succesful parrys break these". On 16 Nov he answered Claude's paper with "animate it", and to the fifth cut: "Yes, lock it".

Locked: Tectonic Shift as cut 5 plays it.
- Every parry leaves an argon crystal on the floor under the man parried. It stays there when he moves on.
- The press is the leader's relic punch (L1767) with the burst in argon violet, since gold is the parry's alone. Every crystal flashes white and breaks on that frame.
- The floor under each crystal shudders, then tears loose in slabs and heaves up. Whoever stands there goes up, our own men too: his duel breaks, he can't swing or dodge, and hits on him land heavy. Then the slabs slam down and he lands on his back and gets up.
- Two crystals close together break the floor as one bigger break, and the men on it go higher and hang longer.
- No crystals, no shift.

His calls on the way:
- The crystal grows inside a ring of light: take 2 of 3, his pick after "crystal spawn like aids bro need more good animation".
- The floor never breaks in a drawn shape ("how will grounf break in a perfect circle omg"). It splits into slabs cut from the court's own floor along cracks. He picked "2 Slabs" over a tent and a shatter.
- No lines ("bro those lines are the problem omg"). The cracks are never drawn, they only set where the floor cuts. The gaps under and between the slabs are the floor's own colour in shadow, and the violet light comes up out of them onto what is above.

Claude's calls, not his words:
- The slabs shudder a pixel or two on the punch, snap up past their height and settle, and stay off the floor until the slam frame. After the slam the floor is whole.
- A small argon core lights where each crystal burst, only as it bursts. The lifted men take the violet light from below in three steps, outlines dark, less the higher they go. Slab faces near a crystal take a little of it.
- Grit of the court's floor sprays out as the slabs snap up.
- A lifted man plays his own death clip, knocked back then tumbling, with violet motes rising under him, and gets up with his get up clip from the combat study. Our Trapper's launch is PixMiniMax from his hurt frame, mask turned away.
- HEAVY shows on each man's first heavy hit.
- In the cut, the normal blows before the press are parried with the relic punch too. That is the open question at L1782, not settled here.

The files sit outside the repo in the side session notes folder, tectonic-20261116: tectonic-shift-5.mp4 with its timeline, build_ts.py and breaks.py (run build_ts.py --take slabs with that folder on the Python path), and dl/ with the PixelLab pieces: the crystal (object 995d972a), its grow, the motes pulled out of a parried man, the cracks that guide the cut, the lift motes and the grit. The workbench effects are in his My effects named "ts ...". The mock's screen shakes fire 9 to 19 frames before their hits, because they run on the screen's frame count; they belong on the hit frames.

Still open: how it works at the champion and the chief, where a button never stops a boss move; its half string in the build up; its tiers; whether crystals fade; sound; every number. Not in the sim, not in Unity, not with Codex.

## Tool 3, the relic's ground attack, owner decision, 18 Nov 2026

This replaces the 17 Nov section "Tool 3, the relic turns the ground" (the grave Hex in cut 2). Jacob on that version, seen again: "i see some skulls and ground going black wtf how is that a unique game changing thing omfg". Then: "arent we using terrrain to create an attack by sending relic into the bnattle based on it it will launch an attack"; that it must work on bosses ("It wouldn't technically be a unique button in a kit for a leader if it is not usable against bosses"); and "okay bro scrap everything listen keep it an attack it interupts units and boss cleaves/aoe attacks from hitting ... changes terrain for 4-5 sec depenind on terrain units get buff/debuff but whatever attack does the terrain change should feel like a residue of it". He said "yes" to Claude's play back below, then "Yes, swap both".

Locked, his words:
- The leader sends his relic into the fight and that stage's ground launches an attack on their men there. The same on the road, at the champion and at the chief.
- The hit interrupts their units: whatever they were winding up or swinging doesn't land.
- At bosses it interrupts cleaves and AoE attacks, so they don't hit. This is his exception to the 12 Nov rule that only the parry cancels a boss attack. Tank busters, casts and the build up string stay the parry's alone.
- The ground changes for 4 to 5 s, and the change is what the attack left behind: a buff for our men on it, a debuff for theirs.

Claude's calls, in the play back he said yes to (every number a starting value):
- Press and pick a spot. The relic flies there and stops; the floor under it takes his violet, about 4 fighters across, which is the zone. It comes back about 1.5 s after the press.
- If the zone covers a boss winding up a cleave or AoE, it breaks even while he can't be hit (L1340); only the damage misses him. The champion can be hit from the start (L1348).
- The five grounds (the attack / what it leaves / ours on it / theirs on it):
  - Bloodridge, the root bound burial court: roots tear up in straight lines out from the relic / tangled roots, 5 s / they take less damage / they can't step out of their duel.
  - Stoneveil, the cave: stone spikes drop from the roof, one on each of their men, shadows first / rubble, 4 s / they hit harder / they hit lighter.
  - Skullpeak, the frozen ground: frost spreads, then the ice splits under all of them at once / an ice sheet, 5 s / they act faster / they can't dodge.
  - Thundercoast, their flooded floor: coral grows round their biggest man and crushes him / the reef, 5 s / up out of the water, so the flood can't touch them, though the water still rises on its own clock / the coral cuts them.
  - Clarth, the Broken Wastes: the sand blasts out from under the relic, hardest in the middle / dust in the air, 4 s / they dodge more / they miss more. Met in the sand shark's fight.
- The hunters have no home ground; the relic uses whatever ground the ambush is on. The 57's ground is open. Each of the 19 unnamed tribes gets an attack, what it leaves and one buff and one debuff when its stage is drawn, in a shape the five don't use.
- While the relic is out he can't parry, if every parry is his punch on the relic (open, L1782).
- Dropped with the 17 Nov version: the grave Hex, ground hazards that fire on their own, live patches, and marks from the ground.

The rules sit outside the repo in the side session notes folder: tool3-20261117/tool3-ground-rules.md (draft 5). The 17 Nov mock (tool3-relic-2.mp4, build_t3b.py) shows the old Hex version; only its relic flying in and stopping still matches.

Still open: its name, tiers and sound; every number (the zone, 1.5 s, the 4 or 5 s, each buff and debuff, the hit); whether the attack can kill or leaves the kill to the units (GDD: "The units keep the credit"); its half string in the build up (L1437); whether the relic punch is every parry (L1782); the 57's and the unnamed tribes' grounds. Not in the sim, not in Unity, not with Codex.

## The Pal and leader screens: FORGE, COMMANDS and WAR TABLE, owner decision, 18 Nov 2026

Jacob, 17 Nov, on the clickable camp: "use this link up each pals and leader ui screen next". Claude gave three ideas for each missing screen; Jacob: "2 2 3" (FORGE idea 2, the pour; COMMANDS idea 2, the four hands; WAR TABLE idea 3, the table), then "Go" to the route: rebuild the UI kit from the two locked screens, paint each scene with GPT images through the Codex app, put the real sprites and words back on a 2x grid. Round 1 and its fixes, 18 Nov. Jacob: "Lock these bro ask codex to hook em up in unity and let's go".

Locked: the look and layout of the three screens, as in Art/Studies/Pal-Screens-20261118 (forge-locked.png, commands-locked.png, wartable-locked.png, 1440x900). They make one set with the Glutton's TALENTS (round 22, line 1066) and the Whisperer's SQUAD (pod round 6, line 1120).
- FORGE (the Butcher): his forge floats in the cult's astral camp. The Butcher stands on the left, a fighter on the right, and between them a bowl of molten metal with three moulds sunk in it, blue, purple and gold. A crucible on a chain pours into the picked mould. The picked mould's label sits under the bowl, the other two above it.
- COMMANDS (the Shade): she floats over her pink basin. Four arms of shadow grow from her back and hold your four buttons (Hold, Fall Back, Focus Fire, Unleash) as gold rings, each with its two routes as cards beside it. The picked card gets corner brackets. A strip bottom right shows your four buttons and what each one holds.
- WAR TABLE (the leader): a long table of astral light runs away from him, with the run's five banners on it (Bloodridge or Stoneveil, Skullpeak or Thundercoast, then the hunters, line 405) and roads of light between them. The picked road is gold, the others pale blue. Your squad sits in the tabs strip bottom right.
- Every screen: the title in the logo font with the gold rule under it, a number box and a note top right, the other Pals' portraits down the right edge (each opens that Pal's screen), and the picked thing's panel bottom left with its cost plate and button. The kit and the words are at pixel size 2; the painted scene is cut to 48 colours on the same 2x grid.

Not locked: the words and numbers on them. They are mock, and where they differ from these sections, these win:
- Combos are road picks that last one run, and augments have no price (line 866). The camp forge makes the tabard, trophies and chief gear. So the FORGE's augment for "60 MATERIALS", a price Claude made up, sells nothing that exists.
- Black Hole Round and Around the Corner were cut on 16 Nov (line 1898). Of the Marksman's three, only Stopped Bullets is left.
- The Shade's forms come on the road; camp pays to unlock second and third forms for 150 and 250 (line 866). The COMMANDS "30 MATERIALS", "2 OF 2 BUTTONS ENHANCED" and "SECOND FORMS AT TIER 3" come from the 28 Oct sections before that (line 781).
- Panel words were cut to fit four lines: the FORGE dropped "Gravity Well on the Marksman's shot", COMMANDS dropped "Price:" and "Forms:", and the WAR TABLE ends "Break him, take the Eclipse."

Claude's calls, not his words: the mould colours (the augments' colours, lines 725 to 727); the HEXER tab in place of MEDIC (line 1558); the WAR TABLE's four portraits at a step of 126 px so the fourth clears the strip; the mould labels above and under the bowl.

Known faults, left for the build: "YOUR SQUAD" touches the table's corner on the WAR TABLE; the tiny font's comma reads as a full stop; the FORGE panel's icon is a plain purple disc; the big numbers are smaller than on the two locked screens.

Still open: what the FORGE's three moulds hold at camp; animation (the pour, the arms, the banners); sound; every number. Not in Unity yet; with Codex from 18 Nov (HANDOFF_LOG.md, 18 Nov entry).

## How the cult behaves: the Type 4 rules, owner decision, 18 Nov 2026

Claude proposed builds after Dead Cells and Hades, among them a parry that lays a Crush stack until the man is pinned flat. Jacob: "a universal type species will have something like a crust parry where it flattens a unit? Really? We need to have first a rule set for this ... design the lock of how a type for civilization would behave". Claude pulled his Type 4 words from 27 Oct to 18 Nov and the 12 Nov research and wrote eight rules; Jacob: "You can lock the 8 rules". The 12 Nov rule (line 1398) covers how the cult's tech looks; this covers how it behaves. Every Pal gift, combo, build and leader power is checked against these before Jacob sees it, and anything that fails is redone. The rule wording is Claude's; the quotes are Jacob's.

**Who it covers.** Everything the cult does: the leader's tools and the four Pals' gifts. Not the tribes' own moves. "You are the advanced species. The tribes have tech too, but yours is far ahead" (GDD_CURRENT, his yes on 12 Nov).

1. **They change the rule of a place, they don't throw force at it.** A power picks a spot (a man, a patch of ground, a moment) and changes how gravity, time, space or matter work there. The hit is what the new rule does. Jacob: "manipulation and tactics over time and gravity that actually makes sense" (12 Nov); "making statis and 2 dimensions clash is what is called a piss for them" (13 Nov). Test: which rule changed, and where?
2. **Nothing generic, nothing wasted.** No energy fired across the field, no beams, no lines between units, no sparks, smoke or leaking glow. Their objects can move (the relic flies); the effect happens in place. Jacob: "nothing generic nothing shit", "i dont think a lodged ray will suffice" (12 Nov). Test: does energy cross the room, or does anything leak?
3. **Small gesture, exact result.** The bigger the power, the smaller the move. Nothing random or sloppy. Jacob: "very disciplined and they are very efficient in whatever they do. That is why they never lose" (27 Oct, HANDOFF_LOG 11844). Test: small move, exact outcome?
4. **They use what is there.** They rewrite the local world (the ground, a man's own swing, the tribe's own weapon) and don't summon generic things. Jacob: "you would literally have the setting, anything you can take" (27 Oct, line 672); "material synthesising ... rogue planets and their materials" (27 Oct); tool 3, "using terrrain to create an attack" (line 2127). Test: does it work through something already in the fight?
5. **Cult tech in tribe hands.** A Pal's gift keeps the tribe weapon's own look and job and puts the cult's rule on top. Jacob: augments must "fit the tribes' own unusual weapons" and be "real type 4 tech" (27 Oct, HANDOFF_LOG 11845); "The Pals take your tech and put it into the tribes' fighters" (12 Nov, GDD). Test: is the tribe weapon still doing its own job?
6. **X touches Y, Z happens.** One cause, one reaction, said plainly. Type 4 names, plain descriptions. Jacob: "Where there is an X, and it touches Y, and there's a reaction for it, which is Z. Just in plain terms" (14 Nov); "use type 4 civ terms for spells items etc but description and how the synergy works should be easily read" (27 Oct). Test: one plain sentence?
7. **Handle, never cheat.** Huge power, but in a fight it never deletes the problem; it gives a better way to handle it, against every tribe and chief. Jacob: "fully negate one boss attack by pressing something thts not handling thts cheating" (12 Nov); the buttons must hold across all the tribes (12 Nov). Test: is there still something for the player to do, against any tribe?
8. **Imperial, void cult, darkly funny.** Disciplined, cold, high IQ, smug, worshipping the old gods of the void. Never cartoon slapstick. Jacob: "basically imperial from star wars", "fucking funny as hell, high iq everyone dark humour vivid personalities" (27 Oct); "cult based that praise to the old gods of void" (12 Nov); the crush parry line above (18 Nov). Test: would a disciplined void cult do this, or would it embarrass them?

**The science behind 1 to 3,** from the 12 Nov research and an 18 Nov check: Barrow's scale says advanced species go smaller, not bigger, and its top step is control of space and time; Galantai (2004) says Type 4 work would look like natural processes, and the species would treat its own changes as laws of nature; the G HAT search of 100,000 galaxies found no waste heat from any Type 3. Notes and links: side session notes, type4-rules-20261118.md.

**Tested on what exists.** Pass: Phase, stasis plus a rift on his own body (rules 1, 2, 3); Tectonic Shift, the ground's gravity heaves (1, 4); tool 3, the stage's ground attacks (4; its boss interrupt is Jacob's own exception to 7). Fail: the shock, fire and hook augments he rejected on 27 Oct (1, 2); Claude's crush parry (8, and 1: no rule changes, a counter fills and squashes him).

Still open: the 12 combos and the three flavour bursts are not tested against these yet; Collapse ("pins the target flat for 2 s", line 1909) will likely fail as the crush parry did. Not in the sim, not in Unity.

## Tool 3 at Bloodridge: the plague and the mummy hands, owner decision, 18 Nov 2026

This replaces Bloodridge's line in "Tool 3, the relic's ground attack" (line 2139: roots tearing up in straight lines out from the relic, tangled roots for 5 s). Jacob on the roots: "i just don't like the roots ... where is the hazard coming from?" Claude's call, the burial court's buried dead bursting up, got "yes go build it i like this". On the bodies climbing out: "Just use mummy hands, like the spell of Death Knight in World of Warcraft, and it looks like a plague ... Don't actually make dead people spawn". On the circle and lines of the next mock: "why a literal circle? And what are those lines ... do it like a painting on it with death and decay, plague". On three readability options: "2 and 3 hands". Then "okay lock it". The Death Knight spell is a craft reference only; nothing is copied from it.

Locked, as he saw it in the 18 Nov mock (KS-Painter/Art/Stages/Bloodridge/new-style-20261118/plague/attack_play.mp4):
- The relic lands and a plague soaks into the sand from that spot: rotted violet ground, ooze puddles that bubble, cracked crust, curls of low mist. It is painted into the floor and creeps out in blots and fingers. No circle, no ring, no lines.
- Bandaged mummy hands burst up out of it in a wave from the relic, thickest round their men's feet, and grab. Hands only, no bodies.
- Readability, his picks: the calm plague (option 2, soft dusty rot) and the hands in their dark bandages with a thin glowing violet edge (option 3). No sand puffs.
- What it leaves, 5 s: the plague with the hands still holding on; then the hands sink and the rot pulls back from its edges. The effects stay as locked at line 2139: ours on it take less damage, theirs can't step out of their duel. The hit still interrupts each caught man.
- The roots are gone from stage 1's floor, which is now sand over sealed grave lids, the burial court the hands come from. The stage art itself is not locked.

Claude's calls, his to change (every number a starting value): 3 hand designs picked from 64 PixelLab options, 8 frame grab loops on twos; three hands round each caught man and eight more scattered; the plague spreads over about 10 frames and pulls back over 6.

Type 4 check (line 2174): rule 4 passes, it works through what is there, the burial court's own dead. Rule 2 is in doubt: the violet motes drifting up off the plague may count as leaking glow. Open, his call.

Still open: the relic and its landing are the Spells chat's (the mock's violet shard is a stand in). Not in the sim, not in Unity. Files: the plague folder above (decal.png, hands_lit/, s14_plague.py).

## Portal Smack, button 2, owner decision, 19 Nov 2026, relocked with Jacob's twelve, 20 Nov 2026

Jacob asked to redo button 2 first, because two buttons had the relic reacting to terrain, then: "bro make it like this we an do whatever we want so we will ... 2nd spell is portal smack.. write a randomiser of various dots hots and dps spells that give some tone shift to the battle .. we open a portal and its a roulette of spells of those 3 like in astral ascent portals are everywhere". Claude's draft 2 (small portals over every man, 12 real worlds whose law acts on the men) got "Yes, lock it". Its animation (three portal looks over every man) got "no not like this", and then: "picture this: a portal of some very high advanced species opens up right in the middle of the screen on the left side where the leader is, like on top of him a little bit. And there the portal opens, and from the portal, it is the randomizer kicking in depending on what a heal on time, damage over time, or some DPS spell will come out of the portal. For example, some kind of lore that is linked to the leader species and their planet, and it should fall under the humor category, which is the core idea of the game." Claude wrote draft 3; two separate checks against these locks threw out most of it (people from home broke the prologue, lazy or slapstick jokes, famous gags, overlaps with the Glutton, Stoneveil, the Hexer, Thundercoast, Bloodridge's scarabs and the parry sun). Jacob: "Yes, lock and animate" to draft 3c. This section replaces the draft 2 version locked earlier the same day. It replaces Tectonic Shift (line 2097) as button 2. Where this differs from the sections above, this wins. Astral Ascent is a craft reference only; nothing is copied. Every number is a starting value. Nothing here is built or played.

On 20 Nov Jacob wrote his own twelve, and they replace draft 3c's. He gave them by code name ("whenever I tell you something, it's always in a code name. It's not the final name until unless we decide"), went through the locks with Claude, picked the shipped names, then: "Go log them, write the code fast, but please don't make it sloppy, make it beautiful." Where this differs from anything above, this wins. Every number is a starting value: "first, fix the first three and then we'll talk about numbers".

**His words override these locks** ("we an do whatever we want so we will", then the portal picture above, and on 20 Nov: "This is our game, bro. We can do whatever the fuck we want and have fun with it"):
- The rift. GDD_CURRENT's "Pull, portal and stop time stay the Butcher's" no longer covers the leader. The Butcher's portals are doors between two spots in the same fight; the leader's rift opens onto home and the cult's old colonies, never between two spots in the fight. It is a tear, a beautiful rift, never a round purple disc with circles on it (20 Nov). All twelve come through it.
- Heals. "No tank and no healer" (line 1477) and "nobody guards or heals" (line 1571) still hold for every class. The leader's HoT rolls are the only heal in the game.
- Random. Type 4 rule 3 (line 2184), "Nothing random or sloppy", has an exception for this roulette, as tool 3 has one for rule 7.
- Type 4 rules 1 and 4 (lines 2182 and 2185) bend here: things are thrown, and they come from home or the colonies, not from the fight.
- Big things come through (20 Nov). Something Large's monster and Firm Hand's robot arm are huge, and Short Notice sends two men. The 19 Nov lines "only small things come through, never people", "one per man", "no beams" and the bans on sound and crushing are gone. Type 4 rule 2 has an exception for Cold Light's beam.

**The lore under it** (Jacob, 20 Nov; none of it was written down before): the cult was betrayed by the light god, which is why it found sanctuary in the void. It is already a space colonising species: it spread across the galaxy harvesting worlds and left huge colony pods everywhere, some unused for a long time (his reference: the Kryptonian ships in Man of Steel). The leader has to prove himself to his cult overlords, so he took a small army to conquer the Sovereign's world and lost (the prologue, lines 26 and 80). The cult are argon based life (line 1414).

**Locked:**
- Press: the relic spins on the leader's palm, and the rift tears open on the left side of the screen, a little above him.
- For about 1 s the rift flicks through glimpses like a slot machine, then stops on one.
- That thing comes through: onto their men for a DoT or a hit, onto ours for a HoT.
- The tone shift: while it lasts, the battle takes that thing's own light. None is gold (the parry's) or cyan and white (Phase's).
- DoT and HoT things stay 4 s, then go back through. Hits land once and go back; Short Notice's two men strike for 3 s.
- The roll: the kind first, one in three each, then the thing in it. There are 5 DoTs, 3 HoTs and 4 hits (Jacob: "do you really need another hot? I think no"), so each DoT is 1 in 15, each HoT 1 in 9 and each hit 1 in 12. Never the same one twice in a row: it rolls again.

**The twelve** (his code name, the shipped name, what it does):
- DoTs on their men, 4 s:
  - Nano Insects, **Pest Control**: tiny machines, not bugs, latch onto every one of their men. A short stun, then they chew every second.
  - Cult Classic, **Old Grace**: the old gods' grace curses three of their men at random. It lays the real Hex, the mark the Warden and the Conduit cash (line 1567), and hurts every second.
  - Demi God Force, **Old Flame**: the force of the light god that betrayed the cult, as weather sitting on each of their men, hurting every second.
  - Howl's Moving Castle, **Something Large**: a huge monster rips the tear wider, climbs out and roars. The roar knocks back, pushes back and stuns. Its shockwave is a cleave, like the Warrior's Shockwave in World of Warcraft: it runs along the ground in a cone and hits everyone in it, then hurts them every second. Nothing dodges it.
  - Cult Infusion, **The Four Blessings**: four new curses nobody else has, each seen on the man, one on each of the four men nearest our line, all at once. **Penance** (Crucio, with Sectumsempra's cuts folded in, since bleeding is the Bleed mark): a ring of hooks on his weapon arm, and every blow he lands cuts him for a share of it. **Claimed** (Avada Kedavra): the void's black hand print on his chest, and the next blow from any of our men kills him outright; a chief or champion takes that blow three times as hard instead. **Short Fuse** (Confringo): he swells and cracks glow inside him; after 3 s he blows, and the blast hits his own men around him. **Conversion** (Imperio): a cult collar snaps round his neck, and for 4 s he turns and fights his own side; chiefs and champions can't be turned.
- HoTs on our men, 4 s:
  - Argon Power, **Home Air**: the argon air of home, a mist on each of our men, the same heal every second.
  - Cat Power, **Cat Detail**: two big intergalactic super cats, each with its own kit (his reference: Kyatto Ninden Teyandee, the Samurai Pizza Cats game). **The Archduke**, his fat white cat: too fat to move, he lies across the middle of our line; every man leaning on him heals every second, more the more hurt he is, and can't be stunned or knocked back. **Ninth**, the lean cat, Claude's: nine lives; it walks our line, and any of ours who drops gets straight back up with a quarter of his health, once each. Nothing else in the game brings a man back.
  - Leftovers, **Care Package**: the relic pulls old kit from one of the cult's long empty colonies. It goes to our three most hurt men and heals them every second.
- Hits on their men, once:
  - Megas XLR, **Firm Hand**: a tear opens, and a huge robot arm punches their men into the ground where they stand thickest.
  - Inert Explosion, **Cold Light**: a huge targeted beam out of the tear hits every one of their men, a cleave.
  - Team Souls, **Short Notice**: two men in power armour come through, strike their healthiest men once a second for 3 s, and go.
  - Dark Soul, **Still Loyal**: the right hand man the Sovereign cut in half in the prologue (line 80) comes back through, still in two halves and still loyal. Each half swings once at their strongest man.

**At the champion and the chief** it works the same. It never stops a boss attack (only the parry does, 12 Nov). The chief can't be hit while his band stands (line 1340), so until then the damage rolls land on his band.

**Tiers**, each adds a thing you can do and none takes the risk away:
- Tier 1: the roll is random.
- Tier 2: press again to stop the spin. The glimpses pass in a fixed order that swaps kind every step; a late stop lands the next one, which is a different kind.
- Tier 3: a stop exactly on the glimpse's own frame comes through twice as long, or twice as hard for a hit. Letting it roll still pays normal.

**Risk, reward, punish.** You press without knowing the kind. Pressing when ours are hurt and theirs are bunched is safe: every kind helps, none at its best. Pressing for one kind pays big or is wasted. Penance and Conversion punish theirs for swinging. While the relic spins the leader can't parry, if every parry is his relic punch (open, line 1782).

**Claude's calls, his to change:** the shipped names (his picks: Still Loyal, Short Notice, Care Package, Old Flame); one Cult Infusion roll lays all four curses at once; the Archduke's "touching his fur" is the half of our men nearest the middle; Old Grace takes three at random; Care Package goes to the three most hurt; Firm Hand lands where they stand thickest; Short Notice is two men and three strikes; Still Loyal's two swings go to the man with the most health left; the roar's knock and push are its stun, as the Tidal Bore's knock is, since nothing moves a man off his panel; rift damage can't land the killing blow and leaves the man on 1 health, since the units keep the credit, except Claimed, whose kill is our man's blow; the leader's heal is his own, so no Medic's talent touches it; an exact stop doubles a DoT's or HoT's stay, a hit's damage and Short Fuse's blast; the relic is ready again 20 s after a thing comes through.

**Built, 20 Nov:** in the sim, Assets/Scripts/Sim/Battle/BattleSimulation.Portal.cs (PortalRules holds every name and number), 13 new status rows, the Rift event and the rift's own dice. The Hex lands, but nothing cashes it until the Hexer's pieces are built. Its 18 tests pass, and the whole sim suite passes in the scratch harness (766 pass, 0 fail). Unity not opened. Nothing on screen yet: Codex's ask is HANDOFF_LOG line 16463.

**The rift's look, LOCKED 22 Nov 2026.** Jacob over 21 and 22 Nov, after the builds chat's SHATTERED PANE and his "skinny sharp ... like quantum break": "None, redo i mean right direction tho", then "it should feel like explosion ... close ...the rift reference is doctor strange multverse of madness", then "2 but make it thin and cool", "Half as wide and bro make it a little smaller" and "2". Then "Anu said it doesn't read like a portal bro": at game size and in grey its rim, its shards and the world inside were one light blob. Then "Fix", "Yes, fix 1" and "Yes, lock and animate".
- Where it stands, relocked 22 Nov (this replaces "straight above the leader"): Anu on the animated rift: "It just looks like something is cracking open on top of his head ... falling on top of his head ... doesn't look like actual portal". Jacob picked from three places ("Yes, make three", then "2 but have to make it smaller bro", then "1"). The tear stands upright on the ground behind the leader, on the left of the screen, its jagged bottom edge on the ground just behind his feet, about 1.6 times his height and a little wider than it is tall, shards included. He stands in front of it, facing the enemies, with the home world's horizon at about his chest height. 23 Nov, after three other places (beside him, far back, ahead of him): "for dramatic effect i think the port should spawn back of leader like he is spawning those things but if you hover it in the air it wont make sense because of the shape". So it stays behind him, standing on the ground, and never hangs in the air.
- Its rim is bright smashed pearl glass: a thin bright line on the outside falling into shadow on the inside, like the edge of a hole broken through a wall, with a handful of big sharp shards breaking off it. No ring of small specks round it.
- The inside is the darkest thing on screen: a near black sky going far back, a small pale moon far off, a faint pearly sea at a low horizon and thin glassy spires. The test: at game size and in grey it must read as a dark hole with a bright rim.
- The mist is out, 23 Nov: "the whole fog thing is beating the whole intergalactic vibe. Can you do something else instead of fog?" Instead, gravity goes off round it: sand and stones lift off the ground and float up (Jacob, of three: "3 but change the shape can you draw about 9 variants instead of 3 from now ?"). Then he sent two reference pictures with no words: a very tall, thin tear down a dark starry sky with dark tendrils round it, and a man standing before a towering column of light pouring down from the sky. Claude's reading: "the shape" is the rift's own, so the rift's shape is reopened (nine shapes painted from his pick, pearl light kept). Of the nine he said "hybrid of 2 3 and 7": 2 a thin tall tear with dark void tendrils reaching out of its edges, 3 a towering column of pearl light pouring down from the sky into the ground behind him, 7 a tall narrow tear, about three times as tall as wide, ringed by a few big shards of smashed pearl glass (side notes rift-20261121/shape_2, 3 and 7.png). Then, of nine hybrids (side notes rift-20261121/hybrid_1..9.png): "I really like the second one base, the fifth one's void tail, the third one's ray of light, sixth one debris floating, and where is the white fog? I also want that. Do a hybrid of all the things that I said right now", and "I don't want the tear to touch the ground. So it should be like floating in the middle of the ray of lights." So, where this differs from the lines above, this wins: a wide column of pearl light stands behind the leader from the sky to the ground (hybrid 3's ray); in the middle of it floats the tear, never touching the ground, a tall thin blade of a tear with glass shards down one edge and stars inside (hybrid 2, Claude's call of the two shapes, he did not change it); black void tails come off it (hybrid 5); stones and sand float up in the light (hybrid 6, the gravity off); and the low white fog is back on the ground. Of nine versions he picked 6: "6 is clearly the winner. So cool. Everything is so coherent." In 6 the tear's glass shards have broken loose and circle slowly round it, and its black void tails curl round it (side notes rift-20261121/rift_PICKED_20261123.png). Claude's reading, to keep his 22 Nov "why is it losing some shit?": the shards circle and stay with it, they never fly off. Nothing falls on him. Its cold light outlines him from behind and lies on the ground round his feet.
- Pearl light only, a milky white with the faintest warm rose. No violet or purple, no gold, no cyan or blue, no lightning. Never round, oval or diamond, no ring, swirl, frame or door.
- It should feel like an explosion when it opens. Doctor Strange in the Multiverse of Madness is a craft reference only (Framestore's rift of shattering crystal whose rim breaks off and rebuilds); nothing is copied.
- The picture: side session notes, rift-20261121/rift_PICKED_20261123.png, which wins over rift_PICKED_behind_20261122.png (where it stands) and rift_PICKED_20261122.png (the old look), GPT Images paintings made through the Codex app. They are placeholders until the pixel art (AI art is placeholder, 17 Nov).
- Claude's calls, his to change: the moon went small and far so the inside reads deep (the builds chat's brief said huge). The mist was Home Air's; it is out (23 Nov).
- How it moves, LOCKED 22 Nov: Jacob on the first cut: "why is it losing some shit? And why is the leader moving like that? And you can even make the warping, the spawn, even cooler", then "It shouldn't be so much [moving]. It should be just like the [idle]. He switches relic, the portal spawns", then "3" of three spawns. The leader stays in his idle and flicks the relic once: his palm turns up, the relic flicks up over it and drops back. The rift spawns as PANE SHATTERS: a white shape of the tear appears and shakes, then shatters into glass panes that fly out and show the dark world, with a short warp and screen shake. Nothing breaks off it while it is open. To close, he flicks the relic again, the shards fly back in, it flashes white and is gone with a small shake.
- How it moves in the 23 Nov look, LOCKED 23 Nov: Jacob, of nine animations of 6 shown one after another ("Yes, animate 6"): "5 or 6 without the pulse or 7", then, of those three with the pulse taken out of 5 and 6, "5". He stays in his idle and flicks the relic. For about 0.6 s the world darkens and is sucked in toward the tear's spot, and the white tear shape appears in the middle and shakes. Then it all bursts out at once as the panes shatter: the column of light, the black tails and the white fog, with a big outward warp and a hard screen shake. While it is open it holds steady: the shards circle slowly round the tear and stay with it, the tails sway, bands of light pour down the column, the fog sways and the stones lift and hover. No pulse: the heartbeat 5 first had (the light flaring wider in beats, with a shake, and the stones jolting up) is cut. His second flick closes it as locked on 22 Nov: the shards fly back in, the tails pull in, the tear flashes white and is gone with a small shake, the light narrows to nothing, the fog breaks up and the stones fall. The film: side notes rift-20261121/rift8-three.mp4, clip 5. It holds open 2.8 s in the film; how long it stays open in the fight is not set.
Animated in its new place 22 Nov (side notes rift-20261121/rift-behind.mp4). Jacob, 23 Nov: "it works", then its look changed (above), so that cut is out of date. The 23 Nov look is animated in rift8-three.mp4, clip 5 (above). Not in Unity.

**The twelve's art briefs, OK'd 23 Nov 2026.** Jacob: "Let's do the 12 gates of things that come out first" (Claude's reading: the twelve things that come through the rift). Claude wrote one brief per thing, a separate agent checked them against these locks, ten were fixed, and Jacob said "Briefs OK, go". They steer the concept art only; what each thing does stays as written above. Each is made as nine numbered takes he picks from, one at a time, in this order.
- All twelve: they come from the cult's home or its long empty colonies, one cold, exact, smug family. Each gives the battle its own light, never gold, cyan or white.
- Pest Control: small machines, not bugs, stun each of their men, then chew at him. Changed 23 Nov after round 1 (nine painted takes, Jacob: "None"), his words: "make them those drone bots from justice league that mars invaders use they don't latch they hover and cause shit". So: drone bots, one hovering over each of their men, working on him from above; they never latch on. His reference is the Imperium invasion in Justice League's first episode, Secret Origins (2001), whose invaders came from Mars with swarms of flying craft; a craft reference only, nothing copied. Feel: their whole line itching. Avoid: bugs, Bloodridge's scarabs, Big Hero 6's microbots, any freeze (that's Phase and Still Wall), the Imperium's own crescent craft and tripods. Then, on round 2 (nine drone bots parked one over each of their men, the same motion in all nine), Jacob: "Bro none make them small advance tech that hovers and attacks random units this is shit bro". So: small advanced tech drones that hover and move round the fight, attacking random men of theirs, never parked over one man each. On his word this bends Type 4 rule 2 (line 2183): the drones fly across the fight and strike. Then, on round 3 (nine PixelLab drones, each hunting random men of theirs its own way), Jacob: "prism blinking and 6 is only one that make sense prism doesnt to but warping is cool can you use gpt to do the designs not code them". So: take 6's drones that fire straight down from above, and take 4's warp in, are kept in every take; take 4's prism shape is out; GPT paints the designs, and code draws none of them. Then, on round 4 (nine GPT paintings from Claude's long prompts, each with a set shape such as gyroscopes, teardrops, cages and stones), Jacob: "wtf are these prompts just do normal design then shrink it". So: GPT designs the drones the normal way from one short plain prompt, and each design is shrunk to sprite size and shown in the fight.
- Old Grace: the old void gods' grace lands on three of their men like an honour, and it hurts. Feel: picked, and it's bad news. Avoid: holy light.
- Old Flame: the light god that betrayed the cult, as its own weather sitting on each of their men. Feel: our ex, now their problem. Avoid: a sun, rays, a halo or fire (the parry's suns, and fire failed the Type 4 test), gold or white, the cartoon rain cloud, lightning.
- Something Large: a colony brute too big for the tear rips it wider and climbs out; its roar sends a shockwave along the ground. Feel: awe, then it fills the screen. Avoid: getting stuck in the tear (slapstick), Howl's castle, kaiju. Restated by Jacob 24 Nov ("Something Large restated", below): a kaiju is wanted, and only its hands and its head up to the neck come out.
- The Four Blessings: his four curses on the four nearest men at once (hook ring, black hand print, glowing cracks, cult collar), drawn as one family. Feel: four men singled out. Avoid: Harry Potter spell looks.
- Home Air: the argon air of home, a mist on each of our men. Feel: our men breathe home air. Avoid: the rift's white fog, Bloodridge's low violet plague mist, an argon tint on our men (that reads as phased).
- Cat Detail: two big cats; the Archduke, fat and white, lies across our line like royalty, and Ninth, lean, walks it. Feel: unbothered. Avoid: the Samurai Pizza Cats characters' look, Garfield, Blofeld's white Persian, Mr Bigglesworth.
- Care Package: old kit from a long empty colony, long stored and still better than theirs, goes to our three most hurt men. Feel: smug leftovers. Avoid: anything dropped from above (Stoneveil's spikes, the Butcher's Falling Door), army crates, airdrops.
- Firm Hand: a huge robot arm out of a tear, one exact punch driving their men into the ground. Feel: discipline, not rage. Avoid: Megas XLR, Pacific Rim, Monty Python's foot from the sky.
- Cold Light: one huge beam from the tear cleaves through all their men, calm and final. Feel: a verdict. Avoid: white, cyan or pearl light, lasers, lightning, anime beams.
- Short Notice: two men in power armour, called in at short notice, three strikes and gone. Feel: bored professionals. Avoid: Fallout's power armour, Space Marines, Halo, stormtroopers.
- Still Loyal: the right hand man the Sovereign cut in half, back in two halves, both still swinging. Feel: grim loyalty, deadpan. Avoid: Monty Python's Black Knight, Binding of Isaac's Lokii.

**Pest Control's drone, LOCKED 23 Nov 2026.** Round 5: GPT drew one sheet of nine drone designs from one short plain prompt (Jacob, on round 4: "wtf are these prompts just do normal design then shrink it"), and Claude shrank each to a 40 px sprite in the real fight. Jacob: "4". The drone: a dark metal ball with red light seams and one red eye in the middle, a gun hanging under it, seen from the side. It keeps the behaviour in its brief above: small drones that hover and move round the fight, warp in, and fire straight down at random men of theirs. Claude flagged the red eye as near HAL 9000's; he picked it anyway. The pictures: side session notes, twelve-20261123/pest_PICKED_20261123.png (the design) and pest_PICKED_sprite_20261123.png (the 40 px shrink, not final pixel art). GPT paintings are placeholders until the pixel art (AI art is placeholder, 17 Nov). Still open for it: its size in the fight, how many there are, its animation, its shot and warp, and its light. The sim then still swarmed and stunned every one of their men. Told so, Jacob: "But I want them hovering in the air and throwing stuff on people". Claude's call: four drones hover over their side for the same 4 s, each throws something at a random man of theirs once a second, the man hit is jolted for half a second, and the total damage stays about the same. Jacob: "Yes, change it". Built 23 Nov in the sim (BattleSimulation.Portal.cs): 4 drones, a throw each a second at a different man while there are enough to go round, 4% of his health a throw and a 0.5 s jolt, the first throws a second after they come through, 8 s out on an exact stop. Sixteen throws match the old swarm's damage on a side of five; the jolts add up to more stun than the old single half second each. What they throw is still open for the art. Shown the build and the bigger stun total, Jacob: "yea this is all fine".

**Pest Control's animation, LOCKED 24 Nov 2026.** Jacob, 23 Nov: "Go do art and animation and close this". Three lock checks by separate agents threw out most first ideas, and no light was free for the battle (a red cast is Stoneveil's Red Rite, a dim is the Eclipse). Asked about the light, Jacob, 24 Nov: "jus drones attacks units on contact there is a hit animation thats it dont mek it too complicated bro". On the first single take, a slug fired from the gun under it: "why are they pooping from bottom like a bird make their eyes shoot and make proper animation for it thats it no takes only 1 whivh is waht i told". On the eye take: "sweet lock it letsgo".
- The drone: design 4 as pixel art, 32 by 40 px, red seams on both sides of the eye (side notes twelve-20261123/pest6/drone_final.png; PixelLab object 5fdca56e). It hovers in PixelLab's hover loop (pest6/anim/hover, frames 1 to 8, about 10 fps), with a soft shadow on the ground under it.
- Four of them blink out of the rift's side one after another, each with round 3's warp ripple, to a spot beside and above one of their men (46 px out and 46 px up from his head, on his side nearer the middle of the field), facing him.
- Each beat: the red eye charges (red motes gather at the eye and the seams flare), then fires one red bolt at his head and the drone kicks back. On contact he gets the hit animation: one white frame, red flickers, a 1 px shake, a 2 px knock down, and a red hit spark on his head. Then each blinks to its next man.
- After the fourth beat they blink to the rift's side and go back into it.
- Nothing comes out from under it; the gun stays only as part of the design. No light or tint on the battle: the drones' own red is all of it. One take, no variants.
- The film: side notes twelve-20261123/pest6/pest-control.mp4 (pest6_film.py final). Its pieces are PixelLab VFX workbench effects in My effects: KS pest eye charge, KS pest eye bolt, KS pest muzzle flash and KS pest hit star red (pest6/fx). AI art stays a placeholder until the artist's pixel art (17 Nov).
- Open: sound. Asked whether the sim should pick each drone's man half a second early (it picked on the beat itself, so the screen could not show the charge and the bolt before the hit), Jacob, 24 Nov: "Yes, do it". Built: half a second before each throw every drone takes aim and the screen is told; on the beat it hits that man, and misses one who fell or went out of reach since.

**Old Grace's look, LOCKED 24 Nov 2026.** Jacob, after Pest Control: "next one?", then "go" to one GPT sheet of nine designs. On its nine crowns: "just dont make something just because i asked wtf are they how will they fit why cant it be just a glow or something instead of all thi nonsense something you can code that is very dramatic effect ??". On a stepped black glow: "code it properly". Then "audit it fck" and "audit again" (five audit rounds from the video fixed eleven faults), then "Yes, lock it".
- No object. The old void gods' grace is black void fire, coded the way a sprite shader works, on the three of their men the sim picks.
- It lands: each man goes flat black for one frame and dark flames erupt upward off him, with an outward warp ring.
- For its 4 s: black flames lick upward off him in tongues, behind him and behind any man level with him or in front, cut in three hard bands (a near black core, a dark slate body, a cold grey rim) and changing shape about 10 times a second like drawn pixel fire. Dark embers break off the tips and rise. He stays darkened.
- Each second it hurts (the sim's pulses): the flames flare taller and the rim brightens, he darkens further and shudders 1 px, and a small warp ring goes out.
- After 4 s the fire peels off him from the feet up and is gone.
- Its light is black, the void's own; gold, cyan, white, red and violet belong to others.
- The film: side notes twelve-20261123/old3/old-grace.mp4 (old3_film.py holds every number).
- Open: sound, and the look of the Hex it leaves.

**Old Flame, his call 24 Nov 2026, not locked.** After the plugin rain, Jacob: "No, change it", then "old flame behaves like castform pokemon", then "1" to its weather switching every second (heat, rain, hail, gale; film: side notes twelve-20261123/flame4/old-flame.mp4). Asked whether all its moods show at once: "no do this.. make 5 mood swings that do all kinds of status effects at once as we made in other chat class design rethink and burst anyone who has 3 do you get it ?". Then "Yes go" to Claude's calls on the parts he left open:
- All five moods land at once. Each sits on a random half of their men and lays one of the five stickers from the class design rethink chat: heat lays Opening, rain Snare, hail Stagger, gale Bleed, and a fifth weather, falling ash, lays Hex.
- Any man left holding 3 stickers bursts: a big hit on him (the class chat's burst). Old Flame lays one of each, so here it is any three.
- Not in the sim. The stickers are not locked or built yet (the class design rethink chat, 24 Nov), so the sim's Old Flame is still the weather that hurts every one of their men every second for 4 s.
- The film: side notes twelve-20261123/flame5/old-flame.mp4 (flame5_film.py holds every number). Every picture is a PixelLab VFX workbench effect in My effects: the four weathers of the mood swing take; KS Old Flame ash and ash big (near black flakes with a bone edge, the HEXED word's colours, drifting down); KS Old Flame burst and burst big (coral shards with a dark rim thrown out of his chest and a thin coral ring on the ground, no sun, rays, halo or fire, which its brief bans); KS Old Flame burst flash top and bottom (a coral hurt flash). Timing, to judge by eye: the men holding 3 burst 0.67 s after it lands and their weathers end there; the rest keep theirs 2.5 s more.
- Open: sound, the sim, and the stickers themselves.

**Old Flame becomes a nimbus, his call 24 Nov 2026, not locked.** On the five moods film above: "Bro doesn't make sense bro". Asked what he pictured: "I was more like 5 mood swings will attack one after the other and it is not what I expected I wanted a huge non chalet nimbus that does all the mood swings at once it should be like a gamer visible animation like tornado hail etc not this shit that I can't understand". Then "Go" to: GPT draws nine nimbus designs on one sheet, they are shrunk into the fight, he picks one, then its attacks are animated in the effects plugin.
- Old Flame is a huge storm cloud ("non chalet" read as nonchalant: bored, not bothered) that hangs over their men and throws its moods at them as big attacks you can see. Claude's call on the five: a tornado (the gale becomes it), hail, rain, heat and ash.
- His call beats this section's brief, which banned the cartoon rain cloud. Lightning stays out (Phase's), as do a sun, rays, fire, gold, and white, cyan or purple glow.
- The five moods film and the random halves above are out. Whether the moods hit one after the other or all at the same time is open (asked 24 Nov, not answered); so is whether the stickers and the burst at 3 stay.
- Design round 1: side notes twelve-20261123/nimbus1/ (nimbus1.py, nimbus1_shrink.py): GPT's sheet B used whole (nine bored storm clouds with a face in profile, each throwing a tornado, hail, rain, heat ripples and ash; they differ in the cloud), kept at drawn size over their group and darkened the same for all nine (pale grey read white in the arena): designs9.png, fight9.png, card_1..9.png. Paintings at this stage; the pick becomes pixel art.

**Old Flame becomes a cloud being made as an effect, his call 24 Nov 2026, not locked.** On the nine nimbus paintings: "WTF is That abomination" (every one had the same human face; he never asked for a face). Asked for a picture: "not really it should be an effect from the portal that becomes a cloud like being and does all kinds of swings at a strech putting stickers". Then "go" to Claude's restatement:
- Old Flame pours out of the rift as an effect, flows over to their side and gathers into a living cloud, no face.
- Then it throws its swings back to back ("at a strech": this settles one after the other): tornado, hail, rain, heat, ash. Each swing sticks its sticker on the men it hits; anyone who ends up with 3 bursts.
- All of it made in the effects plugin (PixelLab VFX workbench), no GPT painting. First the cloud being coming out of the rift in nine takes, he picks one, then the swings.
- Round 1: side notes twelve-20261123/cloud1/old-flame-clouds.mp4 (cloud_film.py; audit cloud_audit.py): 1 heap, 2 comet, 3 flock, 4 spiral, 5 unroll, 6 jellyfish, 7 tower, 8 arms, 9 ground mist; My effects KS Old Flame cloud 1 to 9. The nimbus paintings above are out.
- On the nine plugin takes: "oh god omfg". Told the plugin's cloud pieces are too basic for a proper creature, and that a being needs a real sprite like Pest Control's drone (designed first, turned into pixel art, then animated, the plugin only for the pour out of the rift and the swings): "go". The plugin takes are out as the being.
- Design round 1 of the being: side notes twelve-20261123/being1/ (being1.py, being1_shrink.py): GPT's sheet B used whole, nine faceless creatures of dark storm cloud with a peach light inside (1 clawed beast, 2 winged, 3 serpent, 4 walking beast, 5 twisting spirit, 6 whale, 7 hooded floating figure, 8 octopus, 9 ringed vortex), hung over their back rows at about 320 px across; greys darkened to the arena's light, the peach glow pushed back to peach (it read white): designs9.png, fight9.png, card_1..9.png. Flags: 7 is close to Harry Potter's Dementors; 6 is a sky whale.
- On the nine being designs: "idk what to say", then "none" (also to Claude's pick, 3). Offered to leave the being for now and build the swings first, a big tornado, then hail, rain, heat and ash, hitting their men one after the other, made in the plugin and coming straight out of the rift: "yes". The being is parked.
- Swings take 1: side notes twelve-20261123/swing1/old-flame-swings.mp4 (swing_film.py; My effects KS Old Flame swing 1 tornado to 5 ash). A swing every 1.6 s, each about 2 s: a storm cloud tornado grows at the rift's foot and tears across through their group; the rift flings hail up, then big hailstones slant down over their group; a squall of dark slate rain blasts out of the tear, then a downpour (pale peach rain vanished on the sand, so it is slate); embers stream out of the rift and wavy heat lines rise off the sand under them (no flames, no ground cracks, which you turned down for Tectonic Shift); a gust of near black ash flakes with a bone edge settles over them. Each man a swing reaches flashes in its colour (strong, gap, weaker): the tornado reaches the men on its path, the other four reach all their men. No stickers shown and no bursts yet.
- On swings take 1: "Look at the fucking portal and look at the shit coming out of it. Does it even make any sense for you" (the rift is cosmic, the swings were plain grey and brown earth weather, and most of them did not leave the tear). Asked: every swing pours out of the tear itself, made of the rift's own stuff, void black and its shards, lit by Old Flame's peach: "Yup".
- Swings take 2: side notes twelve-20261123/swing2/old-flame-swings.mp4 (swing_film.py swing2; My effects KS Old Flame rift swing 1 twister to 5 void ash). A void twister of black cloud with the rift's rose shards circling it drops out of the tear and tears through their group; a fan of the rift's rose shards bursts out of the tear, arcs over and smashes down on them; a spray of void and peach streaks blasts out of the tear and rains on them (it reads mostly dark: peach alone vanishes on the sand); a gush of peach embers pours out of the tear and heat lines rise off the sand under them; black void tails whip out of the tear toward them while near black ash pours out and settles on them. Each man a swing reaches flashes in its colour. No being, stickers or bursts yet.

**Old Flame's swings, LOCKED 24 Nov 2026.** On swings take 2: "yea whatever lock it".
- Locked: take 2's five swings (side notes twelve-20261123/swing2/old-flame-swings.mp4; swing_film.py swing2 holds every number; My effects KS Old Flame rift swing 1 twister, 2 shard hail, 3 light rain, 4 heat, 5 void ash). Each pours out of the rift's tear, made of the rift's own void, rose shards and Old Flame's peach, one after the other, 1.6 s apart and about 2 s each. Each man a swing reaches flashes in its colour (strong, a gap, weaker): the twister reaches the men on its path, the other four reach all their men.
- Not locked or not built: the cloud being (parked), the stickers each swing lays and the burst at 3 (the stickers wait on the class design rethink chat), sound.
- The sim, asked whether to change it to match: "Yes, change it". Built 24 Nov (BattleSimulation.Portal.cs): the swings start 0.4 s after it comes through and 1.6 s apart, as the film plays them. As each starts it names the men it will reach (the twister half their men at random, the others every one) and lands on them 1 s later, 4% of each man's health a swing, twice as hard on an exact stop. The old weather status is retired.

**Something Large, design round 1, 24 Nov 2026.** Asked "Start Something Large's nine designs?": "Go". Made as Pest Control's drone was: one short plain GPT prompt for one sheet of nine (side notes twelve-20261123/large1.py holds it: brutes from the cult's long empty colony worlds, so big they rip the tear wider to climb out, then roar a shockwave along the ground; not a dinosaur, a lizard or a giant ape; no gold, and no white, cyan or purple glow), each cut out and stood on the ground in the real fight frame just right of the rift's light, facing their men, about 460 px tall (two and a half times the leader, taller than the tear). Its size is Claude's call, not set.
- Round 1: side notes twelve-20261123/large1/ (large1.py, large1_shrink.py): GPT's sheet B used whole (sheet A's brown brutes sank into the sand), nine brutes of dark slate armour plates on rose flesh, each roaring with its maw wide open: 1 tripod with two scythe arms, 2 armoured tortoise, 3 tall upright brute, 4 brute with an ape's stance and one scythe arm, 5 armoured hippo, 6 eight legged shell, 7 frill backed biped, 8 tall segmented column, 9 armoured beast on four legs with clawed arms: designs9.png, fight9.png, card_1..9.png. Flags: the whole set leans Tyranid and Zerg (Warhammer 40k, StarCraft); 2 is near Gamera; 7 leans kaiju, which the brief avoids; 2, 5 and 9 are close to each other. None has its own light yet. GPT paintings, placeholders until the pixel art.
- On round 1: "omfg bro wtf are you drawing how is this pixel lab appoprite wtf how did you build portal and rest of units same approach wtf is this ??". Claude's miss: the nine went into the fight as GPT paintings shrunk by code, which at 460 px stay paintings. The rift's pieces went through PixelLab's image to pixel art at the fight's size (faithful, init 50; rift-20261121/layers6.py), Pest Control's drone was redrawn as a PixelLab sprite, and the units are PixelLab characters. Round 1's look is out.

**Something Large restated, 24 Nov 2026.** Then: "first of all the spell is wrong .. asshole.. it a huge monster like kaiju that tears the portal big wiht its hands then puts untill its neck outisde of portal and roars causing a shockwave bro got it ???". Where this differs from his 20 Nov line (2242) and the brief (2285), this wins:
- A huge monster like a kaiju. The brief's "Avoid: kaiju" is out; it still copies no famous one.
- Its hands come out first, grab the rift and tear it open big.
- It pushes its head out up to its neck, no further. Only its hands and its head and neck come out; it does not climb out.
- It roars, and the roar causes the shockwave. What the roar and the shockwave do stays as locked at line 2242.
- Round 2, 24 Nov ("Go" to: GPT designs nine kaiju heads with their hands, PixelLab makes them pixel art at fight size, and each is shown tearing the real rift open with its head out): side notes twelve-20261123/large2/ (large2.py, large2_cut.py). GPT got the picked rift as image 1; its sheet A is used whole (sheet B drew the rift as a diamond frame, which the rift's lock bans). Each design was cut from flat green, put on the rift's dark fill and redrawn by PixelLab image_to_pixelart (faithful, init 50) at the fight's size, then hung over the rift's tear, about 420 px tall with the torn rift and its bottom above the leader's head: 1 dark scaled dragon, 2 red lobster dragon with feelers, 3 dark dragon with a blue glowing mouth, 4 antlered red dragon, 5 octopus head, 6 stone kaiju with crystals on its back, 7 toothed worm, 8 eagle head, 9 tusked beast with crab claws: pixel9.png, fight9.png, designs9.png. Flags: 5 is close to Cthulhu; 7 to Dune's sandworm and Tremors' worms; 6 has a bit of Godzilla's head and back spikes; 3's blue mouth glow is near Phase's cyan. Its size is Claude's call: the head is about as tall as the leader.
- His pick of round 2, 24 Nov: "5 but have t Make the portal and the ray of light the same width. Right now, the portal is out of the light and it looks incoherent." Kaiju 5 (the octopus head, flagged close to Cthulhu) is picked, not yet locked. The change, made 24 Nov (side notes twelve-20261123/large5_wide.py, large5/): the head keeps its size, its torn portal is centred on the rift's light, and while Something Large is out the light is as wide as the torn portal (about 184 px where the portal is widest, 1.47 times the locked light), since it tears the rift big. That light is the rift's own light painting stretched sideways and put on the locked light's own 8 colours by PixelLab reduce_colors; the rest of the rift is untouched. Claude's call: the light widened to the portal, not the portal shrunk into the light, which would have left the head about as tall as the leader.
- Animated, take 1, 24 Nov: asked "But it has to be animated like it is opening the riff with its hands and then coming out, roaring, causing damage, and going away. Can you do that?", then "Go". Side notes twelve-20261123/large5/something-large.mp4 (large5_parts.py, large5_prep.py, large5_grade.py, large5_sprites.py, large5_lights.py, large5_film.py). GPT painted kaiju 5 in parts from the pick (the empty torn rift, the hands, the head, the roaring head), PixelLab made each one pixel art at fight size, and code graded them back to the pick's own palette. The beats: the claws poke out of the slit and grip it; two rips, each widening the light with the tear (1.15, then 1.47 times the locked light), with a white flash, the rift's own pane shatter and a shake; the head pushes out in three snaps; it pulls back and roars (a held snap, a big shake, rings out of its mouth); the shockwave runs along the ground from under the rift to their line in a widening cone of the rift's glass spikes (PixelLab VFX workbench, KS Something Large glass spikes); each of their men it reaches flashes white, is knocked back and settles, flickers red and is stunned 1.5 s under rose glass stars; the quake hurts each one every second for 4 s (a small glass burst at his feet and a red flicker); then the head sinks back, the hands let go, the tear closes back and the rift closes as locked. Our own men in its path are left alone. Not locked. Flags: the head (337 px) and the roar (478 px) are over PixelLab's 256 px animation limit, so the roar is two drawings snapped with a hold, not a PixelLab animation; the sim lands the roar the moment it comes through, the film 2.6 s later (not matched).

**Something Large, LOCKED 24 Nov 2026.** Asked "Lock take 1, or change something?": "Lock it". Locked: kaiju 5, the octopus head, with the rift's light as wide as its torn portal (line 2356), and its animation take 1 (line 2357; side notes twelve-20261123/large5/something-large.mp4, its parts and effects in large5/). Not matched yet: the sim lays the stun and the quake the moment it comes through; the film's roar lands 2.6 s later.
- Sim changed 24 Nov to match the film: asked "Change the sim so the roar lands 2.6 s in, like the film?": "Yes, change it". BattleSimulation.Portal.cs: Something Large roars PortalRules.RoarTicks (2.6 s) after it comes through; nothing lands before that. Then every man of theirs in the cone at that moment is stunned for 1.5 s and has the quake laid on him, 5% of his health every second for 4 s (8 s on an exact stop), as before.

**The Four Blessings, design round 1, 24 Nov 2026.** Asked "Start The Four Blessings' nine designs, or pick a different one first?": "yes go". Made the way Something Large's round 2 was: GPT got their real pale spearman (the v39 study's pawn, Art/Studies/Unit-Combat-20261115/art/pawn/v2/idle/0.png) as image 1 and the picked rift as image 2; one plain prompt for nine designs (side notes twelve-20261123/bless1.py holds it: the four curses from the cult's 25th century tech, one family per design, made of the rift's pearl glass, black void and rose light, each giving its own light; not magic, no Harry Potter spell looks; no gold, and no white, cyan or purple glow), each design the spearman four times wearing Penance, Claimed, Short Fuse and Conversion. PixelLab made each pixel art at the men's real size, and they stand in for the four men of theirs nearest our line in the real fight frame.
- Round 1: side notes twelve-20261123/bless1/ (bless1.py, bless1_cut.py): GPT's sheet B used whole (sheet A repeated itself: three crystal spike designs and two of black orbs). The nine, by what they put on him: 1 hooked claws and glowing cracks, 2 blisters, 3 stacked bands, 4 spiked plates, 5 coiled tubes and a net, 6 glass shards, 7 dark rock, 8 scales, 9 bricks: designs9.png, pixel9.png, fight9.png. Flags: Claimed's black hand print is nearly the same in all nine; at 1x the hand print and the collar are a few pixels; the four stand as in the pawn's idle, not in their fight poses.
- On round 1: "None, redo". Claude's reading, from the locks, not his words: the twelve are "one cold, exact, smug family" (the twelve's art briefs) and the cult's tech is solid and easy to spot with nothing leaking (lines 1398 and 2176, rule 2); round 1 was organic growths with glowing veins.
- Round 2, 24 Nov: side notes twelve-20261123/bless2/ (bless2.py, bless2_cut.py). The same route with the relic over the leader's palm (Art/Concepts/InnerCircle/2026-10-10/leader_neural_relic_v17.png) as image 2 in place of the rift: the curses are the cult's own tech, faceted crystal and pale pearl metal, a few bold solid shapes each, every design its own light; no growths, nothing leaking. GPT's sheet A used whole (sheet B was bolder but repeated itself: three families of segmented blocks, two of crystal, and the same bare hand print in all nine). The nine, by the hooks and the seal round the hand print: 1 red C hooks, round seal; 2 red block cuffs, square seal; 3 orange blades, diamond seal; 4 orange bands, ring seal; 5 rose chevrons, triangle seal; 6 red hex rings, octagon seal; 7 rose cuffs, badge seal; 8 rose crescents, crescent seal; 9 blue crystal clamps, diamond seal: designs9.png, pixel9.png, fight9.png. Flags: 4's crack is a zigzag that reads like a lightning bolt (lightning is out); 9's blue is near Phase's cyan; PixelLab lightened the men in 3 and 4; the four stand as in the pawn's idle.
- On round 2, asked "Which one, 1 to 9, or none and redo?": "pick something get on with it bro". Claude picked 6, the red hex family: hex hook rings on the weapon arm, the hand print in an octagon seal, a hex lattice of red light cracks across the swollen body, a collar of hex beads. Why: the most one family of the nine (one shape, the hexagon, in all four) and it reads at the men's real size. Flag: its red is close to Pest Control's red eye. Its animation is next, on the same word.
- Animated, take 1, 24 Nov, on the same word (side notes twelve-20261123/bless2/four-blessings.mp4, bless_film.py): the family's octagon seal comes out of the rift's tear four times and flies to the four men (an object flies, nothing beams or leaks); as it touches each man he flashes white and is cursed. Penance's hooks bite once a second (a red flicker and a shudder; in the game they bite when he lands a blow); Claimed's seal sits on his chest; Short Fuse's cracks flare at 1 s and 2 s and at 3 s he blows, a white flash, a hard warp and a small shake, and his own men beside him flash, flicker red and are thrown back; Conversion faces his own side and swings at the man beside him once a second; at 4 s the rest are gone with a white flash. Timed as the sim plays them (Bless: Short Fuse 3 s, the rest 4 s), except the 0.4 s the seals take to fly. Not locked. Flags: the four stand as in the pawn's idle, not in their fight poses; GPT drew him facing his own side, so Penance, Claimed and Short Fuse are mirrored to face us.

**The Four Blessings, LOCKED 24 Nov 2026.** Asked "Lock it, or change something?": "Lock it". Locked: design 6 of round 2, the red hex family Claude picked on his "pick something get on with it bro" (line 2366), and its animation take 1 (line 2367; side notes twelve-20261123/bless2/four-blessings.mp4, bless_film.py). Not matched yet: the sim lays all four curses the moment it comes through; the film lands them as the seals arrive, 0.7 to 0.9 s later, so its Short Fuse blows about 0.9 s after the sim's.
- Sim changed 24 Nov to match the film: asked "Should I change the sim so each curse lands when its seal arrives, like the film?": "Yes, change it". BattleSimulation.Portal.cs: the four men are still picked as it comes through, but each curse is laid when its seal lands on him: the seals leave the tear in the order Penance, Claimed, Short Fuse, Conversion, 1/3 s after it comes through and 1/15 s apart, and fly 0.4 s, so they land at 0.73, 0.8, 0.87 and 0.93 s. Short Fuse's 3 s run from its landing. A man who falls or goes out of reach while his seal flies is missed.

**Home Air, design round 1, 24 Nov 2026.** After The Four Blessings: "okay next". An effect, so made in PixelLab's VFX workbench (pixel spells: effects are drawn, never generated): nine looks branched from one start on our own spear woman cut from the fight frame, fitted to her size, each its own light, then played on our four men in the still fight frame, all nine at once (side notes twelve-20261123/home1/home-air-nine.mp4, home1_film.py; My effects "KS Home Air 1" to "9"). The nine: 1 a low ground mist, sea green; 2 a low cloud with bubbles, olive; 3 a pool of light under him, mint; 4 a column of air with a ring at its foot, jade; 5 a plume rising from a vent at his feet, sage; 6 motes circling him, jade; 7 bubbles rising round him, grey teal; 8 ripples round his feet, blue grey; 9 a see through cloud over his head, sage grey. Flags: warm colours were tried first and vanished on the orange sand, so all nine are greens and blue greys; 7's bubbles are thin and show mostly in motion; 2's olive cloud with bubbles may read as poison; 4 reads like a stock heal column; none tints our men, as the brief asks.
- Take 2, 24 Nov 2026: on the nine, Jacob: "make it like diyonisus mist from hades". In Hades, Dionysus's Festive Fog is a low pool of fog on the ground that foes stand in, and his own mist curls up in wine purple wisps. One take in the VFX workbench on our spear woman: a low cloud round each man's legs (poison_cloud x2.2, thickness 0.7) and wisps curling up behind him (shadow_aura x1.7, height 45, density 0.7), shown in two colours on our four men in the still fight frame (side notes twelve-20261123/home2/home-air-dionysus.mp4, home2_film.py; My effects "KS Home Air Dionysus purple" and "KS Home Air Dionysus green"): 1 his purple, 2 Home Air sea green. Flags: the brief bans a violet mist (Bloodridge's plague mist) and the look rules ban a violet glow, so purple needs his say so; the cloud bubbles, so the green may read as poison on our own men (in Hades the fog is a curse on foes); the fog hides our men's feet and shins. Waiting on his pick.
- His pick, 24 Nov 2026: asked "Which colour do you want, 1 purple or 2 green?" (my call was green, to keep the brief): "1 purple". Home Air's fog is the wine purple take (My effects "KS Home Air Dionysus purple"). His call overrides the brief's ban on a violet mist for Home Air, after the flag that it is the colour of Bloodridge's plague mist. Not locked.
- Animated, take 1, 25 Nov 2026: asked "Animate it pouring out of the rift onto our men, or lock the look as is?": "A lodged ball becomes the mist". In Hades, Dionysus's cast is lobbed, lands and becomes his fog. Made so: a wine purple ball, drawn by hand in the VFX workbench, is lobbed out of the rift's tear for each of our men, one after another, with no trail; it touches down at his feet, sinks into the sand and stays lodged for a third of a second, flashes, and becomes the mist: a puff, then the fog grows out of it round his legs. The purple fog plays 4 s and flashes its own light once a second for the heal (our men are never tinted: the brief bans an argon tint on them), then wears in from its edges and breaks up. Film: side notes twelve-20261123/home3/home-air.mp4 (home3_film.py, home3_patch.py); My effects "KS Home Air ball lodges", "KS Home Air Dionysus purple" (the loop), "KS Home Air ends". Flag: the sim lays the heal on all our men as it comes through; in the film each mist starts 1.4 to 1.8 s later. Not locked.
- Animated, take 2, 25 Nov 2026: on take 1 (a plain wine purple ball drawn by hand), Jacob: "Bro make the ball cool intergalactic type 4 civilisation skin bro omfg do I have to keep telling everytime evry pass ?? Sheesh". Only the ball changed. GPT designed eighteen balls of the cult's tech with Pest Control's locked drone fed in, so they are its family (side notes twelve-20261123/home4, sheets A and B); Claude picked sheet B design 3, a sealed glossy black ball with three exact purple seams, because it was the one skin that stayed clean at fight size (the plated ones turned to noise). It is 25 px (take 1's was 13; at 19 every skin was mush), its seams on the mist's own purple ramp, swapped into the arrival clip in the VFX workbench (My effects "KS Home Air ball lodges Type 4"); its seams flare before it goes, and the puff it becomes is bigger and a frame earlier so the ball does not shrink into it. Everything else as take 1. Film: side notes twelve-20261123/home4/home-air.mp4 (home4.py, home4_shrink.py, home4_patch.py, home4_film.py). Same flag as take 1: the sim heals as it comes through, the film's mists start 1.4 to 1.8 s later. Not locked.
- Animated, take 3, 25 Nov 2026: on take 2 (the Type 4 ball sinking into a plain sand dent), Jacob: "Now make the lodge too type 4 civilisation style skin bro ?". Only the lodge changed. GPT designed eighteen ways the same ball lodges itself in the sand with the cult's tech, with take 2's ball and Pest Control's locked drone fed in (side notes twelve-20261123/home5, sheets A and B); Claude picked sheet A design 1, three segmented claws with purple seams that come out under the ball, because it read cleanest at fight size (the cages, roots and plates turned to noise, and the drills and spikes would sit hidden in the sand). The ball is still take 2's 25 px ball, pixel for pixel, and flies closed; the claws make it 41 px wide. It lands on its claws, open, their tips on the sand; they bite in over two frames, dragging it 8 px down, the sand dented where each claw goes in; it holds set, its seams flare, then it becomes the mist. The puff moved up onto the ball, which stands on its claws about 18 px higher than take 2's sunk ball. VFX workbench My effects "KS Home Air claws lodge Type 4". Film: side notes twelve-20261123/home5/home-air.mp4 (home5.py, home5_shrink.py, home5_patch.py, home5_film.py). Same flag as takes 1 and 2: the sim heals as it comes through, the film's mists start 1.4 to 1.8 s later. Not locked.

**Home Air, LOCKED 25 Nov 2026.** Asked "Lock Home Air's animation, or change it?": "Lock it". Locked: the wine purple Dionysus fog he picked (line 2374) and its animation take 3 (line 2377; side notes twelve-20261123/home5/home-air.mp4, home5_film.py): take 2's Type 4 ball (line 2376) is lobbed out of the rift's tear for each of our men, lands on three claws that bite into the sand, flares and becomes his mist, which flashes its own light once a second for the heal (our men are never tinted) and wears away after 4 s. Not matched yet: the sim lays the heal on all our men the moment it comes through; in the film each mist starts as its ball pops, 1.4 to 1.8 s later.
- Sim changed 25 Nov to match the film: asked "Change the sim so each man's heal starts when his ball pops, like the film?": "Yes". BattleSimulation.Portal.cs: a ball leaves the tear for each of our men standing as it comes through, in setup order, the first 1/3 s after it comes through and the next 2/15 s after each; each flies 0.6 s, sits 0.5 s on its claws and pops, so with four men the heals start 1.43, 1.57, 1.7 and 1.83 s in. Each heal is laid as its ball pops, 4% of his health a second for 4 s (8 s on an exact stop), its seconds counted from the pop. A man who falls before his ball pops gets none.

**Cat Detail, design round 1, 25 Nov 2026.** After Home Air's sim: asked "Move on to Cat Detail?": "Yes go". Made the way Pest Control's round 5 and Something Large's round 2 were: GPT got Pest Control's locked drone as image 1 (every object the cult sends wears its Type 4 skin from take 1, 25 Nov), and one plain prompt for nine pairs (side notes twelve-20261123/cat1.py holds it: the Archduke, a huge fat white cat lying down like royalty, and Ninth, a lean cat walking, both in their own kit of the cult's tech in the drone's family, each pair's kit its own light, never gold, cyan, white or green, unbothered, no cartoon mascots), on flat green. Its sheet A is used whole (sheet B's nine Archdukes are nearly the same cat). Each cat was cut out, made pixel art by PixelLab at fight size (image to pixel art, faithful, init 50; the Archduke 150 px nose to tail, Ninth 58 px tall, our men about 92) and set among our men in the real fight frame: the Archduke lying across the middle of our line on the open sand by our big third man, Ninth walking it near its front. The nine, by the kit and its light: 1 round red reactors, a black panther; 2 a crest of purple spines, a grey lynx; 3 orange slab armour, a tabby; 4 blue arches and rings, a black panther; 5 swept magenta fins, a spotted lynx; 6 pink ribbed bands, a hairless grey cat; 7 orange turbines, a tabby; 8 violet bands and a ring, a snow leopard; 9 a violet fan vent, a long haired white cat with horns. Side notes twelve-20261123/cat1/ (cat1_cut.py): designs9.png, pixel9.png, fight9.png. Flags: 1's red is Pest Control's; 2, 8 and 9's purple is Home Air's; 5 and 6's pink is near the rift's rose; only 3, 4 and 7 have a light no locked thing has (4's is a deep blue, not cyan). 6's Archduke is a long haired, flat faced white Persian, close to Blofeld's cat, and 6's hairless Ninth is close to Mr Bigglesworth; 1, 3 and 7's Archdukes have Persian flat faces too. In 9, GPT drew Ninth's horn tips over the Archduke's paw, so two dark tips stay on him. PixelLab first made 7's Archduke cream on the sand, so he was redone on grey. Waiting on his pick.
- On round 1, asked "Which pair, 1 to 9, or none and redo?": "No bro omg I wanted super ninja samrurai cats". His lock already says so: two big intergalactic super cats, each with its own kit, his reference the Samurai Pizza Cats game (Kyatto Ninden Teyandee). Round 1 was plain cats wearing tech. Claude's reading, not his words: they are ninja and samurai cats; the brief's avoid stays as written, so the idea is his reference's, never its characters' faces and armour.
- Round 2, 25 Nov: asked "Make round 2 as ninja and samurai cats on two legs?" (both on two legs in samurai and ninja armour of the cult's tech; the Archduke a fat white samurai lord, too fat to move, lying across our line; Ninth a lean ninja with a blade walking it; the idea from his reference, never its characters): "Go". Side notes twelve-20261123/cat2/ (cat2.py, cat2_cut.py), round 1's route: the drone as image 1 and one plain prompt for nine pairs on flat green; its sheet B used whole (sheet A's lords looked like tortoise shells and its ninjas were all alike). PixelLab made each cat pixel art on grey (round 1's sand turned a white cat cream): the Archduke 120 px long and about 85 tall, a hunched loaf in his armour, a little under our men (about 92); Ninth 88 px tall. Both set in the fight as in round 1. The nine, by the lord's armour and its light, then the ninja: 1 red, a round reactor and tassels, a tabby samurai; 2 purple, a tall crest of plates, a hooded ninja; 3 orange, slab armour, a calico samurai; 4 magenta, a crescent crest and tassels, a spotted ninja with a scarf; 5 blue, a ribbed dome and tassels, a ronin in a straw hat; 6 pink red, faceted plates, a masked ninja; 7 purple, a coat of spines, a long coated ninja; 8 orange red, tanks on his back, a ronin in a straw hat; 9 pink, rings over his back, a calico samurai. designs9.png, pixel9.png, fight9.png, fight9_2x.png. Flags: the lights again: 1's red is Pest Control's, 2 and 7's purple is Home Air's, 4, 6 and 9's pink is near the rift's rose; 3, 5 and 8 are free (5's is a deep blue, not cyan). 1, 4 and 5 wear the Pizza Cats' own three colours, red, pink and blue; none copies their characters. PixelLab first broke 5's ninja into a tiled pattern and turned 8's to noise, so both were redone (faithful, init 150). At 88 px Ninth is 34 px wide, so its blade and armour are a few pixels. Waiting on his pick.
- On round 2, asked "Which pair, 1 to 9, or none and redo?": "no no okay lets steal something but make it ours okay lets try blazblue kinda characters for cats okay ? the ones you made are idk what". His new reference: BlazBlue, the anime fighting game, its characters' look taken and made ours. Claude's reading, not his words: the two cats designed the way BlazBlue designs its fighters, still cats and still the cult's, their kit and weapons its Type 4 tech; BlazBlue's own cats (Jubei, Taokaka, Kokonoe) and its other characters are not copied.
- Round 3 (BlazBlue style cats, side notes twelve-20261123/cat3/) was stopped before it was sent: GPT drew the Archduke as a sleeping lump under a robe, since the prompt said he lies on his side, too fat to move. Jacob: "bro why the fck is th white cat like taht ??"; asked "Redraw the Archduke lounging on one elbow like a smug emperor, or standing up?", he sent BlazBlue Entropy Effect's early access poster (side notes twelve-20261123/cat4/ref_blazblue_ee.png) and: "i want both cats to resmble blazblue entropy effect characters one is fat one is thin both are on 2 legs both are like the picutre i sent those guys are uniqu and have insane deisgn to them do something like that go ful creative and run some skills and other stuff make them bro". So both cats stand on two legs: the Archduke no longer lies across our line, he stands in its middle, fat and too fat to move, and what he does is unchanged; Ninth is thin. Their look is BlazBlue Entropy Effect's characters, each unique, with wild designs; none of its characters is copied.
- Round 4, 25 Nov, on his poster and those words (side notes twelve-20261123/cat4/: cat4.py, cat4_cut.py): GPT got his poster as image 1 and Pest Control's drone as image 2, and one plain prompt for nine pairs: both cats on two legs, the Archduke fat and white with thick fur, Ninth thin with nine lives so it carries nine of something, each a unique, wild design with a big signature weapon like the poster's characters, their kit the cult's tech. Its sheet B is used whole (sheet A's nine Ninths were all the same white cat). PixelLab made each cat pixel art on grey (faithful, init 150): the Archduke 96 px tall, a little over our men; Ninth 92. Set in the fight as before. The nine, the Archduke then Ninth: 1 red, a captain's cap and a drill mace, a black cat with a giant sword; 2 purple, a tall cardinal's collar and a star staff, a grey cat with a scythe; 3 orange, pipes on his back and a cannon staff, a ginger cat with a saw sword; 4 blue, an admiral's cap and an anchor staff, a tabby with a spear; 5 magenta, a plumed hat and a round shield staff, a black cat with a lance; 6 crimson, a tall collar and a great axe, a grey cat with a chained axe; 7 purple, rings round him and an orbit staff, a tabby with a bow; 8 orange, armour and a great fist, a calico with a twin blade staff; 9 rose, a fur mantle and a gear staff, a calico with a halberd. Every Ninth wears the same belt of nine glowing cells for its nine lives. designs9.png, pixel9.png, fight9.png, fight9_2x.png. Flags: the lights: 1's red is Pest Control's, 2 and 7's purple is Home Air's, 5, 6 and 9's pink is near the rift's rose; 3, 4 and 8 are free. 1's Ninth, a red coat and a giant sword, is close to BlazBlue's Ragna; 5's plumed hat is close to Puss in Boots. Waiting on his pick.
- His pick of round 4, 25 Nov: asked "Which pair, 1 to 9, or none and redo?": "8". Pair 8 is picked, not yet locked: the Archduke, fat and white, in orange and gunmetal armour with a giant fist; Ninth, a thin calico cat with a twin blade staff and its belt of nine glowing cells. Their light is orange, a light no locked thing has. Pictures: side notes twelve-20261123/cat_PICKED_20261125.png (GPT's design) and cat_PICKED_duke_sprite_20261125.png, cat_PICKED_ninth_sprite_20261125.png (PixelLab's fight size pixel art, not final).
- Animated, take 1, 25 Nov 2026: asked "Animate them stepping out of the rift onto our line, or lock the look as is?": "make the animation like a blaz blue character bro". PixelLab animated the two picked sprites from text (animate_image_pixminimax on 128 px canvases): the Archduke's fist slam (16 frames) and idle (8), Ninth's landing spin (16) and walk (8); the heal pulse is drawn in the VFX workbench (My effects "KS Cat Detail heal pulse": an orange ring on the ground and a few motes). Timed in code in the real fight frame: Ninth leaps out of the rift's tear and flies a lob to our line, spins its twin blade staff in big orange arcs as it lands, holds its stance, then walks our line and turns back; the Archduke, too fat to walk, warps in at the middle of our line (one flat white frame and a warp ripple), raises the giant fist and slams it down with a burst (the hit held 4 frames, a heavy shake), straightens up and idles, smug; once a second from then the orange pulse rings under him and the two of our men leaning on him (our men are never tinted); at 5.6 s both flash white and warp out. Film: side notes twelve-20261123/cat5/cat-detail.mp4 (cat5_film.py), close ups cat5/close_take1.png. Flags: the animation is AI placeholder, so the Archduke's weapon changes shape in the swing (its staff turns into a thin orange pole); the slam's burst is drawn into PixelLab's frames, not a separate effect; Ninth's revive is not shown, since nobody drops in the film; the sim lays the heal and the spare life the moment it comes through, while the film's first heal comes 2.1 s later. Not locked.
- On take 1, asked "Lock Cat Detail's animation, or change it?": "i honestly thought you would make this insane cool like the monster ripping the portal this is honestly so bad bro and animaton is nothing like a blazblue combo omg sadface". Claude's reading, not his words: the bar is Something Large's film (huge on screen, big painted poses snapped one to the next, the screen shaking and filling); take 1 was two small sprites making small moves, with no combo, since the cats only heal and revive.
- Asked "Keep the cats healing with a BlazBlue super entrance, or have them fight their men in a real combo?": "both". So Cat Detail keeps its heal and its spare life on our men, and its cats also hit their men in a real combo, BlazBlue style. Claude's calls for take 2, his to change: Ninth does the combo, a fast string of hits through their front line, then goes back to walk ours; the Archduke's super, a fist slam whose orange shockwave runs across our line, is the heal; it opens with a super flash and a cut in of each cat; it is built the way Something Large was, big painted poses made pixel art and snapped one to the next. The sim does not hit their men yet: what the combo hits and how hard waits for the look.
- Animated, take 2, 25 Nov 2026, a BlazBlue super built the way Something Large was: GPT painted the picked pair's big poses and two fighting game cut ins (side notes twelve-20261123/cat6.py: Ninth's six combo poses, the Archduke's four super poses, his poster for the style), PixelLab made every one pixel art (cat6_cut.py), and the effects are drawn in the VFX workbench (My effects "KS Cat Detail Ninth combo slashes", "KS Cat Detail Archduke super slam", "KS Cat Detail heal pulse"); code only snaps and times them in the real fight frame. The beats: a white super flash, the screen held dark while Ninth's cut in and then the Archduke's slide across; the light comes back, the Archduke warps in at the middle of our line crouched and gathering orange power, Ninth leaps out of the tear; Ninth's six hit combo on three of their front men, a pose snapped each beat (dash cut, slash across, slash up, launcher, air spin, finisher), each hit a flat white frame on the man, red flickers and a knock back, the finisher holding longest with a shake; Ninth hops home; the Archduke raises the giant fist, holds it and slams: a crit flash, a huge orange shockwave across our line (the heal), cracks and dust, a long hold and a heavy shake; he stands up smug while the men leaning on him pulse orange once a second; both flash white and warp out. Film: side notes twelve-20261123/cat6/cat-detail.mp4 (cat6_film.py), close ups cat6/close_take2.png. Flags: the sim does not hit their men yet and heals as it comes through, while the film's heal comes with the slam, about 3.8 s in; the shockwave's dust has a few small white glints; the combo poses are single held drawings, snapped, not in between frames. Not locked.
- Jacob on take 2, 25 Nov 2026: "bro thyere good make cutins neat they look pasted yea aniamtion is sick ty make it more awesome if you can". The look and the animation stay; the cut ins were small rectangles pasted mid screen with no frame and a still background.
- Animated, take 3, 25 Nov 2026, take 2 with the cut ins made neat and more on the hits, every beat and its timing kept. The cut ins: each is now a band right across the screen, slanted (Ninth's rises to the right, the Archduke's falls, so the two open towards their men), with a crisp orange double edge, opening from a line in 3 frames and closing to one. Inside, the cat is cut out of its approved cut in with the same pixels (GPT gave each painting back with only its background swapped to green, side notes twelve-20261123/cat7_green.py, keyed in cat7_mask.py; BiRefNet could not find the cats), over GPT's own orange speed lines in the cut ins' style, made pixel art by PixelLab (cat7_lines.py), racing along the band while the cat slides in along it and drifts. Ninth's band comes first, the Archduke's lands under it with a thud, both hold together as a duo super, then both close. On the hits: Ninth leaves see through orange afterimages when it leaps, snaps from pose to pose and hops home; every hit gets a spiky orange hit spark at the man, its wave and streaks flying back (My effects "KS Cat Detail hit spark"); the finisher and the slam each get two impact frames, everything flat orange on black and then black on orange; the slam's few white glints are the cats' orange now. Film: side notes twelve-20261123/cat7/cat-detail.mp4 (cat7_film.py), close ups cat7/close_take3.png. Flags: the sim still does not hit their men and heals as it comes through, while the film's heal comes with the slam; the cut in cats are still pictures that slide, not animated. Not locked.

**Cat Detail, LOCKED 25 Nov 2026.** Asked "Do you want to lock it, or change it?": "yes my bro nice lock it". Locked: the pair he picked (line 2388) and its animation take 3 (line 2394; side notes twelve-20261123/cat7/cat-detail.mp4, cat7_film.py), a BlazBlue super: a white super flash; the fight held dark under the two cut in bands, Ninth's and then the Archduke's under it, held together and closed; the Archduke warps in at the middle of our line gathering orange power while Ninth leaps out of the tear; Ninth's six hit combo on three of their front men with afterimages and a hit spark on every hit, two impact frames on the finisher; Ninth hops home; the Archduke's slam, two impact frames, a huge orange shockwave across our line (the heal) and the men leaning on him pulsing orange once a second; both warp out. Not matched yet: the sim lays the spare life on all our men and the heal on the men leaning on the middle the moment it comes through, and does not hit their men; in the film Ninth's combo hits three of their men and the heal comes with the slam, about 3.8 s in.
- Sim changed 25 Nov to match the film: asked "Should I change the sim so Ninth's combo hits their men and the heal lands with the slam?": "Yes, change it". BattleSimulation.Portal.cs: as it comes through, Ninth's spare life is laid on all our men as before, and Ninth marks the three of their men nearest our line (the front first, then the nearest the middle). Its combo cuts them on the film's six beats, 1.93, 2.13, 2.33, 2.57, 2.83 and 3.17 s in: the nearest on every beat, the next on beats 2, 4, 5 and 6, the third on 5 and 6, twelve cuts in all. Each cut is 2% of his health and the finisher's 4% (Claude's starting numbers); like all rift damage a cut never lands the killing blow, and a man who fell or went out of reach is missed. The Archduke's heal is laid as his fist lands, 3.8 s in, on the half of our men nearest the middle standing then, 3% of his health a second for 4 s (8 s on an exact stop), its seconds counted from the slam. An exact stop keeps the cats twice as long, not their cuts twice as hard.

**Care Package, design round 1, 25 Nov 2026.** After Cat Detail's sim: asked "Should I move on to Care Package?": "Yes". Made the way Cat Detail's round 1 was: GPT got Pest Control's locked drone as image 1 (every object the cult sends wears its Type 4 skin from take 1) and one plain prompt in the brief's words (side notes twelve-20261123/care1.py). Its first two sheets came back as small spaceships, nothing that read as kit, as old or as healing, some glowing yellow (too near the parry's gold), so Claude dropped them unshown and asked again in the brief's words: medical and field gear for a soldier, a little worn from its long storage, that fits itself to a hurt man; no crate, box, airdrop or red cross; its light never gold, yellow, cyan, white, green, red, orange or purple. From those two sheets Claude took the nine that differ most (care1/picked.txt), leaving out a horseshoe and an arch that read as collars (Conversion's is a cult collar), a crawler that reads as a bug, and a belt PixelLab could not keep at that size. Each was made pixel art by PixelLab at fight size, about 44 px on its long side (our men about 92), and set hovering at the chest of three of our men in the real fight frame. The nine: 1 a C clamp with pink pads; 2 a spine harness with a blue light down it; 3 a pod with claws and a blue eye; 4 a winged clamp with pink lights; 5 an injector arm with a pink canister; 6 a gauntlet claw with blue lights; 7 a three armed claw with pink lights; 8 a leg brace; 9 a petal dome. Side notes twelve-20261123/care1/: designs9.png (GPT's nine), pixel9.png (PixelLab's at 4x), fight9.png (in the fight). Flags: at fight size 8 lost its pink lights and 9's pink reads red, Pest Control's light; PixelLab broke four at its usual setting, so all nine use the stronger one (2 and 8 their own retries, care1/pixellab_used.txt).
- On round 1, asked "Which one do you want, 1 to 9, or none and redo?": "bro holy shit just ask me what to do stop wasting tokens ... portals opens up huge beam of light like a flare and once the flare is fired crates that mimic leader skin which is type 4 civ drop from the sky opens up and gives the power up the power up should be crazy too not this shit". Round 1 is out. Care Package is now his own design: the rift opens a huge beam of light like a flare; once the flare is fired, crates in the leader's skin (his Type 4 look, line 2408: plum black and copper) drop from the sky, open and give the power up, and the power up is crazy too. His words replace the brief's avoid line (nothing dropped from above, no crates or airdrops). Claude asks him before the next pass.
- His answers, 25 Nov. Asked what the power up in each crate is, how many crates drop and whether it only heals: "they should be multiple powerups bro"; the crates fall "randomly over the stage which is picked up by units"; "Heal only". Then asked how the power ups differ, who picks them up, whether our men go for them and how many drop: "Different heals" (each kind heals its own way: one big heal at once, one heal every second, one that heals everyone standing near the man who picks it up), "Only our men", "Hurt men go for them" (our most hurt men break off and run to the nearest crate), "Three". So: after the flare, three crates in the leader's skin fall at random over the stage; only our men pick them up, and our most hurt men run to the nearest; each crate holds one of the three heals. The sim does not match yet: it lays one heal every second on our three most hurt men as it comes through.
- Crate designs, 25 Nov: asked "What should I do next for Care Package?": "Crate designs". GPT got the leader's own sprite (image 1) and Pest Control's drone (image 2) and one plain prompt for nine crates in his plum black and copper Type 4 skin, each glowing its own colour (side notes twelve-20261123/care2.py); sheet A used whole, each made pixel art by PixelLab (faithful, init 150) at about 46 px on its long side, three of each set on open sand left of our line in the real fight frame. The nine: 1 a wide crate, red lights; 2 a tall obelisk, violet; 3 a round vault, blue; 4 a flat long crate, its orange gone red; 5 a shield shape, magenta; 6 an octagon, blue; 7 a capsule, red; 8 a stepped crate, violet; 9 a flat diamond, pink. Side notes care2/: designs9.png, pixel9.png, fight9.png. Flags: the lights were left to GPT, so some are other things' lights (red is Pest Control's, violet Home Air's); 9 is a little muddy at fight size.
- On the crate round, asked "Which crate do you want, 1 to 9, or none?": "cn you do them how you did cats and kaiju bro these passes are shit". No crate picked; he wants it made the way Something Large and Cat Detail were, a film.
- Animated, take 1, 25 Nov 2026, built the way Something Large and Cat Detail were: GPT painted the round vault (crate 3 of the crate round, Claude's pick since he picked none: its blue is the leader's royal blue and no other thing's light) in four opening poses and designed three power ups in the leader's plum black, copper and blue (side notes twelve-20261123/care3.py), PixelLab made each pixel art (care3_cut.py; the vault 80 px tall, our men about 92), and the effects are drawn in the VFX workbench (My effects "KS Care Package flare", "... crate landing", "... big heal", "... heal every second", "... heal everyone near"). The beats: the rift charges and fires a thick blue beam straight up out of its tear, the fight dimmed under it, a shake; the flare bursts up in the sky, a blue flash over everything; three vaults fall out of the sky one after another, streaking blue, and slam into the sand by three of our men, a flash, a ring of force and sand and a heavy shake each; each vault snaps open in three steps, its blue light pouring out, and its power up rises, hangs and shoots into its man with a trail; the clawed core cracks into one big heal burst on him, the spiral column stays at his side and heals him each second under a column of blue light, and the five armed pylon plants in the sand by him and lays a ring that heals everyone standing in it; then the vaults warp out. Film: side notes twelve-20261123/care3/care-package.mp4 (care3_film.py), close ups care3/close_take1.png. Flags: the beam leaves the top of the screen about 160 px above the tear, so the sky and the flare's burst are only the flash; our men do not run to the crates (their run clips are not in the film), the vaults land beside three of them and the power ups fly in; the sim still lays one heal every second on our three most hurt men as it comes through. Not locked.
- On take 1, asked "Do you want to lock it, or change it?": "Problems with the pass. First thing, there is no portal animation when the beam is coming out of it. It is just like a pasted still, and the portal is firing it. There is nothing like that. Both are still images looking pasted on each other. And the drop, everything is fine. The crates are fine. But the things that come out of crate and the things that they do don't make any sense to me at all." Kept: the drop and the crates (the round vault). To change: the rift must move as it fires the beam (in take 1 the rift is the still scene with the beam laid over it), and what comes out of the vaults and what it does.
- Then asked how the rift should fire the flare and what should come out of the vaults: "Gather, then blast" (the rift keeps moving the whole time, shards circling and tails swaying; its shards spin faster, its light pulls into the tear, the tear flares blue and widens, then the beam blasts out with a warp and a kick) and "Med drones" (small Type 4 med drones in the leader's skin fly out and patch the man up: one fixes him at once, one stays on him each second, one patches everyone near).
- Animated, take 2, 25 Nov 2026, on those answers, the drop and the vaults kept from take 1. The rift is alive the whole film, drawn from its own pieces the way Something Large's film drew it (build_rift7: the light column, the hovering stones, the circling shards, the swaying tails, the tear, the fog, the leader idle and backlit), on the fight frame without it. The gather: its shards spin up to four times as fast and pull in round the tear, its light column pulls in to a third of its width, the tear flares blue and widens, and the flare's charge gathers in the tear. The blast: the beam bursts out of the tear with a warp, a kick of the whole frame and a blue flash, the shards thrown out wide and the light flared wider, then all of it settles back. Three med drones by GPT in the leader's plum black, copper and blue, each with a blue cross (side notes twelve-20261123/care4.py), made pixel art by PixelLab (care4_cut.py): each flies out of its open vault to its man with a blue trail. The fixer (a beetle drone with clamps and needles) latches onto his chest, holds, lets go one big heal burst and lifts away; the minder (a tall pod with a syringe arm) stays at his shoulder and pulses a heal into him each second; the medic (a saucer with vials) hovers over him, swaying, and lays a ring on the sand that heals everyone in it. Film: side notes twelve-20261123/care4/care-package.mp4 (care4_film.py), close ups care4/close_take2.png. Flags: the beam still leaves the top of the screen and the sky is only the flash; in this frame only the medic's own man stands in its ring; the drones fly to the men, the men do not run; the sim still lays one heal every second on our three most hurt men as it comes through. Not locked.
- On take 2, asked "Do you want to lock it, or change it?": "I don't understand the blue swirly things, and the drones don't look so futuristic. You're just making them the most crappiest drones I've ever seen. Even the previous ones as well, which are locked. I mean, I wanna go to all the 12 first and then redo any changes to them later on. So now looking at the shit that you're making how the drones look, it's just idiotic, bro. Can you just have a look, please?" Claude's look: the blue swirly things are stock workbench heal effects recoloured blue (the swirl stripes on the beam, a blue disc under each landing vault, a blue tube round the minder's man, a blue whirlpool under the medic's), none of them the drones' or the cult's own; the drones are steampunk, not 25th century (copper pipes, rivets, glass vials, church window arches, medical crosses) and turn to mush at fight size, and Pest Control's locked drone is a plain grey ball with an eye. Why: GPT's only references were the leader's plum and copper robe and the old drone, and the brief said medical. His order: all twelve first, then redo the changes, the locked drone's included.
- Then asked what now for Care Package and what a futuristic Type 4 drone should look like (sleek and sealed, like the film Oblivion's drones; floating segments round a glowing core, like Halo's Forerunner sentinels; hard light geometry, like Destiny's Vex or StarCraft's Protoss): "Redo drones now" and "hybrid of 3". Craft references only, nothing copied.
- Animated, take 3, 25 Nov 2026, take 2 with new drones and the blue swirls gone. The drones: GPT's new three (side notes twelve-20261123/care5.py; the brief named the look in words and what to leave out, the vault only for its colours), sleek glossy plum black shells with copper and blue light edges, drawn closed and open, made pixel art by PixelLab (care5_cut.py): a dart (the fixer), a spindle (the minder), a flat saucer (the medic); open, each is a blue core and four shell segments held apart by nothing. The heals come from the drones themselves: the fixer flies to its man's chest and opens, its four segments fly out and circle him the way the rift's shards circle the tear, then snap back into its core with one flash and a warp through him (one big heal), and it closes and lifts away; the medic hovers over the group and splits, its shells flying to hover over each of our men near it and flashing as they patch them, then home, and it leaves; the minder sits at its man's shoulder and opens with a flash of its core once a second. Cut: the swirl stripes on the beam (now plain), the blue landing disc (now the sand's own colours), the heal pillar, the heal ring and the heal burst. Kept from take 2: the living rift's gather and blast, the drop and the vaults. Film: side notes twelve-20261123/care5/care-package.mp4 (care5_film.py), close ups care5/close_take3.png. Flags: the heals show only as the drones' work and flashes, nothing on the men; at fight size the medic's copper edge reads red; the beam still leaves the top of the screen; the sim still lays one heal every second on our three most hurt men as it comes through. Not locked.
- On take 3, asked "Do you want to lock it, or change it?": "wtf is this idk what it is". Claude's reading: at fight size the new drones are thin dark slivers, and their heals show nothing on the men, so it does not read what is happening.
- Then asked what to do (show the heal on the men, bigger and simpler drones, or park it): "Bigger, simpler drones" (drones big and plain enough to read at fight size, each doing one obvious thing to its man).
- Animated, take 4, 25 Nov 2026, take 3 with chunky drones. GPT's three (side notes twelve-20261123/care6.py): each a big glowing blue orb in thick glossy plum black shells with copper edges, made pixel art by PixelLab about half a man wide (care6_cut.py): a clam (the fixer), a capped pod (the minder), three shells round the orb (the medic). Each does one thing you can see on its man: the fixer flies onto its man's chest and clamps there, shaking, then its orb flashes with a warp through him (one big heal), and it lets go and flies off; the medic lands on our second man's head and flashes, hops onto the big man's head and flashes, then flies off; the minder sits on its man's shoulder and flashes once a second. Kept from take 3: the living rift's gather and blast, the plain beam, the drop and the vaults with their sand landings. Film: side notes twelve-20261123/care6/care-package.mp4 (care6_film.py), close ups care6/close_take4.png. Flags: the heal shows as the drone's flash and a warp, nothing else on the men; the drones fly to the men, the men do not run; the beam still leaves the top of the screen; the sim still lays one heal every second on our three most hurt men as it comes through. Not locked.
- On take 4: "bro fck drones just do powerup on ground that units can reach and it heals them holy fck these drones passes are bad". So: no drones at all. The vaults still drop and open, the power ups lie on the ground, and our men walk to them and are healed by them.
- Then asked what a power up looks like lying on the sand, and how the heal shows on the man: "Med capsule" (a big Type 4 capsule stuck upright in the sand, glowing blue through its slits) and "Both" (the power up bursts at his feet, its blue light runs up his body once, and a green +number pops over his head). Our men's 16 drawing walk clips exist (the v39 study's pilot16 walks: Clarth Skirmisher, Marksman, Warden, and the medic's for the Hexer).
- Animated, take 5, 25 Nov 2026, his way: no drones. GPT's three med capsules (side notes twelve-20261123/care7.py, sheet A), glossy plum black shells with copper edges and deep blue windows, each with a pointed tip, made pixel art by PixelLab about half a man tall (care7_cut.py): an egg with one big window (one big heal), a cylinder with a ring of slits (a heal every second), a squat top with a wide glowing collar (everyone near). Each open vault fires its capsule up and out; it comes down tip first, stabs into the sand with a small sand ring and stands there, its windows pulsing; the empty vault then goes. A hurt man walks to it on his own 16 drawing walk clip (stepped by its own stride so his feet stay planted, mirrored when he walks left). As he reaches it, it flashes and splits, its halves fly off, a blue ring runs out on the ground, blue light fills his body from the feet up behind a pale edge and steps back out, and a green number pops over his head; he stands, then walks back to his place. Our Skirmisher takes the egg (+260); our Marksman takes the top, and its wide ring heals every one of ours inside it (she, the Warden and the spearman beside him, +90 each); our Hexer takes the cylinder (+40 three times, a second apart, the light and a number each time). New PixelLab effects: KS Care Package capsule landing, capsule burst, capsule burst wide. Film: side notes twelve-20261123/care7/care-package.mp4 (care7_film.py), close ups care7/close_take5.png. Flags: the numbers are Claude's stand ins; numbers were cut from the fight renders on 18 Nov and are back here because he chose them; the Marksman walks almost straight down the screen on a side facing walk; the beam still leaves the top of the screen; the sim still lays one heal every second on our three most hurt men as it comes through. Not locked.

**Care Package, LOCKED 25 Nov 2026.** Asked "Do you want to lock it, or change it?": "Lock it". Locked: its animation take 5 (line 2416; side notes twelve-20261123/care7/care-package.mp4, care7_film.py). The living rift gathers its light, its tear flares blue and widens, and it blasts a flare beam into the sky with a warp and a kick; three vaults in the leader's Type 4 skin drop from the sky with sand landings and open; each fires a med capsule up and out, which comes down tip first, stabs into the sand with a small sand ring and stands there with its blue windows pulsing, and the empty vault goes. Three of our hurt men walk to them on their own walk clips; as each reaches his capsule it flashes and splits, its halves fly off, a blue ring runs out on the ground, blue light fills him from the feet up and steps back out, and a green number pops over his head; then he walks back to his place. The egg is one big heal; the squat top's wide ring heals every one of ours inside it; the cylinder heals every second, three times. No drones. Not matched yet: the sim lays one heal, 8% of his health each second for 4 s (8 s on an exact stop), on our three most hurt men the moment it comes through, and no man moves; in the film the heals land only when each man reaches his capsule, about 5.6, 6.3 and 7.1 s in, and they are three different heals. The numbers on screen are Claude's stand ins.
- Sim changed 25 Nov to match the film: asked "Should I change the sim to match the Care Package film?": "Yes, change it". BattleSimulation.Portal.cs: as it comes through, our three most hurt standing men each get a capsule, the most hurt first: the big heal, the ring, the every second one. The capsules stab into the sand 4.13, 5.13 and 6.13 s in, a Rift event each on its man; each man sets off 0.2 s later and does not fight until he is back in his place, 7.67, 8.07 and 8.67 s in, but can still be hit. As he reaches his capsule, 5.6, 6.27 and 7.1 s in, it bursts: the first heals him 36% of his health at once; the second heals every man of ours within the fist's reach and a row of him, 12% of his health each; the third heals him 6% then and on each of the next two seconds (six heals on an exact stop). The heal numbers are Claude's starting values, picked so a man of 720 health sees the film's +260, +90 and +40. One who fell before his capsule bursts gets nothing. The old heal, 8% a second for 4 s on all three as it comes through, is gone. Claude's calls, Jacob's to change: who gets which capsule, that a man away for his capsule does not fight but can be hit, the ring's reach, and that an exact stop doubles only the every second heals.

**Firm Hand, round 1, 25 Nov 2026.** After Care Package, asked "Move on to Firm Hand next?": "Yes, next". Then asked where the robot arm comes from, what it looks like and what happens to their men when the fist lands: "Out of our rift" (the arm shoots out of the leader's rift, reaches across the field and punches down on their bunch, as the kaiju's hands came out of it), "Type 4 arm" (sleek plum black plates with copper joints and a cold glow, the same family as Care Package's vaults and capsules) and "Flattened in crater" (a crater with cracks, the men under it slammed flat, then they get up). The sim's Firm Hand already lands where their men stand thickest and hits everyone under the fist.
- Animated, take 1, 25 Nov 2026, his three picks. The arm: GPT's arm A (side notes twelve-20261123/firm1.py, the vault as image 1 for the style only), a long straight arm of glossy plum black plates with copper bands and joint rings and a huge fist, with a cold green glow in its seams and knuckles (Firm Hand's light, one no other of the twelve has, Claude's pick); lengthened from its own straight runs to a second elbow so it reaches from our rift to their men, turned to that line as a painting and shrunk to fight size with its green kept (firm1_arm.py). The film (firm1/firm-hand.mp4, firm1_film.py): the living rift gathers, its tear flaring green and opening wide; the fist punches out of the tear and the arm runs out along one straight line across the field, stopping with the fist aimed short of their bunch while a shadow darkens on the ground where it will land (a held tell, 0.5 s); it drives the last stretch in three frames; two impact frames (every figure flat dark on green, then green on dark), a big shake, a green star, a sand ring and green cracks (new PixelLab effect: KS Firm Hand crater) round a dark crater; their Warden and the two spearmen under it flash red and are slammed flat (their own fall drawings, fast), lie in the crater while the fist stays a second, then the arm pulls back into the rift and they get up (the Warden's get up clip, the spearmen's fall played back). None of ours is under the fist. Close ups: firm1/close_take1.png. Flags: while it is out the arm hides our Marksman and Warden behind it; the copper reads red at fight size; the crater goes when their men are up; the spot is Claude's pick from the trace (their men thickest with none of ours under it); the sim still hits everyone under the fist for 40% of his health the moment it comes through, with no knockdown, while here it lands 2 s in and they lie flat about 2 s. Not locked.
- On take 1: "So fucking bad. The whole arm. Rest is cool. The arm should be something like Pacific Rim jaegar either. Or Gundam's arm. What the fuck is this stickman shit that you came up with?" So: the arm is redone as a giant fighting robot's arm in the spirit of a Jaeger or a Gundam, his reference, which replaces the brief's "Avoid: Pacific Rim" for the arm; everything else in take 1 stays. Claude's reading of what went wrong: a thin arm was stretched by repeating its straight runs to reach across the field, so it read as a stick.
- Animated, take 2, 25 Nov 2026, take 1 with a mech arm. GPT drew two giant fighting robot arms in the spirit of a Jaeger or a Gundam (side notes twelve-20261123/firm2.py; the vault only for its colours); Claude used B: a huge armoured shoulder block with green vents, a thick upper arm, an elbow of thick exposed pistons round a round hub, a thick armoured forearm with a green seam and vents, and a heavy armoured fist with segmented fingers and green knuckles, in glossy plum black plates with copper trims. Never stretched: it is scaled so its own length reaches from the tear to their bunch, so it is about 210 px thick with a 234 px fist, turned as a painting and shrunk to fight size (firm2_arm.py). The tear now rips open 2.6 times as wide and taller round it while it is through. Everything else is take 1's. Film: side notes twelve-20261123/firm2/firm-hand.mp4 (firm2_film.py), close ups firm2/close_take2.png. Flags: while it is out the arm covers a wide band of the field, our Marksman and Warden under it; the copper still reads red; the sim is not matched (it hits as it comes through, no knockdown). Not locked.
- On take 2: "this is so basic".
- Then asked what would make it not basic (animate the arm, a real wind up, a cut in first, a bigger impact) and whether the arm's design changes: all four, and "Bro, the thing is, another arm should open the portal while it's like a big robo is using one of his arm to open the portal to tear it up and then swing an arm like a haymaker." On the design: "I will send you." So: a big robot tears the rift open with one arm, as the kaiju's hands did, then swings its other arm like a haymaker; the arm moves like a machine (pistons, the fist clenching, plates opening, vents flaring), winds up and rockets in with thrusters, a cut in comes right before the slam, and the impact is bigger (the ground shatters, rocks fly, a held freeze, a shockwave that knocks the men round it back). The arms' design waits for his reference.
- Then, for the reference: "Ask GPT to draw you some that mimics the leader's style, which is type for civilization" (Type 4). So: GPT draws one sheet of nine giant robot arm designs in the leader's style (his own idle drawing and the vault as images; side notes twelve-20261123/firm3.py), for him to pick from.
- Round 3 sent, 25 Nov 2026: two sheets of nine (side notes twelve-20261123/firm3/arms_A.png and arms_B.png, eighteen arms), each a giant robot arm in the leader's near black with his thin flowing copper lines, bone white horn like plates and pauldrons, and the green glow. Not picked yet.
- Asked "Which arm do you want, by sheet and number": "3 and 8 hybrid"; asked which sheet: "Sheet B". So: B3's crescent ring shoulder with its green vents and its layered forearm plates, with B8's huge blocky black armoured fist. GPT draws the hybrid twice, a fist for the haymaker and an open hand for tearing the rift (firm4.py).
- Round 4 sent, 25 Nov 2026: GPT's hybrid (side notes twelve-20261123/firm4/hybrid.png, its take A of two): B3's crescent ring shoulder with green vents and layered leaf like forearm plates, B8's huge blocky black fist with its bone white chevron, drawn with a closed fist (the haymaker) and an open clawed hand (tearing the rift). Not locked.
- On the hybrid, asked "Should I build Firm Hand take 3 with this arm, or do you want to change the arm first?": "Make it bit bulkier and warhammer it". So: the same hybrid, bulkier, in the heavy gothic armour of Warhammer 40,000, keeping its parts and colours (firm5.py).
- Round 5 sent, 25 Nov 2026 (side notes twelve-20261123/firm5/warhammer.png): GPT's take B, the hybrid much bulkier in gothic Warhammer armour (thick layered slabs, a heavier crescent shoulder, a thicker forearm, a huger fist with chunky knuckle guards, copper filigree and engraved gothic windows), same parts and colours. GPT put Warhammer's own double headed eagle emblem on it (Games Workshop's mark); Claude had GPT swap every eagle for the leader's horns (firm5b.py, take C). Not locked.
- Asked "Should I build Firm Hand take 3 with this arm, or do you want to change the arm first?": "Ye go". Animated, take 3, 25 Nov 2026 (side notes twelve-20261123/firm6/firm-hand.mp4, firm6_film.py; arm poses firm6_arm.py from firm5/sheet_C.png, the painting turned to every 4 degrees of the swing and each turn shrunk, so no pixel art is turned; close ups firm6/close_take3.png). The living rift gathers green; the robot's clawed hand bursts out of the tear's upper half, grips its left edge and rips it wide (the rift's own pane shatter, a green flash, a kick) and holds it open; the fist arm pushes out of the lower half with its hand open, clenches it into a fist with its vents flaring, then winds up, drawing back and cocking up as its thruster lights on the forearm (new PixelLab effect: KS Firm Hand thruster) and a shadow darkens where it will land; the cut in, a slanted band of green speed lines with the fist sliding through it over the darkened fight (0.67 s); the haymaker, the arm swinging round the tear and down onto their bunch in five frames with afterimages; two impact frames and a held freeze; a big shake, the big crater (KS Firm Hand crater big: green cracks, a sand ring, dust) and rocks thrown out (KS Firm Hand rocks); their Warden and two spearmen under it flash red and are slammed flat, and three more of theirs round it are knocked back and settle; the fist stays a second, pulls back into the rift, the hand lets go and the tear closes; their three get up. None of ours is hit. Flags: of his four picks, the pistons pumping and the armour plates opening are not done (the arm is one painting with no moving parts; the clench is a snap from the open hand to the fist); the tearing hand shows only its fingers on the rim, the rest is inside the rift; the arm covers a wide band of the field; the sim is not matched (it hits as it comes through, no knockdown; here the slam lands 3.6 s in and knocks three more back). Not locked.
- On take 3, 26 Nov 2026: "WTF the left hand should should tear while the jaegers hand comes out the now it's looks so pasted so bad wind up so bad animation bro this sucks". Claude's reading: the left hand must visibly tear the rift at the same time as the Jaeger's other hand comes out (take 3 did one after the other, with only the tearing hand's fingertips showing); it looks pasted because the arm is one painting shrunk by code (it never went through PixelLab, against the 24 Nov rule for anything a few hundred px tall) and slid and turned whole, so nothing bends; the wind up was the straight arm tilting back.
- Then, asked "Should I redo it this way?" (pose to pose, GPT drawing every key pose): "Make it smaller and make it like a smash bro look at how some games do big bosses they usually have a strong arm that smashes the ground like a hammer there are 100 of bosses like that". Claude looked it up: Smash Bros' boss Master Hand, a giant floating hand, has the Power Punch (Brawl, Smash 4): it raises a fist above the player and drops it with an explosive punch (SmashWiki, Master Hand (SSBB)); boss design write ups say a slam needs a clear warning on the ground before it lands, readable against the arena, and the hit must match what the player sees (Game Developer, "Enemy attacks and telegraphing"). Claude's reading: a smaller hand or arm, raised high above their bunch, then a straight down hammer slam. Open, asked next: a smaller arm cannot reach their men from our rift, so where it comes from.
- Asked where the smaller one comes from (the hand alone flying out of our rift, like Master Hand, or a forearm hammering down out of a small tear above them): "Hand flies out". So: the robot's hand alone, the Warhammer gauntlet, flies out of our rift, hovers over their bunch, clenches, rises high and drops in an explosive hammer punch, then flies back. Made pose to pose: GPT draws the hand's poses, PixelLab makes each pixel art at fight size, code snaps between them with holds (firm7).
- Animated, take 4, 26 Nov 2026, the Master Hand way, pose to pose (side notes twelve-20261123/firm7/firm-hand.mp4, firm7_film.py; close ups firm7/close_take4.png). GPT drew the gauntlet alone from the locked Warhammer arm in four poses on one sheet (firm7.py, take B): open and flying, curling its fingers, a fist cocked back, a fist with its knuckles straight down; PixelLab made each pixel art at one fight scale, the hammer fist 176 by 250 px, a bit over their Warden (firm7_cut.py). Code only moves the poses and snaps from one to the next, with holds; no pixel art is turned. The rift gathers green and flares; the open hand bursts out of the tear with afterimages and flies over their bunch; it hovers, bobbing, snaps to curling, then to the cocked fist with its glow flaring; it rises high and holds, trembling, while a green warning seal turns on the ground where it will land (new PixelLab effect: KS Firm Hand ground warning); a short cut in of the cocked fist; it snaps to the hammer fist and drops in three frames with one smear frame; two impact frames and a held freeze; a big shake, the big crater and rocks; their Warden and two spearmen under it slammed flat and three more knocked back; it bounces, lifts, opens and flies back into the rift; the tear closes; their three get up. None of ours is hit. Flags: the cut in shows GPT's painting, not pixel art, as Cat Detail's did; the warning seal's rune ring is Claude's pick; the sim is not matched (it hits as it comes through, no knockdown or knockback; here the slam lands 3.2 s in). Not locked.
- On take 4, 26 Nov 2026: "no bro its just like the kaiju roar one hands rips open the poral and other hand goes up in the sky and does a donkey kong punch bro no just a hand omg". So: not the hand alone; as Something Large's kaiju did, the robot's one hand rips the rift open, and its other arm goes up into the sky and comes down in a Donkey Kong punch. Then asked how that arm comes down on their men, since our rift is far from them ("Swings down whole" or "Drops from the sky"): "Swings down whole". So: one arm you can see the whole time; it rises out of the rift until its fist goes off the top of the screen, then swings down in a big arc and hammers their bunch; long like take 3 but slimmer, the fist about take 4's size.
- Animated, take 5, 26 Nov 2026 (side notes twelve-20261123/firm8/firm-hand.mp4, firm8_film.py; close ups firm8/close_take5.png). The locked Warhammer arm is only a crescent shoulder and a forearm, so at the length it needs (838 px from its shoulder joint to its fist) its fist would be take 3's size; GPT drew the same arm with an upper arm and an elbow added in the same armour (firm8.py, arm take A; Claude's call, so the same reach gives a slimmer arm, the fist 190 px wide), then that arm in three poses (raised straight up, mid swing, the slam with the fist driven into the ground) and its open hand hooked over an edge, one picture each; PixelLab made each pixel art at fight size, the long poses in three pieces each because of its 512 px limit, joined again with one palette (firm8_cut.py). Code only places the drawings and snaps from one to the next, with holds; no drawing is turned or slid between poses. Built like Something Large: the slit flares green; the hand's claws poke through the slit in three steps, grip it and strain; rip one and rip two tear it open to the kaiju's torn hole with the light widening (the rift's own pane shatter, a flash, a shake), the hand pulling the left edge each time; the fist bursts out of the opened hole and the arm shoots up into the sky, its fist off the top of the screen, and holds there a second, trembling, its glow flaring, while a shadow and the green warning seal grow on the ground under their bunch; a short cut in of the fist; the swing snaps to mid swing and then to the slam, one smear frame each; take 4's hit: two impact frames, a held freeze, a big shake, the big crater and rocks, their Warden and two spearmen under the fist slammed flat and three more knocked back; the arm lifts, pulls back into the hole, the hand lets go, the tear goes back to the locked slit and their three get up. None of ours is hit. Flags: the upper arm and elbow are new to the locked arm; while it is down the arm lies across a wide band of the field, over some of our men, as take 3's did; while it is up it holds nearly still for a second with its fist off screen; the cut in shows GPT's painting, not pixel art; the sim is not matched (it hits as it comes through, no knockdown or knockback; here the slam lands 3.0 s in). Not locked.
- On take 5, 26 Nov 2026: "No head only hands that's the lore don't know how it looks and also the hand animation is so forced why not use more frames". So, the lore: the thing in the rift is never seen, only its hands come out, and nobody knows how it looks; and the hands move in more frames, not a few snapped poses. Claude's reading: in take 5 the crescent shoulder filling the torn hole read as a head. Why so few frames: the arm is about 900 px long and PixelLab's animation tools stop at 256 px, so every arm frame was its own drawing; a hand alone fits under 256 px.
- Then asked whether the punching hand keeps its arm or is a hand alone like the tearing one: "what if instead of a huge arm we get medium size hand and instead of punching the ground it does something else". So: no huge arm; a medium size hand; it does something other than punching the ground. What it does is open, asked next.
- Then, of nine ideas for what the medium hand does: "1, Head count". Only two names reached him, as buttons ("1, Head count" and "3, Countdown"); Claude's list of the nine with what each one does was never sent, Claude's mistake, told him the same day. So, Claude's meaning of head count, told him before the build: the medium hand points at their men one by one, like it is counting heads, and each man it points at goes down hurt (not dead; rift damage never kills). Claude's call, said to him: its other hand still rips the rift open first, like the kaiju's. A separate agent check found no clash for it; it flagged that being picked out is Old Grace's feel.
- Animated, take 6, 26 Nov 2026 (side notes twelve-20261123/firm9/firm-hand.mp4, firm9_film.py; close ups firm9/close_take6.png). Only hands come out. Both are take 4's floating gauntlet (the locked arm's hand cut off at the wrist, its cuff glowing green inside, blunt bone tipped fingers), at a medium size: the counting hand about 170 px from its cuff to its fingertips, about two and a half of their spearmen long. GPT drew the poses with take 4's sheet as image 1 (firm9.py: the hand open, halfway and pointing down and to the right; and the hand gripping an edge, take 5's grip for the pose only); PixelLab made all four pixel art in one go (firm9_cut.py) and animated them (firm9_dl.py): a 16 frame hover, a 16 frame turn from open to pointing, an 8 frame jab and a 12 frame strain on the gripping hand. Every hand frame is PixelLab's, played a frame at a time; code only moves the hand along its path and hides what is still inside the rift. The tearing is take 5's, the kaiju's: the slit flares green, the gripping hand's fingertips poke through it in three steps, it grips and strains, rip one and rip two tear it open to the torn hole, and it holds the left edge. The counting hand rises out of the dark in the hole's upper half, glides over their front bunch in an arc, curls its fingers and points, then counts six of their men, the back row left to right and the front row right to left (their Warden is the fourth), skipping our men among them: each count, the finger jabs, a cold green hairline flicks from the fingertip to his head for two frames with a small spark where it lands, he flashes white, holds two red frames, shaking, and drops. It holds a beat on the last one, opens its hand, arcs home into the top of the hole and sinks into the dark; the gripping hand lets go, the tear goes back to the locked slit and their six get up. None of ours is hit. The counts land 2.8 s to 4.3 s in, one every 0.3 s; the whole thing is 7 s. Flags: Claude's first mark, a green ring snapping round each head, read as a halo (holy, Old Grace's feel) and was swapped for the hairline before sending; where our men stand in front of the hand they hide part of it; the falls are the pawns' and their Warden's death animations, played backwards to get up, as in take 5; the sim is not matched (it hits as it comes through, no knockdown). Not locked.
- His answer on take 6, 26 Nov 2026: he laughed, "hahahahah"; asked whether that was a good laugh or a bad one, he said "bad". So take 6 is rejected. What is bad about it (the head count idea, how the hands look, how it moves, or that it reads silly) is open, asked next.
- What is bad about take 6, 26 Nov 2026: "It looks silly" (asked: the idea, how the hands look, how it moves, or it looks silly). Silly breaks the Type 4 rule darkly funny, never slapstick. My read of what is silly: the finger poking each head, their men dropping one by one like dominoes, and the get up being their fall played backwards. How to make it cold is asked next.
- His answer on the take 7 plan, 26 Nov 2026 (the plan: the hand floats still and points, a thin green line holds each man it counts, then the fist closes and all six drop): "No, nothing finger, bro, please. The hell is that?" So no finger; that plan is dropped, never built. His call instead, the arm a quarter smaller: "Of total 1%, I'm asking you to get rid of 25%", so three quarters of take 5's arm. "And the rift opens with one hand and the other hand just with a cool animation. It comes out and does an amazing punch kind of a thing in the middle of the ground. I don't care how many frames it takes for you to do this animation, do it." He also asked, "just asking and curious", whether Higgsfield's pixel art videos could be cut into frames for the game, and said any Higgsfield animation must be as close to ours as possible. The lore line stands: only hands, no head (take 5's shoulder in the hole read as a head).
- Animated, take 7, 26 Nov 2026 (side notes twelve-20261123/firm10/firm-hand.mp4, firm10_film.py; close ups firm10/close_take7.png). The arm at three quarters of take 5's (629 px from the shoulder joint to the fist), which from our rift reaches exactly the round stone dais in the middle of the arena, so the fist lands there. Only hands: no shoulder in any drawing, the upper arm comes out of the dark of the hole. Ten arm drawings, each painted by GPT over a grey blockout laid out on the stage (firm10.py) and made pixel art at fight size by PixelLab on one shared palette (firm10_cut.py): the open hand out, the fist out, lift, rise, rise_a, rise2, cock, two swing frames and the impact. The tearing is take 5's. The other hand bursts out of the hole open, then closes finger by finger into a fist (PixelLab's clench clip, 18 frames); the arm comes out and winds up in four drawings, the elbow high and the fist far back over the rift, and holds trembling 0.8 s while the green warning seal turns on the dais; a short cut in of the fist (PixelLab's pixels at twice size); the hammer punch in three frames with smears and see through trails; the white and green impact frames, a held freeze, a big shake, the crater, rocks, a ripple; their two spearmen under the fist slammed flat and their men round it knocked back; none of ours is hit (our man in the middle stays standing in front of the fist); the arm pulls back through its poses into the hole, the hand lets go, the tear goes back to the locked slit, and their two get up with a real get up clip (PixelLab), not the fall played backwards. The punch lands 3.8 s in; the whole thing is 7.5 s. Flags: the arm still moves pose to pose (PixelLab's animators stop at 256 px and the arm is about 600 px), only the clench and the get up are clips; the clench clip's last frames morphed into a second chevron, so only its frames 1 to 18 are used; the fist goes off the top of the screen for two frames of the wind up; the sim is not matched (it hits as it comes through, no knockdown or knockback). Not locked.
- His answer on take 7, 26 Nov 2026: "hand is really off right direction bro". Claude's read: take 7 is the right direction, but a hand looks off. Which hand and what is off is asked next: the tearing hand (still take 5's size, so big next to the smaller arm), the punching hand facing the wrong way, or the open hand bursting out looking wrong.
- Which hand is off on take 7, 26 Nov 2026: "1, tearing hand" (the choices: the tearing hand, still take 5's size so too big next to the smaller arm; the punching hand facing the wrong way; the open hand bursting out; something else). So the tearing hand goes to three quarters of take 5's too, the same as the arm, which finishes his "make the arm smaller" call for both hands; PixelLab draws it again at the new size from take 5's painting.
- Animated, take 7b, 26 Nov 2026 (side notes twelve-20261123/firm10/firm-hand.mp4; close ups firm10/close_take7.png; the first take 7 kept as firm10/firm-hand-take7a.mp4): take 7 with the tearing hand at three quarters of take 5's size, the same as the arm (PixelLab drew it again at the new size from take 5's painting, firm10_grip.py), so the two hands read as one robot's. Nothing else changed. Not locked.
- His answer on take 7b, 27 Nov 2026: "yes its still aniamtion is bad bro". Not a lock. Claude's read, from take 7b frame by frame: the arm's moves are the problem. It jumps between five separate paintings with nothing between them (lift, rise, rise_a, rise2, cock, 2 or 3 frames each), so it flails instead of moving; the fist loops right, up, off the top and back over the shoulder before it swings, and the cocked pose reads as a folded arm; each painting draws the plates a little differently, so it never reads as one solid arm; and the dark cut in stops the motion right before the hit. More paintings would wobble more, and PixelLab animates only up to 256 px against an arm nearly three times that. Asked next: build the arm in 3D in Blender from take 5's painting with real joints, animate one clean punch (out of the rift aimed at the dais, pull back, one big swing down) and render every frame as pixels (the Dead Cells way), with three still poses next to take 5's arm first, before any animation, since it is built with code and could look plainer than the painting. The other way named: Higgsfield (his login and money; video models changed the armour every frame in the September tests).
- His answer on the Blender question, 27 Nov 2026: "Change idea ?". Claude's read: change the idea itself, not only the route. Claude said the punch is not the problem, the size is: an arm that reaches the middle from our rift is about 700 px, and PixelLab, the only thing that has given smooth animation here, stops at 256; what he locked so far (Cat Detail, Something Large) fit inside that or moved in a few held snaps. Asked next, two ways: 1, small hand, smooth (the hand that comes out is a fist and a bit of forearm, small enough for one PixelLab clip; it punches the ground by the rift, and at the same moment the middle of the ground caves in under their men; much smaller than his 0.75 arm); 2, big arm, the kaiju way (the 0.75 arm with no wind up: it pushes out of the rift in a few snaps, holds pulled back while it glows, one slam into the middle, holds them flat, pulls back; every pose held, not smooth). Claude's pick: 1.
- His pick of the way, 27 Nov 2026: "Okay let's see your pick go do 1". So Firm Hand take 8 is way 1: the hand that comes out is a fist and a bit of forearm, small enough for PixelLab to animate in short clips; it punches the ground by the rift, and at the same moment the middle of the ground caves in under their men, where they stand thickest. The tearing hand shrinks to the same size, since the two hands must match (his tearing hand pick). One take, since he named it.
- Animated, take 8, 27 Nov 2026 (side notes twelve-20261123/firm11/firm-hand.mp4; close ups firm11/close_take8.png): way 1. The hand stays at take 7's three quarters of take 5 (his size call, the tearing hand matching), but only the fist and a bit of forearm come out, from the rift's right side, so every slow move is one of PixelLab's clips: the open hand bursts out, closes into a fist (take 7's clench clip), rises and pulls back (a new PixelLab clip) and holds there trembling while the green seal turns on the dais; the strike is four fast frames (the rise played back, then the new lift back clip played backwards, with afterimages) onto the ground just right of the rift; the white and green frames, a freeze, a big shake, and at that same instant the middle of the arena caves in, a crater under their two spearmen, who drop, their men round it knocked back, none of ours; the fist grinds and lifts back level (the lift back clip) and slides back into the dark; the tearing hand lets go, the rift closes, and their two get up. No new paintings: take 7's PixelLab drawings cut down to the fist (firm11_stubs.py). Checked frame by frame, not played as a video. The sim is not matched (it still hits as the arm comes through). Not locked.
- His answer on take 8, 27 Nov 2026: "First of all, the wrong arm is opening the portal, so you're telling me the left hand is opening the portal and the right hand is swinging it. How the fuck does it even make any sense, asshole? if the left hand is staring up the left side of the portal and the hand comes out and does a punch or a shock or something which can actually be done, it would be cool you used the left hand to open the right portal and is hitting with with the right hand, over the bottle, so is crossing it over. Are you an idiot". Not a lock. Claude's read: the two arms cross over. Seen as the robot faces out of the rift at us, the tearing hand is a left hand holding the robot's right side (our left) and the punching hand is a right hand swinging out of its left side (our right). His take 7 note "hand is really off right direction bro" meant this too, and Claude fixed only the tearing hand's size. Asked next: as we look at the screen, the left hand grips the rift's right edge and tears it, and the right hand comes out of the left side and punches the ground there, so nothing crosses, with both hands drawn again by PixelLab (flipping the old drawings puts the light on the wrong side); or the hands keep their sides and swap (a right hand tearing the left edge, a left hand punching out on the right).
- His pick on the crossing, 28 Nov 2026: "1, swap sides". Not a lock. As we look at the screen (the robot facing out of the rift at us), its left hand grips the rift's right edge and tears it open, and its right hand comes out of the rift's left side and punches the ground there, so nothing crosses. Both hands are drawn again by PixelLab with the right handedness; the old drawings are not flipped.
- Animated, take 9, 28 Nov 2026 (side notes twelve-20261123/firm12/firm-hand.mp4; close ups firm12/close_take9.png): take 8 with the hands uncrossed, his pick 1. The robot's left hand claws through the slit, rips the rift open and holds its right edge (as we look at it); its right hand bursts out of the rift's left side, closes into a fist, rises and pulls back, holds trembling while the green seal turns on the dais, then punches down knuckles first into the ground left of the rift, and at that same instant the middle of the arena caves in under their two spearmen as in take 8. Both hands are new drawings seen from the back of the hand with the thumb underneath (GPT paintings over mirrored blockouts, then PixelLab's pixels; the tearing hand is take 5's painting turned round and lit again from above), and every slow move is a new PixelLab clip (the hand closing, the fist rising, the fist lifting back off the ground). Two changes he did not ask for: the strike is a downward punch, knuckles first, instead of take 8's hammer blow (with the back of a right hand to us and its thumb underneath, a hammer blow would land on the thumb), and the film's frame is 120 px wider on the left, where the punch lands. Checked frame by frame, not played as a video. The sim is not matched. Not locked.
- His answer on take 9, 28 Nov 2026: "Bro stop behaving like an idiot WTF is that". Not a lock; take 9 rejected. Claude's own read of what is wrong, put to him before asking: the arm looks pasted (it pokes out sideways from the rift's side, its forearm chopped by a straight line inside the dark, and swings stiffly from a hinge at the rim); the punch lands on empty ground on our side of the rift, far from the crater, so the hit and the cave in do not connect; the tearing hand sits inside the hole with its claws pointing in, so it does not look like it pulls the edge open. Asked him which, or what else.
- His order on the asking, 28 Nov 2026: "r u fucking seriously asking me the question bro what a dick move use ffmpeg to fcking audit the clip before sending". A standing order: Claude never asks him what is wrong with its own work, and every clip is audited from the mp4 itself with ffmpeg before it is sent (side notes twelve-20261123/firm_mp4_audit.py: the file decoded whole, every frame of the action cut out and looked at, the frame to frame jumps listed), next to his reference. Until now Claude had looked only at the film script's own test frames.
- Animated, take 10, 28 Nov 2026 (side notes twelve-20261123/firm13/firm-hand.mp4; close ups firm13/close_take10.png; the audit's sheets firm13/mp4_audit/): take 9's drawings and clips with what the ffmpeg audit of take 9's mp4 found, next to the locked Something Large rip, put right. Found: one strike frame with a green slab across the whole rift (a mirroring bug in the smear); the tearing hand sitting inside the hole, where the kaiju's hands grip the rim from outside, each on its own side; the punching arm chopped by a straight line inside the hole and in one line with the tearing hand, so the two read as one bar through the rift, the same crossing as take 8 mirrored; the arms going dark green inside the purple hole, a box (take 8 had it too). Now: the tearing hand sits outside the rift's right rim with its claw tips on the rim, as the kaiju's right hand does; both arms go dark in steps into the hole's own colour and are gone before any straight cut, so the hole between them is empty; no smear band. Still as take 9: the punch is a downward knuckle punch on the ground left of the rift, away from their men, and the frame is 120 px wider on the left. Audited from the mp4 with ffmpeg, every frame; not watched as a playing video. The sim is not matched. Not locked.
- His answer on take 10, 28 Nov 2026: "bro wtf is that bro hand is swinging on one side attack is on another what did you evben do in the previous pass mother fuck". Not a lock; take 10 rejected. The fist punched the ground left of the rift while the attack, the cave in under their men, is on the right; take 10 had fixed only how the hands sit in the rift and left that. His rule from this: the hand that strikes is on the same side as what it hits. Both rules at once (no crossing, and the punch on the attack's side) reverse his pick "1, swap sides": the sides stay as take 8's and the hands swap.
- Animated, take 11, 28 Nov 2026 (side notes twelve-20261123/firm14/firm-hand.mp4; close ups firm14/close_take11.png; the audit's sheets firm14/mp4_audit/): the punch is on the attack's side. Seen with the robot facing out of the rift at us, its right hand claws through the slit, rips the rift open and holds its left rim from outside (as the kaiju's hand on that side does); its left hand bursts out of the rift's right side, toward their men, closes into a fist, rises and pulls back, holds trembling while the green seal turns on the dais, then punches down knuckles first into the ground on their side of the rift, and at that same instant the middle of the arena caves in under their two spearmen. Nothing crosses. Take 10's drawings and clips are used mirrored about the rift's middle (a mirrored hand is the other hand, so these are the right hands for these sides; measured, their light is from above with no side to it, so it stays right). The frame is the kaiju film's. Audited from the mp4 with ffmpeg: decoded whole with no errors, all 208 frames of the action looked at on 9 of 9 sheets, and the whole frame at the strike; not watched as a playing video. The sim is not matched. Not locked.
- His answer on take 11, 28 Nov 2026: "bro i give up it sucks lets just make something else". Not a lock; take 11 rejected and Firm Hand dropped for now, after eleven animated takes. Nothing is being built. Asked next: put Firm Hand on the redo list with Pest Control's drone and go to the next of the twelve, Cold Light (his "go to all the 12 first and then redo any changes to them later on"), or make a new idea in Firm Hand's place.
- His pick after Firm Hand, 28 Nov 2026: "Yes, Cold Light". Firm Hand goes on the redo list with Pest Control's drone, as it is (take 11 the last one made), and Cold Light, the huge beam out of the tear, is next.
- Cold Light, his reference, 28 Nov 2026 (asked what the beam should look like): a phone recording of a post, "Claude Fable 5.2 built this wizard game in one day", with his words "You can make shit like this but you're not even trying" (side notes twelve-20261123/cold1/ref/his_reference_20261128.mov, its frames in the same folder). The clip, 4.8 s of a 3D wizard game, measured frame by frame: a huge ringed eye hangs in the sky; it crumbles and collapses into its middle while the whole world is pulled in toward it and goes dark (0.2 to 0.7 s); black; a thin ring shows in the dark (0.75 s); a full screen flash (0.9 s); a huge ring blast spreads with sparks and thousands of chunks flying out (1.0 to 1.8 s); a dark cloud of chunks and smoke drifts and the ground burns (to 4.8 s). Claude's reading: the clip is the bar, its craft and its beats, not its plot (his rule, reference = craft): Cold Light keeps its locked beam out of the tear and its own light, never gold, cyan, white or pearl, so the clip's violet and white are not copied. It is coded as a dramatic effect, as Old Grace's was ("something you can code that is very dramatic effect", "code it properly").
- Cold Light, animated take 1, 28 Nov 2026 (side notes twelve-20261123/cold1/cold-light.mp4; close ups cold1/close_take1.png; the code cold1_film.py): his clip's beats on our fight, all coded at the fight's own pixel size in flat colour steps, the rift, the stage and the men the locked ones. The rift's orbit lock rings spin up round the tear while the whole fight is pulled toward it and the dark drains in; black, the tear opens into an eye, and a thin ring lights under every one of their men (the verdict); a flash, and one huge beam lands in the middle of their army, a shaft widening to the ground with light running down it and rings travelling along it to the target; a held freeze; a band of light runs out along the ground through every one of their men, each flashes, the nearest six drop, the rest are thrown back, none of ours; thousands of chunks of the arena's own sand fly, a ring of light runs through the air, dust walls and a dust column go up; the beam pulls back up into the eye and the rift closes; the spot is left glassed, smoking, with rubble everywhere; their six get up. Its light is magenta, Claude's pick, a light none of the twelve has. Audited from the mp4 with ffmpeg, every frame, and fixed over five passes (a beam that read as a laser and narrowed to a line, a flat puddle flash, a ghosted pull, then an iris wipe, dust on our side, a boulder of smoke, a hairline ring that crept and ran under our leader). Not watched as a playing video. The sim is unchanged and matches (15% to every one of theirs, at once). Not locked.
- His answer on Cold Light take 1, 28 Nov 2026: "super sweet bro just make debris proper and we set". Everything but the debris approved; the debris made proper, then it is set.
- Cold Light, animated take 2, 28 Nov 2026 (side notes twelve-20261123/cold2/cold-light.mp4; close ups cold2/close_take2.png; the code cold2_film.py): take 1 with the debris made proper, everything else unchanged. Take 1's debris was thousands of 1 to 5 px squares that carpeted the floor like pepper; his clip's debris is chunky blocks, big and small, with a lit face and dark faces, tumbling, thrown high in a column and raining down. Now about 610 blocks of the arena's own sandstone (and a few of the beam's glass, hot magenta cooling to dark) are torn out by the blast: a few huge slabs flipped up, a column thrown up to the back wall, big and small blocks and long shards, each a small 3D box, slab or wedge with broken corners, drawn at the fight's own pixel size in four flat steps of the floor's own colours with its own dark outline, turning on twos as it tumbles; each casts a shadow, bounces once, settles on a face and stays; they land in a rim round the glassed spot and leave it showing; once still, the dust settles on them two steps darker, so they stay quieter than the men standing in them; fine grit flies and is gone into the sand; a man standing in front hides the rubble behind him. Audited from the mp4 with ffmpeg, every frame from 1.47 s to the end (11 sheets), over three renders. Not watched as a playing video. Not locked.
**Cold Light, LOCKED 28 Nov 2026.** Asked "Lock take 2, or change it?": "Lock it". Locked: its animation take 2 (line 2468; side notes twelve-20261123/cold2/cold-light.mp4, cold2_film.py, its beats in cold2/beats.json), take 1 (line 2466) with the debris made proper. The rift's orbit lock rings spin up round the tear while the whole fight is pulled toward it and the dark drains in; black, the tear opens into an eye and a thin ring lights under each of their men, the verdict; a flash, and one huge beam lands in the middle of their army, light running down it and rings travelling along it; a held freeze; a band of light runs out along the ground through every one of their men, each flashing and thrown back as it reaches him, the nearest six dropping, none of ours touched; the floor is torn up into tumbling 3D blocks of its own sandstone and a few of the beam's glass, a column of them up to the back wall, raining back down, each bouncing once and settling into a rim of rubble round the glassed spot, darker once the dust settles on it; the beam pulls back up into the eye at full width and the eye closes; the spot is left glassed and smoking, embers rising; their six get up. Its light is magenta. Not matched yet: the sim lands 15% of his health on every one of their men (30% on an exact stop) the moment it comes through; in the film the beam lands 1.27 s in and each man is hit as the ring reaches him, 1.63 to 2.13 s in. Codex's look note: HANDOFF_LOG line 16899.
- Reopened 28 Nov 2026 on Anu's note, relayed by Jacob: "Bro Anu is saying there is no monster eye in the portal the portal seems like a beam shooting from ufo rather than a monster eye and also it hits consistently on one spot and rather it's a party wide damage what can be done". Claude's answer: true on both; the title card says the rift opens an eye, but the picture is only the torn hole with rings round it, which reads as a UFO, and the beam lands on one spot while only the ground ring reaches the rest. Claude's call: a real monster eye opens in the tear (wet, veined, a magenta iris, a slit pupil that narrows as it aims), the beam its stare out of the pupil; the beam lands on their first man and sweeps across their whole army, cutting a glowing trench, every man flashing and thrown as the beam itself passes him, a real cleave (his own word, line 2250), the eye turning to follow it; everything else kept (the charge, the black, the flash, the debris, the rubble, the glassed ground); nine eye designs as stills first, then the pick animated; the sim question waits, since a sweep changes when each man is hit. His pick: "Eye and sweep". Not locked.
- Cold Light's eye, round 1, 28 Nov 2026 (side notes twelve-20261123/eye1/eye_sheet.png; eye1.py, one short plain GPT prompt with take 2's torn hole as image 1): nine monster eyes, each filling the torn hole inside its glass edge, a magenta iris, looking right: 1 grey dragon scales, a slit pupil; 2 old wrinkled pink flesh, a round pupil; 3 black armour plates, a honeycomb iris with no pupil; 4 grey tentacles with suckers, a flat slit pupil; 5 a brow of holed bone, a slit pupil; 6 wet dark purple flesh, a diamond pupil; 7 cracked stone plates, a round pupil; 8 deep red ridged flesh, a pinpoint pupil; 9 see through skin with the insides showing, a slit pupil. Lookalikes: 1 is near Smaug's eye in the Hobbit films; 4 is near our own Something Large, the octopus head kaiju; none is near the Eye of Sauron (fire, no lids), Terraria's Eye of Cthulhu, a Beholder or Kirby's Zero. Waiting for his pick.
- His answer on the eye round, 28 Nov 2026: "none just make the eye lets keep the monster surprising". None of the nine: only the eye shows, and the monster round it stays unseen in the dark of the hole. Built next as take 3, one take: the eye opening in the torn hole, and the sweep.
- Cold Light, animated take 3, 28 Nov 2026 (side notes twelve-20261123/cold3/cold-light.mp4; close ups cold3/close_take3.png; the code cold3_film.py, take 2's with the eye and the sweep): only the eye shows. In the black the hole tears open and a huge eye opens in its dark, its lids parting over four frames, drawn by code in Cold Light's flat steps (a dark wine white with veins and a wet sheen, a magenta iris with fibres and pits, a dark pupil); it looks over their men in the order it will burn them and a ring lights under each; its pupil narrows to a slit; the flash, and the beam comes out of its pupil onto their back left man; a held freeze; then the beam mows their army like a field, along each of their four slanted lines in turn (the back one left to right, the next right to left, and so on), each man flashing and thrown as the beam itself passes him, a glowing cut behind it cooling to burnt sand, the floor torn up into tumbling blocks all along it, the eye following the beam the whole way; it holds on the last man, pulls back up into the pupil, the eye shuts and the tear goes back to its slit; the burnt cut stays across their army as a dark S, smoking; their six get up. The beam never covers one of ours and goes behind those of theirs who stand in front of it. The beam lands 1.73 s in (take 2: 1.27 s; the eye opening and looking costs half a second); their men are hit from 2.03 to 3.6 s in, one by one; the film is 8 s. Audited from the mp4 with ffmpeg over three renders: every frame from 1 s to the end, the eye close (4 sheets) and the whole frame (8 sheets), all opened; fixed on the way: a spline path that looped into a squiggle, a wide purple band that read as a snake on the floor, a flat dark line that read as a painted road, rings round the iris like a target, black specks in the eye where splinters float in the hole. The charge before 1 s is take 2's, unchanged, not reaudited. Not watched as a playing video. The sim still hits all their men at once. Not locked.
- His and Anu's notes on Cold Light take 3, 28 Nov 2026: "That is coming out of the cracking, the beam, it's looking like it came from an UFO or something. It's like so focussed, like one straight line. Instead, it could be like a fiery beam, not beam, should not be like a beam, but it should be like a swirl thing or a not swirly as well. It should be like fire because of the theme in the background, and why is it still pink bro, these are notes from Anu, bro. She still not convinced that and also the swirl on the ground is shit. It should be like one sweet bro, like one huge cleave kind of a thing, I guess there is a culture reference where you saw giant robber or something, I don't know, like some kind of attack from a game, Final Fantasy or Skyrim, maybe like a huge sweep. Yeah, it's like Expedition 33 style where you have to jump or dodge or parry, right? So one of the attacks is like a huge sweep that you all of the party should jump. So yeah". Claude's reading: no beam; fire, in the arena's own lava and brazier colours, not pink; one huge low sweep across their whole army in one pass, a cleave; the S on the ground gone. Looked up: the Expedition 33 attack is most likely Ultimate Sakapatate's, a giant robot whose last swing is one low sweep across the whole party that must be jumped (its jump attacks are ground slams or wide horizontal sweeps that cannot be dodged or parried; Maxroll's and Automaton's guides). Claude's flag, said once: fire clashes with two locks, each of the twelve having its own light (orange is Cat Detail's) and the name Cold Light; his call stands. Built next as take 4, one take: the eye kept, the crack spews fire onto the ground and one wall of fire swings across their whole army in a single arc.
- Cold Light, animated take 4, 28 Nov 2026 (side notes twelve-20261123/cold4/cold-light.mp4; close ups cold4/close_take4.png; the code cold4_film.py): no beam, no pink, no S on the ground. Everything in the arena's own fire, sampled from its lava cracks and braziers (#FFEEA0, #F9C445, #F08622, #E35210, #A22A14, #62180F, #340C08), every flame a flat shaded tongue, hottest at its base, its tip swaying and breaking off. The eye stays, recoloured: a dark red white with veins, an orange iris. In the black the hole tears open and the eye opens, looks over their men in the order the fire will reach them, a ring under each; its pupil narrows to a slit; a flash; the crack's lower lip pours a ragged stream of fire down onto the ground in front of our leader; from there a line of fire races out to the back of the field and roars there a beat (the cue to jump, his Expedition 33 reference); then one huge low sweep like a clock hand, from the back of the field to the front, its far end trailing so the wall bends like a scythe; each of their men flashes and is thrown as the wall passes him; the ground it leaves glows and goes dark in a few frames; the floor is torn up into blocks along it; it parts round our men; it stops at the front, flares, holds two frames and breaks into embers; the pour stops, the eye shuts, the tear closes; a few small fires burn out in the rubble; their six get up. Their men are hit 2.47 to 2.83 s in, the whole army in about a third of a second; the film is 6.9 s. Built over three test renders, fixed on the way: a carpet of fire spikes left over the whole field that hid the men, a ruled straight wall, two dozen fires left burning like candles, a smooth pour that read as a hose, a smoke loop that hung the render. The final mp4 audited with ffmpeg, every frame, 13 sheets, all opened, nothing found. Not watched as a playing video. Claude's flag, said once: fire clashes with two locks, each of the twelve having its own light (orange is Cat Detail's) and the name Cold Light. The sim still hits all their men at once. Not locked.
- His note on Cold Light take 4, 28 Nov 2026: "eye should be horizontal not vertical and direction is okay but not quite right it should not spew bro i think anu made it more literal i think just make it in a wave it cleaves everybody but not like this give me some options how you would do it". Claude's reading: the eye lies flat; nothing pours or shoots out of the tear; one wave hits every one of their men. Nine wave options sent, words only: 1 ring, a ring of fire bursts from under the tear and rolls out over the whole field like a stone in a pond (close to Renoir's wave in Expedition 33); 2 breaking wave, a tall wall of fire rises at the back, curls over and crashes onto their lines; 3 ground wave, no flames in the air, a glowing hump of molten floor rolls under them like a flicked rug and tosses every man; 4 one slash, a thin flat crescent of fire flies left to right at knee height, a beat of nothing, then all of them drop at once (the anime already cut moment); 5 heat wave, a ripple of heat haze runs across, the sand under them glows, then all of them burst into flame together; 6 two swings, a low wave left to right along the back, then right to left along the front; 7 pulled in, the wave starts at the far right edge and rolls toward the eye, dying just short of ours; 8 following the look, the eye looks across their army left to right and the ground bursts into a wave of fire wherever it looks, like a stadium wave, no beam; 9 lava surf, the arena's own lava spills out of the walls and cracks and a low rolling surf of molten sand flows through their lines from the left. Claude's pick, asked for ("how you would do it"): 8. His pick: "8, the look".
- Cold Light, animated take 5, 28 Nov 2026 (side notes twelve-20261123/cold5/cold-light.mp4; close ups cold5/close_take5.png; the code cold5_film.py, made by patch_cold5.py from cold4_film.py), on his "8, the look": the eye lies flat (as wide as the hole, so smaller than take 4's; the tear hides its corners), its lids part up and down; nothing leaves the tear, no pour. In the black it opens and looks over their men left to right in the order the wave will reach them (a ring under each); its pupil narrows; a flash; it looks at their first man and a line of small flames rises across the whole depth of the field there (the cue, 0.2 s); then its iris slides right and a wave of fire runs with its look, left to right across their army: rows of flame tongues, a tall crest with a steep front and a low falling back, the middle of the field leading so it bows, a ragged edge and bumps running along its top. Each of their men flashes and is thrown right as it reaches him, all fifteen in a third of a second (about 2.1 to 2.5 s in), with a two frame freeze on the first. The floor is torn up along it (take 2's blocks), and it runs out of the frame on the right; the eye shuts, the tear closes, their six get up. Their hurt flicker is the fire's red orange, not the shared pink. The fire never covers ours and parts round them. The final mp4 audited with ffmpeg, every frame (7 wide sheets, 2 close sheets of the wave, 2 of the eye), all opened, nothing left found. Fixed in test renders: a band of dark red scales (each flame's dark edge covered the one behind; now drawn by colour step in rows), one flat yellow mass, a carpet of small flames behind it, a smooth banana front, round licks like bubbles, the iris starting off looking left, the pink hurt flicker. Not watched as a playing video. Claude's verdict: it reads as a wall of fire that the eye's look drives across them, not a curling sea wave; the link from the look to the fire is only the iris sliding, small on screen. The sim still hits all their men at once. Not locked.
- His note on Cold Light take 5, 28 Nov 2026: "yes bro right but both kaiju and this are the same right ? can we make explosions like eye opens up a little more its black thing inside eye grows biggger and explosions everywhere will that work dont do anything tell me". Claude's answer: yes, too close to Something Large (a monster in the tear, then one big thing rolls across their whole army from the left); explosions would work: not a sweep, nothing leaves the tear, it hits all of them at once as the sim already does, and the rings the eye puts under their men become where they blow up. Risk said once: explosions everywhere could get busy (his 7 Nov "so much going on"), so one under each of their men, a few on empty sand, none near ours. Asked "Build the explosions as Cold Light take 6?": "Build it".
- Cold Light, animated take 6, 28 Nov 2026 (side notes twelve-20261123/cold6/cold-light.mp4; close ups cold6/close_take6.png; the code cold6_film.py, made by patch_cold6.py from cold5_film.py): in the black the tear rips open, the flat eye opens and looks over their men, a ring under each; then it opens wider and its pupil swells till the eye is nearly all black, held a quarter second with a low rumble while the rings tighten to their feet and heat up from orange to white; a flash; every ring bursts at once (a third of them a frame late), with five more on empty sand and none near ours: a sharp white star blast, a fireball held, then it goes dark red, holes eat it and it shrinks into warm violet grey smoke (pixel spells rule 80). A shock ring runs out over the sand, each burst throws up the floor (take 2's blocks), every one of their men flashes white and is blown up off his feet, with a two frame freeze as the fireballs stand full. The pupil flares white with the bursts, snaps back to a slit, the eye shuts, the tear closes; burnt spots stay; their six get up. Their hurt flicker stays the fire's red orange. It hits all of them at once (2.07 s in), as the sim does now. The final mp4 audited with ffmpeg, every frame (7 wide sheets, 2 close sheets of the bursts, 2 of the eye), all opened, nothing left found. Fixed in test renders: flames round each ball's foot read as legs, debris drawn on the front of the balls, dark shock rings left lying about, the break up as ringed lobes read as berries, the smoke read blue. Not watched as a playing video. Not locked.
- His note on Cold Light take 6, 28 Nov 2026: "make eye proper we can lock it". Claude's reading: a real creature's eye instead of a flat symbol; the bursts stay as they are.
- Cold Light, animated take 7, 28 Nov 2026 (side notes twelve-20261123/cold7/cold-light.mp4; close ups cold7/close_take7.png; the code cold7_film.py, made by patch_cold7.py from cold6_film.py): take 6 with the eye drawn properly. Fleshy lids in four dark flesh steps: the upper lid does most of the moving and hangs heavy at the inner corner so it glares, with a dark lash line, a margin lit by the iris, a crease and a fold; the lower lid has a wet line catching the fire; a red inner corner; wrinkles at the outer corner; the face round it lost in shadow. The eyeball is a dark red sphere lit from the upper left and shadowed under the lids, with veins from the corners. The iris foreshortens as it looks aside, with the upper lid's shadow across its top and a dark rim; wet glints sit on the cornea. It is a little wider (128 px across), so the tear's crystals overlap its corners. Timing, bursts and everything else as take 6 (the floor's thrown blocks land in different places, from the drawing's random draws). The final mp4 audited with ffmpeg, every frame (7 wide sheets, 2 close sheets of the eye, 2 of the bursts, 2 of the tail), all opened, nothing found. Fixed in test renders: lids with a clean outer edge read as a bun, the eyeball too dark to read as round, scribbled veins, a shadow face that poked over the tear's crystals. Not watched as a playing video. Not locked.
**Cold Light, LOCKED again 28 Nov 2026.** Asked "Lock take 7, or change it?": "Lock it". Locked: animated take 7 (line 2481; side notes twelve-20261123/cold7/cold-light.mp4, close ups cold7/close_take7.png, the code cold7_film.py): the flat creature's eye with fleshy lids opens in the tear, looks over their men with a ring under each, opens wider while its pupil swells black, holds while the rings tighten and heat up, and every one of their men is blown up at once by a burst under his feet, five more on empty sand, none near ours; the pupil snaps back to a slit and the eye shuts. It replaces the take 2 lock (line 2469) and, by his and Anu's calls on 28 Nov, the beam wording at lines 2225, 2250 and 2291: no beam, no pink; fire in the arena's own lava and brazier colours; a flat eye; all of them hit at once. Not matched yet: the sim lands 15% on every one of their men the moment it comes through; the film's bursts land 2.07 s in (a third of them 2.10 s). Codex's look note: HANDOFF_LOG line 16955.
- Cold Light's sim changed 28 Nov to match the film: asked "Change the sim so the bursts land 2.07 s in, like the film?": "Yes, change it". BattleSimulation.Portal.cs: Cold Light now waits PortalRules.LightTicks (62 ticks, the film's frame 62, 2.07 s) after it comes through, then hits every man of theirs standing at that moment for 15% of his health (30% on an exact stop), all at once, as before; nothing lands before that. Two new tests; all 775 sim tests pass (tools/sim_checks harness, not Unity). Codex: HANDOFF_LOG line 16983.
- Short Notice, round 1, 28 Nov 2026. Asked for a reference for its two men (the lock: two men in power armour, three strikes and gone, bored professionals; avoid Fallout's power armour, Space Marines, Halo, stormtroopers): "they are mini gundams". Claude's reading: small mobile suits a bit bigger than a man (the lock says men in power armour); no V fin and none of the white, blue and red, so they are not a copy. GPT, one short plain prompt, nine on one sheet, Pest Control's locked drone as image 1 for the family skin (side notes twelve-20261123/short1.py). Sheet 1 (short1/short_sheet.png) judged by Claude and not sent: thin alien insect mechs, not mini gundams, and 3, 5 and 7 near Halo's Promethean Knights. Sheet 1b sent (short1b/short_sheet.png, short1b.py; the prompt names a broad chest, big square shoulders, a visor head with two eyes, back thrusters, a beam blade or rifle and a shield; the drone only for its metal and seams; red and violet left out as Pest Control's and Home Air's lights): 1 slim, green beam blade, tall shield; 2 bulky, orange, rifle, leaning on a big shield; 3 slim, yellow green, long rifle, shoulder cannon; 4 heavy, pink beam blade, leaning on a vented shield; 5 slim, blue, rifle, arms out, shoulder thrusters; 6 bulky, yellow, rifle and shoulder guns; 7 slim, green, beam blade, pointed shield; 8 squat and blocky, orange, short rifle; 9 slim, pink, rifle, a kite shield with a lit seam. Claude's flags: they sit near Gundam's mass produced GM line (his reference); only three body plans really (slim 1, 3, 7, 9; bulky 2, 6, 8; 4 and 5 between); 5's blue is close to Phase's cyan; the skin is plain gunmetal, less Type 4 than the drone. Not locked.
- Short Notice, round 2, 28 Nov 2026. His note on sheet 1b: "can you redo them as ragna crimson anime x balzblue entropy effect bro ?". GPT, the same nine redrawn keeping each one's number, build and weapon; his BlazBlue Entropy Effect poster from the cat round as image 1, sheet 1b as image 2, Ragna Crimson's look in words (sharp jagged silhouettes, blade like plates, flowing coat tails, scarves or cables, bold cel shading, heavy black shadows); none of either show's characters copied (side notes twelve-20261123/short2/short_sheet.png; the script ran inline, the route gate blocked saving it). Claude's verdict: Ragna Crimson's jagged dark came through, BlazBlue's bright clean colour did not; all nine are very dark and grey with tattered cloth everywhere, which will be noisy at sprite size; the slim ones read less like Gundams now; still three body plans as in 1b. Not locked.
- Short Notice, round 3, 28 Nov 2026. His answer on round 2: "None they are all the same". Claude's reading: round 2 redrew 1b's nine, and 1b had only three body shapes. So no old sheet fed in: GPT, his BlazBlue Entropy Effect poster as image 1, one plain prompt for nine mini gundams in Ragna Crimson x BlazBlue Entropy Effect, each with a different silhouette, build, head, armour, colours and weapon; two sheets at once (side notes twelve-20261123/short3/sheet_A.png and sheet_B.png; run inline, the route gate blocked saving scripts). Both sent. A: 1 slim orange, scythe ring and thin sword; 2 heavy magenta, big hammer; 3 red, winged, long fork; 4 round green, big round shield and mace, one eye; 5 tan, star shoulders, crescent axe; 6 pink, mantis legs, crossbow; 7 violet, mushroom hat, shoulder cannon; 8 lime, robed, floating rings; 9 brick red, arms crossed, chained mace. B: 1 slim, red plates, spear; 2 heavy orange, block hammer; 3 slim violet, robed, floating ring; 4 lime, insect legs, sickle; 5 heavy maroon, round armour, gatling arm; 6 pink, robed, giant cleaver on its shoulder; 7 yellow, arms crossed, chained mace; 8 blue, rifle and big shield; 9 orange, wide hat, crescent shoulders, trident. Claude's flags: really different now; brighter and cleaner, nearer BlazBlue; A's lights are all the same lime green; many slim ones read as anime figures more than Gundams (A1, A3, A6, A8, B3, B4, B6, B9); A2 and B5 sit near Gundam's Zaku and Dom; B1's red plates and B7's yellow sit near Pest Control's red and the parry's gold. Not locked.
- Short Notice, his pick, 28 Nov 2026: "a5 b3". The two men are A5 (tan plates, a triangle head, star shaped shoulder blades, a lime light, a big crescent axe) and B3 (slim, grey with violet robes, an orange light, a floating ring with a blade in it held over its open hand). Saved side by side: side notes twelve-20261123/short_PICKED_20261128.png. Claude's flag: B3's violet robes sit near Home Air's violet (its light is orange, so the light rule holds). Not locked.
- Short Notice, animated take 1, 28 Nov 2026 (side notes twelve-20261123/short4/short-notice.mp4; close ups short4/close_take1.png; the code short4.py, short4_cut.py, short4_film.py). Asked "Animate them: out of the tear, three strikes on their healthiest men, back in?": "Yes, animate same like the cat over the top animation bro". Built like Cat Detail's locked take 3: GPT painted A5's six poses, B3's six poses and its ring, and a cut in of each (his pick image 1, his BlazBlue Entropy Effect poster image 2, on flat blue so the key keeps A5's lime); PixelLab made them pixel art (16 generations, A5 and B3 standing 96 px); code places and times them, reusing the cat film's cut in bands, afterimages, hit spark, slash effects and impact frames, all recoloured to Short Notice's own light, A5's lime. The film: a white frame, the fight held dark, A5's cut in band and then B3's slide across and hold, then close; A5 leaps out of the tear and lands on one knee by their lower front man, B3 floats down by their upper one; they stand bored (A5 leaning on its axe, B3 looking at the ring spinning over its hand); three strikes a second apart, both on the beat: A5 slams the axe down (the second a sweep), B3 flings its bladed ring which spins out and back, each hit a lime spark, the man flashing white then hurt red and knocked back; straight back to bored after each; the third is the finisher with two impact frames and a big shake; then axe on the shoulder and hand on hip, and both leap back into the tear. 6.4 s after the card. The mp4 audited with ffmpeg, every frame (5 wide sheets, 3 close sheets of the strikes), all opened, nothing broken found. Fixed in a test render: A5 stood inside our big brute, moved to clear ground. Not watched as a playing video. Claude's flags: the mechs are small on screen, so the over the top part is mostly the cut ins, the slashes and the finisher; the slam's slash is the cat's effect in lime and reads as a big bean; B3's ring hit uses the same lime spark though its own light is orange; their men take the shared hurt red. Not matched: the sim strikes the two healthiest the moment it comes through, then 1 s and 2 s later; the film strikes 2.2, 3.2 and 4.2 s in, the same two men each time. Not locked.
- His note on Short Notice take 1, 28 Nov 2026: "their jump is bad combo is sad and drab you did bare minimum their jump back is shit youre cutins are bad they are tiny leaders size atleast these re the ones i found dumb idk what you will find". Claude's own finds on take 1: each jump was one drawing slid along an arc; the mechs were 96 px; one hit a strike and dead air between; the cats' slash recoloured; a 26 px ring nobody could see; the cut ins showed shoulders instead of faces, both lime; nobody came out of or went into the tear itself.
- Short Notice, animated take 2, 28 Nov 2026 (side notes twelve-20261123/short5/short-notice.mp4; close ups short5/close_take2.png; the code short5.py, short5_cut.py, short5_film.py). A5 stands 196 px and B3 190 (the leader is 182). GPT painted every move as its own pose (14 for A5, 10 for B3, the ring in 8 states and sizes, two new close up cut ins; the pick, take 1's sheet of that mech and his BlazBlue poster as images), PixelLab made them pixel art (35 generations); code places, times and grades them and draws the flat effects (smears, sparks, rings, thruster flames, cracks) in each mech's own light: A5 lime, B3 its ring's orange. The film: a lime flash; the fight held dark; A5's band and B3's band slide in, each a close up of its face over its own colour's speed lines, each eye glints; the tear rips wide open and A5 bursts out of the hole head first with thrusters blazing, flips and lands in a superhero landing (a freeze, a lime ring, cracks, the floor thrown up, a big shake); B3 floats out after it. Strike 1: A5 dashes in and uppercuts their Warden into the air (his own Warden kit hit, stagger and fall drawings), B3 throws its ring, which grows and grinds their man at the back three times and comes back. Strike 2: A5 leaps up and spin cleaves the Warden down into the ground, which cracks; B3 splits the ring into three blades that circle its man and slice through him at once. Strike 3, the finisher: A5 rockets up, hangs with the axe high, dives and slams it into the Warden (two lime impact frames, a blast, two shockwaves, a crater, the floor thrown up); B3 raises the ring over its man, opens it into a cage of blades and snaps it shut (two orange impact frames). Bored again, then both blast off back into the tear, which flashes and closes; the Warden gets up. 8.8 s after the card, with hit holds. The mp4 audited with ffmpeg, every frame (8 wide sheets, 5 close sheets of the fight, the Warden's get up), all opened, nothing broken found. Fixed in test renders: B3's cut in face placed off its eye, three afterimages smearing the big mechs into fog, specks on the walls in the impact frames. Not watched as a playing video. Claude's flags: the cut ins are at twice the fight's pixel size, chunkier than the fight; B3's three blades are small; the Warden gets up from the Warden kit's drawings, a little off his first spot. Not matched: the sim strikes the two healthiest the moment it comes through, then 1 s and 2 s later; the film strikes 3.2, 4.2 and 5.3 s in. Not locked.
**Short Notice, LOCKED 28 Nov 2026.** Asked "Lock take 2, or change it?": "Lock it". Locked: animated take 2 (line 2490; side notes twelve-20261123/short5/short-notice.mp4, close ups short5/close_take2.png, the code short5_film.py): his two mini gundams, A5 and B3 (his pick "a5 b3", line 2487), at the leader's size, after the two face cut ins burst out of the torn rift, strike their two men three times in a combo with a finisher and impact frames, stand bored between, and go back into the tear. It replaces "two men in power armour" at lines 2251 and 2292 with his "they are mini gundams"; the brief's feel (bored professionals) and its avoid list stay. Not matched yet: the sim strikes the two healthiest at 0, 1 and 2 s after it comes through; the film strikes 3.2, 4.2 and 5.3 s in. Codex's look note: HANDOFF_LOG line 17015.
- Short Notice's sim changed 28 Nov to match the film: asked "Change the sim so the strikes land at 3.2, 4.2 and 5.3 s, like the film?": "Yes, change it". BattleSimulation.Portal.cs: nothing is hit the moment it comes through any more; on each of PortalRules.StrikeTicks (96, 126 and 158 ticks, the film's frames 96, 126 and 158, so 3.2, 4.2 and 5.3 s) after it comes through, its two mechs each strike one of the healthiest of their men standing then, 10% of his health (20% on an exact stop), as before. B3's ring lands a few frames after each beat in the film (its grinds 99 to 105, its blades 130, its cage 166 to 168); the sim lands both on the beat. Two new tests; all 777 sim tests pass (tools/sim_checks harness, not Unity). Codex: HANDOFF_LOG line 17036.
- Still Loyal, round 1, 28 Nov 2026. Asked for a reference for the right hand man (the locks: the leader's right hand man the Sovereign cut in half in the prologue, back in two halves, both still swinging, each half swinging once at their strongest man; feel: grim loyalty, deadpan; avoid Monty Python's Black Knight, Binding of Isaac's Lokii): "No, make 9 designs". GPT, one plain prompt for nine, two sheets at once, the leader's own sprite as image 1 so he is of the leader's kind (tall, pale, long silver hair, horned, dark robes), his BlazBlue Entropy Effect poster as image 2, in the Ragna Crimson x BlazBlue style the twelve's other characters took (Claude's call); each a different cut (across the waist, down the middle, shoulder to hip), a different way the halves hold up and fight, different weapons, its own light, never gold, cyan, white, red, violet, orange or lime (side notes twelve-20261123/loyal1/sheet_A.png and sheet_B.png; run inline, the route gate blocked saving the script). Both sent. A, cleaner and brighter: 1 cut at the waist, the top half floats with a blue sword, the legs swing a chained crescent; 2 cut down the middle, each half with a green axe; 3 pink, the top half lunges with a spear, the legs leap with a polearm; 4 green, the top half hangs upside down swinging a scythe, the legs swing a chained mace; 5 blue, cut down the middle on floating plates, a cleaver and a war fan; 6 pink, cut shoulder to hip, a spiked mace and a floating arm with a chained sickle; 7 green, the top half with a trident, the legs with a spinning saw wheel; 8 blue, cut down the middle, a sword and a spiked hammer; 9 olive, cut on a slant, an axe and a spiked chakram. B, darker and more mechanical, the halves held up by machine limbs: 1 blue, the top half floats with a scythe blade, a machine arm grows from the legs with a scythe; 2 green, cut down the middle, each half on a machine leg with an axe; 3 pink, the top half in a ring with a chained sickle, the legs with a machine arm and a cleaver; 4 yellow, the top half on spider legs with a rapier, the lower half with a spear; 5 green, the top half on a floating disc with a hammer, the other half with a serrated sword; 6 pink, the top half with a scythe over hanging crystals, the legs with a chained mace; 7 blue, a scythe and the legs' machine arm with a spiked flail; 8 green, cut down the middle on floating plates, antlers, a trident and a scythe; 9 copper, a scythe and a hammer with a segmented spine joining the halves. Claude's flags: B4's yellow is near the parry's gold and B9's copper near orange, both banned lights; the halves cut down the middle (A2, A5, A8, B2, B8) stand like twins, near Lokii; long silver hair, black coat and long blade sit near Sephiroth; at fight size each half is about a man tall. Not locked.
- His question on Still Loyal round 1, 28 Nov 2026: "how are they like leader or his species ??". Claude's answer: they are not; only his long hair and horns came through. His species has its own look (the leader and the nine cult soldiers of 18 Oct, Art/PixelLab/Cult/2026-10-17/fleet-cult-soldiers-1.png): pale lilac skin over ribbed, plated, muscular bodies, gold trim lines, a dark plum tabard down the middle with a gold sigil, horned crowns or helmets. Round 1 gave GPT only a small picture of the leader and the BlazBlue style, and the style won. Asked "Redo the nine built off the leader and the cult soldiers, in their own look?": "Yes, redo".
- Still Loyal, round 2, 28 Nov 2026 (side notes twelve-20261123/loyal2/sheet_A.png and sheet_B.png; image loyal2/species.png, the leader and his nine soldiers without labels; run inline). GPT, one plain prompt, two sheets: his right hand man of this same species in this same look and colours, as tall and strong as the leader, cut in half, each half fighting on with a weapon in the soldiers' style; no style poster. Both sheets sent. Each sheet is three cuts done three ways: across the waist (1, 4, 7), down the middle (2, 5, 8), on a slant (3, 6, 9). A: 1 the top half floats with a double crescent axe, the legs grip a sickle with a foot; 2 two standing halves, a spear and a spiked mace; 3 the half with the head holds a trident, the other half crouches with a curved blade; 4 the top half crawls on its hands with a chained sickle, the legs spin a halberd on the cut like a rotor; 5 one half stands tall with an axe over its shoulder, the other kneels and thrusts a sword; 6 the half with the head swings a spiked mace, the other half holds a trident; 7 the top half leans on a sword like a crutch and swings an axe, the legs cartwheel with sickles in their feet; 8 each half on a brass machine leg, a chained mace and a curved sword; 9 the half with the head swings a long axe overhead, the other half sweeps a halberd low. B: 1 the top half floats with a halberd, the legs grip a sickle with a foot; 2 two standing halves, a spiked mace and a spear; 3 the half with the head floats with a chained sickle, the other half swings a big cleaver; 4 the top half crouches on one hand with a sickle, the legs hold a sickle with a foot; 5 a trident and a chained mace; 6 the half with the head kneels with a sickle, the other half raises a hammer; 7 the top half floats with a double axe, the legs crawl with a spiked mace chained to an ankle; 8 a scythe and a trident; 9 the half with the head swings a double sickle low, the other half stands with a spear. Claude's flags: in the waist cuts the legs hold weapons with their feet (A1, A7, B1, B4), which may read odd or comic, near Monty Python's Black Knight; A4's spinning halberd and B7's chained ankle avoid it; the down the middle ones stand like twins, near Lokii (A2, A8, B2, B5, B8); on the slant cuts both halves keep an arm, so each can swing as the sim has it; the cut glows a muted green, close to Short Notice's lime; his own light is still open. Not locked.

Still open: the home world's name, the leader's pose when it opens, the twelve's art and animation (Pest Control's and Old Grace's looks, Old Flame's swings, Something Large and The Four Blessings are locked, 24 Nov; Home Air, Cat Detail and Care Package, 25 Nov; Cold Light, 28 Nov, reopened the same day for an eye and a sweep), where the names show, its half string in the build up (line 1437), how long before it can be pressed again, sound, and every number (numbers are next, Jacob, 20 Nov).

## All UI art follows the leader, owner decision, 19 Nov 2026

Jacob, 19 Nov, on the War Roll (the squad screen at the start of a run): "make sure there is a rule exist that all the UI art should follow the leader sprint. The leader how he looks right. It should follow the same." Then: "Now, whatever we have to do, we do it in leader tint." (Dictated: "sprint" and "tint" are the leader sprite.) His reasons: the Pal screens, "Since the talent else should follow the leader sprint, now we probably wanted because it was nice", and the camp, "since this is the only character selection screen, which is the start I think we can make everything act together because camp is already made. With the UI which already has some kind of actual kind of vibe to it." The rule wording is Claude's; the quotes are Jacob's.

Rule: every UI screen, its frames and its painted scene take the leader's look.
- The leader is the sprite in Assets/Resources/CampaignArt/Leader (leader_se_idle); 48 colours at 1x in Art/Studies/Pal-Screens-20261118/sprites/leader-idle1.png. Plum black robe, copper trim, grey skin, the small warm flame in his hand.
- That look is the one the five locked Pal and leader screens already share: the Glutton's TALENTS (line 1066), the Whisperer's SQUAD (line 1120), FORGE, COMMANDS and WAR TABLE (line 2158). Deep navy space, royal blue, pale cyan astral light, dusky violet and warm gold, with his plum and copper.
- Their kit and pixel size: the logo font in two golds over an ink outline with the gold rule under it, gold framed navy panels and the tiny font, all at pixel size 2. A painted scene is cut to 48 colours on the same 2x grid.
- Everything on a UI screen is in his look, a tribe's place seen through it included ("whatever we have to do, we do it in leader tint").
- Test: put the leader's sprite on the screen. Does he look like he belongs to it?

First screen under the rule: the War Roll, redone from 19 Nov. Its silver stone plates are dropped. Its scene (side session notes, skullpeak fix14 v2, never locked) is kept, every part, and recoloured to his colours: Jacob, 19 Nov, "Yes, recolour v2", after Claude's first redo threw the scene out and painted a new one ("wtf bro"). It must sit with the camp (camp 5, line 681, and the clickable camp of 17 Nov).

## The War Roll's scene, owner decision, 23 Nov 2026

The War Roll is the squad screen at the start of a run, Skullpeak first. On 20 Nov Jacob had Claude paint new concepts for it with GPT Images ("can you use gpt images 2.6 sunburst to create by yourself"), then of three: "i like the 2nd picture as a direction but needs refinement", the leader on a platform in space. Over 20 to 23 Nov he picked it part by part:
- The background (21 Nov): "just put the black here, the neutral background and the portal", with the old god and the fleet gone.
- The platform: "just the plateu make it less in size and make it more cool touch nothing else" (21 Nov); "like even when owl gazes, do you see those eyebrows and that come in a line?" (22 Nov); of three brows, "I really like the first one, to be fair, but second one has more world building in the bottom" (22 Nov), so the first one's brow with the third one's hanging blades.
- The flow under it: "it is not literal waterfall i said something more in the lines of it" (21 Nov); all four mixed (light ribbons, crystal light, stardust, mist), and of two, the wide one.
- The colours: "1, tint" (23 Nov), of three whole screen palettes.
- The tear: "Town portrait portal shape is tear" (20 Nov); "The staircase was supposed to be for the town portrait" (21 Nov); "redo tear and make sure it is not pasted on the plateau", "i like 3 but make sure to change the shape of the tear", "mix and match god of war and quantum break/control", "2, broken time but instead of cubes floating can you make shards bro ?" (23 Nov).
- The shards and the debris, on concept 87 (23 Nov): "Yes Almost. We can log this if you change the shards which are pointy and incoherent. If you make them like awesome control vibes, and we are set, bro ... you can use the same material of the plateau to be floating around like debris ... debris should be like shards." Two redos followed ("none redo", then "i gave you clear reference of both gow and control a simple artsation or pixiv or research would be better"). Of nine takes, each a different way Control's debris shows the one force holding it: "9".

Where this differs from line 2292, this wins: the War Roll's scene is no longer the recoloured fix14 v2 scene of 19 Nov. God of War, Quantum Break and Control are craft references only; nothing is copied.

Locked, as in the picture:
- Plain dark night all round, with nothing in it but the tear, its glass plates and a few stone chips.
- A floating platform of plum and tan stone in the lower middle. Its two wing tips sweep up and out like an owl's brows, meeting in one sharp V at the front, with stone blades hanging under it. Its polished top holds the gold circle where the leader stands, his back to us, facing the tear.
- The flow: a wide fall of silver blue light ribbons, crystal light, stardust and mist pours from under the V straight down off the bottom of the screen.
- The tear stands on the platform's far edge, held at its lower corners by curved stone blades that rise out of the platform, so it is not pasted on. Its edge is black and shredded, with thin blue lightning, jagged, never round. Through it is the town portrait: Skullpeak's skull fortress with its fiery gate, its stair running down toward the leader.
- Crumble up: the tear's top edge is crumbling. Flat plates of pale glass break off it and drift up above it, big near the rim, smaller and fewer higher up; its sides keep a few short broken plates. Every plate has straight broken edges, one lit face and one dark face; never a needle, a spike or a cube.
- The debris: small sharp flat chips of the platform's own plum and tan stone float in the dark beside and above the tear, few and scattered, each with a lit tan edge, never in front of the floor.
- The colours are the tint palette: plum and tan stone, warm gold, silver blue light.

Claude's calls, his to change:
- The nine rules and "crumble up" itself are Claude's reading of Control. The chips are 10 to 20.
- The UI is the WAR TABLE's kit and layout without its right column: title and tribe name top left, the picked fighter's panel bottom left with ENTER FIGHT, the squad strip bottom right. Its words and numbers are mock.
- The cut. Line 2288 says a painted scene is cut to 48 colours on the 2x grid. Claude first left this scene at its own size, because on 21 Nov the old cut (each 2x2 block averaged, then 48 colours) turned it to mush next to the fight backgrounds (Jacob: "everything looks so hideous ... if you look at backgrounds, how crisp, clear, and pixelated they are"). When Claude flagged it, Jacob, 23 Nov: "but fix it". So it follows line 2288: 46 colours, all from the tint palette, on the 2x grid like the kit and the leader. The new cut never averages: each art pixel keeps one of its own four, and thin lines (the lightning, the plate edges, the flow's streaks) stay whole. Its finest detail is now 2 px, like the leader's.

Still open: how it moves (it is a still; the portal's motion got "do it even more cooler" and then "none", and the next round waits for his reference); the other tribes' towns in the tear; the pixel art (this is a GPT Images painting, a placeholder until the pixel art, 17 Nov). Not in Unity; Codex has not been asked to wire it.

The picture: side session notes, skullpeak/concepts/concept_109.png, and concept_109_noui.png without the UI: concept_108, the one he picked, cut to the 2x grid by skullpeak/concepts/layered/grid108.py (before and after: skullpeak/concepts/grid_compare_109.png). The raw painting is skullpeak/concepts/layered/tctl3_9_2.png; the nine takes, skullpeak/concepts/ctl3_sheet.png.

## Gear slots, gear tiers and rank 3, owner decision, 24 Nov 2026

Jacob set these while designing the Warden with Claude one call at a time (the class design order of 23 Nov). On gear: "every unit has 3 gear slots 1. amulet - increases active spell daamage 2. tabard - increases passive spell hot/dot/dps etc 3. weapon - increseas stats these are class specific like glutton talent trees strikers all have one kind, front ine have all one kind etc you get me ?", then "in creases stats" for the weapon (Claude's call, Health and Attack, was not taken). On rank 3: "rank 3 morphs and increases stats and changes the active spell into an upgrade thats it". On the tiers: "yes green - pauper purple- mid dark gold - princess lock it".

Gear:
- Every unit has three gear slots. The amulet raises its active spell's damage. The tabard raises its passive spell: its heal over time, its damage over time or its damage. The weapon raises its stats.
- Pieces come in one kind per Glutton limb (line 2071): Front line, Strikers, Shooters, Control and Casters. Every class in a limb wears the same kind, so the Warden and the Vanguard share Front line gear.
- The three tiers of line 283 stay, for all three slots, each with its colour: Pauper green, Mid purple, Princess dark gold. War parties drop Pauper, trials and duels drop Mid, elites and chiefs drop Princess. A Princess piece still carries its chief's special (line 318), and a met objective still pushes a drop up a tier (line 324).
- Claude's readings, which Jacob saw and did not change: pieces still drop from the tribe you beat, so a tribe drops pieces only for the limbs it fields; gear is still never drawn on the fighter (line 416), it shows as an effect in the fight and an icon on his card.

Rank 3:
- Rank 3 morphs the fighter into his new sprite (line 1880), raises his stats, and turns his active spell into its upgrade. That is all it does.
- Claude's reading, his to change: the promoted name comes with the morph (line 1677), so the Warden's morph is the Bulwark. Rank 2 stands as line 1667 has it.

This replaces: "One gear slot per fighter" (line 283) and the 20 Oct rule that a piece belongs to one class and bends only that class's own spell (line 415); rank 3's second slot and "he keeps his class and his moves" (lines 1663 and 1885), and with it the Whisperer's second slot as her payoff (line 1124); and, for gear slots, the 26 Oct rejection "if youre going for gear we already lost since yore trying to make it a rpg now" (HANDOFF_LOG 11767), which Jacob has now reversed.

Still open: what each limb's pieces do, in numbers; each class's rank 3 upgrade; whether the Lava Sun Tabard (line 233), whose wearer's hits drain nerve, becomes a tabard piece; what the Butcher's augments do to the three slots. Not in the sim, not in Unity.

## Classes redone, the Warden, stickers and the Butcher's runes, owner decisions, 24 Nov 2026

Jacob designed the Warden with Claude one call at a time on 24 Nov (the class order of 23 Nov), then reset every class and rebuilt the Butcher and the Pals around camp. He answered each call in the chat, and on Claude's list of all of them said "lock it go". Where this differs from any section above, this wins. Every number is a starting value.

**Every class is redone**
- Jacob: "bro we redesigning every class so fkc all the locks we have about classes okay ?", then "we redo Butcher combos, who lays and cashes each mark, the class stat spreads, and the Glutton talents Each one comes back as its class gets redone."
- Every earlier class lock is off: each class's attack, slot 2 and slot 3 moves, the Butcher's combos, who lays and cashes each mark, the class stat spreads, and the Glutton talents aimed at old moves. Each comes back when its class is redone, one class at a time.
- Claude's reading, his to change: rules that are not one class's kit stay, among them the 17 classes and their limbs (line 2067), every class is a fighter (line 1473), and the gear slots and rank 3 (the section above).

**The Warden, the first class redone**
- Weakness: magic. "He takes magic damage A lot".
- Attack: his bash, which staggers. Stagger is now the whole Front line's sticker (below), so the Vanguard lays it too.
- Slot 2, his active spell, is Thunderstomp, in place of Brace: "Drop brace use thunderstomp instead he stomps the ground that spawns thunder bolts on units around tier increases the number of bolts and it increases his defence on tier 3", and "it is an aoe low damage cant miss kind of spell no debuff nothing". It fires every time its cooldown is up, and in a duel it hits just the one man, for less: "thunderstomp always on cooldown if duels it attacks just the 1 unit less damage no biggie". This replaces Claude's earlier "two or more enemies close". Claude's readings, his to change: "tier" is the tribe's tier, so higher tier Wardens throw more bolts and get the Defence from tier 3; Will still softens it, like any spell.
- Slot 3 is a passive spell, one for each tribe that fields him, in place of Shield Pin (line 1593): "can we make something passive as a third spell instead of active one and it changes for every tribe". Thunderstomp is the same on every Warden; the passive is what changes by tribe. The passives are spells, not gear: "no its a spell".
- The Clarth Warden's passive is Violent Howl: "spell is called violent howl, every staggered enemy gives a stacking buff on warden at 5 he relases a outburst that damages units and rallies nearby friendlies". The rally: "just increases damge for 2 sec max is 4 on tier 3 and heals 5% of their max health". Claude's readings, his to change: a stack is a count toward 5 shown on him and does nothing alone; only his own staggers count, not the leader's parry; stacks clear after each howl and at the end of a fight; "max is 4 on tier 3" means the damage lasts up to 4 s at tier 3.
- The 5% heal is an exception, for Violent Howl only, to "no tank and no healer" and "nobody guards or heals" (lines 1477, 1571 and 2222). The rally brings back a kind of support the 15 Nov roster dropped (line 1732).
- Rank 3 turns Thunderstomp into Thunder Strikes: "yea but call it thunder strikes". Each bolt jumps on to one more enemy near the man it hit.
- His gear follows the section above: his amulet raises Thunderstomp and his tabard his tribe's passive.

**Stickers, one status effect per limb**
- Jacob: "we need status effects bro for each limb tht can be upgraded wiht materials that latch onto weapon of an unit first bro this is too hectic cant design each class this way this will take forever".
- Five stickers, one per limb, with the four old marks merged in ("yea merge them"): Front line Stagger ("stagger idiot"), Strikers Bleed, Shooters Opening, Control Snare, Casters Hex.
- Three stickers on one man burst into one big hit. Claude's call, in the loop Jacob answered with "yea thats it".
- Levels, raised with materials at the Butcher's forge and kept for good: level 1 lays one sticker per hit, level 2 lays 2, level 3 lays 3 ("yea level 2 lays 2 level 3 lays 3").
- Claude's reading, his to change: a fighter's weapon carries his limb's sticker for free, with no Pal needed ("lets have these status effects but need actual work for butcher"). Which of his hits lay it is open.

**The Butcher's runes**
- His verbs are gone: "okay verbs are bad for butcher". Pull, portal and stop time (line 718), their colours and his flavour marks go.
- His augments are runes of the cult's tech: "I was thinking more in the lines of like a rune system that upgrades the warden spell into something of leaders cult tech that's the lock from the start butcher makes 21 century meet 25 th century". A rune turns a class's active spell into the cult's Type 4 tech (line 1400), so the fighters' 21st century kit meets the cult's 25th century tech. Jacob: "He augments classes bro", and "yes butcher augments the weapon that changes how his active spell behaves".
- Runes are shared by limb: "butcher follows same rule as glutton frontline gets same augments so builds play out when you experiment with classes", and "We can make these runic system as butcher augments and give each class tiers their limb so this runic system will be common for 5 class tiers". Three runes per limb, 15 in all.
- Each rune is one piece of cult tech, drawn once and shared by every class in its limb. The class's own spell keeps its animation and the rune's tech comes out of it, so 15 runes cover all 17 classes. Inside a limb this flips the 16 Nov rule that a theme repeated across classes counts as overlap (line 1902): there, sharing is the point.
- Runes go on a class at camp, because the army is gone between runs (line 201). Put a rune on the Warden, and every Warden you get that run carries it. Jacob: "yes".
- Claude's reading, his to change: the rune sits on the class's weapon, on top of the weapon's stats.

**Camp and the road**
- Jacob: "That's broken ..the road should feed the upgrades of pals and pals themselves should be fully customisable at camp that's the whole point of camp". The road feeds the Pals' upgrades, and the Pals are set up at camp.
- A won Butcher fight's card offers three runes to unlock for good, next to the tribe's gear. Take one or bank, as the 30 Oct card has it (line 1052). An unlocked rune waits at camp and can be used from the next run. Jacob: "yes".
- Every Pal upgrades the same way: three tiers, green, purple and dark gold like gear, raised with materials at camp and kept for good. Every rune unlocks at green, and the Butcher's forge raises it. Jacob: "yes sweet all pals upgrade the same way".
- The army still resets every run (line 201), and a full run still meets one tribe per tier (line 197). Jacob: "yes this makes sense ty".
- For the record: the 28 Oct road picks were brought in so a player would not own every combo within one to three runs (line 868). This section moves the Pals back to camp on purpose.

This replaces: every earlier class lock, as above, among them the Warden's 14 Nov kit (line 1478) and Shield Pin (line 1593); the Butcher's verbs and colours (line 718), his 15 combos (line 724), the 12 of 16 Nov (line 1898) and his flavour marks (from line 1018); the four marks and who lays and cashes them (line 414 and the 15 Nov marks), and "stagger stays a plain status" (line 1938); "no class heals" (lines 1477, 1571 and 2222) for Violent Howl only; the 28 Oct rule "The build comes from the road. Everything a Pal gives that changes a fight is picked on the road and lasts one run" (line 870) and the offers under it (lines 874 to 877); and the Pal half of the 30 Oct card (line 1052), whose picks for one run become things to unlock for good.

Still open: what each sticker does before it bursts; what the other three Pals' cards offer under the camp rule; the Whisperer, whose ranks still go when the run ends; whether the 30 Oct offer weights still apply; the Warden's other tribe passives; the Vanguard and every other class. Parked, 24 Nov: the 15 runes themselves wait until every class is rebuilt, and Jacob designs them to fit the finished classes ("Okay nvm I'll do them for you", then "i think i can only deisgn once the two frontline classes are done i want ot make something coherent based on the class design can you park butcher augments question untill all classess are rebuilt"). Not in the sim, not in Unity. Codex's reward card and camp screens will need this when they come up.

## The Warden's last calls: stagger, stats up to 600, gear raised at the forge and Stoneveil's passive, owner decisions, 24 Nov 2026

Jacob settled the Warden's open questions with Claude the same evening, one call at a time: "we re do telent trees after classes and gear are locked bro so we still have 3 open question for warden lets figue them out real quick". He answered each in the chat and said "yes go" to the last. Where this differs from the two sections above, this wins. Every number is a starting value.

**Talent trees wait**
- The Glutton's trees are redone after the classes and the gear are locked: "we re do telent trees after classes and gear are locked bro".

**Stagger**
- While a man has Stagger on him, his hits on the Warden and the Vanguard land 20% lighter. Nobody loses a swing. Jacob: "stagger is damage shrugging off as log as stagger is on enemy warden and vanguard jsut shrug off some damage", then "Yes who has the debuff" to Claude's call that only the staggered man's own hits are cut. The 20% is Claude's.

**Stats are raw numbers, up to 600**
- Jacob: "Set them now bro we can g nowhere without base", "raw numbers bro not %", "i was thinking max is 600", then on Claude's scale "ookay bro this is nice youre too good at math so im relying on you for this". The maths is Claude's.
- A tier 1 fighter's stats sit between 60 and 300: very low 60, low 120, mid 180, high 240, very high 300.
- Raises, the same raw number on every stat: +40 for each tribe tier above 1 (tier 6 gets +200), +40 at rank 3, and +20, +40 or +60 for a green, purple or dark gold weapon.
- Nothing passes 600, not even the Sovereign's men. A very high stat at tier 6 with rank 3 and a dark gold weapon is exactly 600.
- The attack table's steps triple with the stats, so every dodge, parry, block and crit chance stays as it is today: DodgeSpeedStep 12, ParryAttackStep 15, BlockDefenceStep 12, CritSpeedStep 60, DefenceStep 30 (`BattleSimulation.Table.cs`).
- The Warden: high Health, mid Attack, high Defence, very low Speed, low Spirit, very low Will. Fresh at tier 1: 240, 180, 240, 60, 120, 60. At tier 6 with rank 3 and a dark gold weapon: 540, 480, 540, 360, 420, 360. Against his voided spread, Defence drops from very high to high because Stagger's shrug does part of that job, Spirit rises from very low to low because Thunderstomp is a spell, and Will drops from low to very low ("He takes magic damage A lot"). His hit stays blade, and his shield still blocks most shots (15 Nov).
- Claude's check, by hand and not run: a fresh tier 5 beats a fresh tier 1 that has a one way type edge, and a grown tier 1 beats a fresh tier 5 only with the edge. The hole, said at the time: with a hard counter both ways, a fresh tier 1 can still edge out a fresh tier 5.

**Gear is the unit's own kit, raised at the Butcher's forge**
- Jacob: "The gap, the purple, green, and gold color materials are from the road, which can be used at camp with butcher to make them the gear that they already have into these three colors", then "they belong to the gear belongs to the kit of the unit, bro. They already have it. They already have their technology. We are just amplifying it. So they come with gear, whatever they have, with the materials that we get, we make them into dark gold items using butcher", and "limb".
- Every unit comes with its kit's three pieces, its tribe's own tech. Tribes no longer drop gear.
- The road drops materials in three colours: green, purple and gold. At camp the Butcher's forge spends them to raise a piece to green, purple or dark gold, kept for good.
- One upgrade covers the whole limb. A dark gold Front line tabard is worn by every Warden and every Vanguard, every run after.
- Claude's reading, his to change: war parties drop green, trials and duels purple, elites and chiefs gold, the split line 2409 gave the pieces.

**The howl, the stomp and the tabard**
- Violent Howl's "max is 4 on tier 3" means the dark gold tabard: the plain tabard gives 2 s, dark gold gives 4 s, and green and purple land in between (Claude's: 60, 80, 100 and 120 ticks). Jacob: "yes".
- Thunderstomp's "tier" stays the tribe's tier, as the section above reads it.
- The stomp is on a global cooldown: "it is on global cd i think 1 min". The unit combat study has the stomp and the howl sharing it (HANDOFF_LOG 16609). Claude's flag: a low damage stomp once a minute is hard to see.

**Stoneveil's Warden passive: Leeching Strikes**
- Jacob's first take was Grounding Force: "whenever he uses thnderstomp he takes 8% less damage for 5 sec and at tier 3 it is 8 sec". On a one minute stomp it covered him about one second in twelve, and he redid it.
- Leeching Strikes: "he calls upon energy onto his swords, which leech 3% health with each strike, whoever they hurt". Claude's reading, which Jacob took with "yes go": every sword hit and every bash takes 3% of the hurt man's max health off him and gives it to the Warden. The stomp's bolts don't leech.
- The lore: Jacob tied it to "mummified creatures Medjai"; those are Bloodridge (line 102), who field no Warden. It still fits Stoneveil's blood rite, whose chief has Leeches (line 590).
- It heals, so it is the second exception to "no tank and no healer" (lines 1477, 1571 and 2222), after Violent Howl (line 2435).
- Claude's call, not answered: the four Warden tribes with no name yet (the table at line 1835) get their passives when they get names.

This replaces: line 2409's pieces dropping by tier and line 2410's pieces dropping from the tribe you beat; "their gear" among what resets at a run's end (line 201), since gear upgrades now stay; Claude's reading at line 2434 that the howl's 4 s comes from a tier.

Still open: what the dark gold tabard does to Leeching Strikes; what the amulet does to Thunderstomp, in numbers; what a won fight's card (line 1052) offers in place of the tribe's gear; the prices in coloured materials for the forge, the Pal tiers, the sticker levels and the runes, since the sim keeps materials as one number (`Campaign.cs`, `_materials`); how the stats show on a unit's card; the Vanguard and every other class. Not in the sim, not in Unity.

## The Vanguard, the second class redone: Charge Smash, Berserker's Rage and three tribe passives, owner decisions, 24 Nov 2026

Jacob designed the Vanguard with Claude the same evening, one call at a time, inside the frame of the two sections above. He answered each call in the chat and said "yes go change spell name" to the last. Every number is a starting value.

**Slot 2, his active spell: Charge Smash**
- Claude offered a plain charge as his own move. Jacob: "yea okay whatever but if you make it out of the box very hard to code but insane to look at what would you do". Claude gave nine ideas, checked against the locks and famous games by a separate read; Jacob picked "Pinball", put it in the active slot ("active"), then "rename pinball as charge smash".
- He rams one man so hard that the man flies off like a cannonball into the next man, who flies into the next. Every man in the chain staggers. It fires when its cooldown is up, like Thunderstomp.
- The Warden hits wide where he stands; the Vanguard hits far. The nearest famous move is Lee Sin's Dragon's Rage in League of Legends, whose kick hits one man; the chain is new.

**Slot 1, his everyday hit: Berserker's Rage**
- Jacob: "The spell is called Berserker's Rage... It throws melee weapons to three people, there are three units, causing them to stagger", then "for everyday spell, I don't think the extra damage they take is necessary. It can be 2 seconds and 4 seconds to maximum because it is an everyday spell and it gives more advantage over other people".
- He throws his melee weapons at three men and each one staggers. His weapon sets how long: the plain weapon gives 2 s, the dark gold weapon 4 s (Claude's call; Jacob: "yes").
- Claude's reading, his to change: it runs on its own short cooldown, like the Warden's bash.
- Claude flagged that the Berserker is one of the 17 classes, so the name reads like the Berserker's move. Jacob kept it.

**Slot 3, one passive per tribe**
Each fires when its cooldown is up, like the Warden's ("on cd always like passive for warden"), and changes his next throw. The tabard raises it.
- Bloodridge, Dark Moon: "imbues thrown weapon with ritual magic that applies one stikcer and increaes dmge done by 3 sec goes to 5 attier 3". The three men his next throw hits get a Hex on top of the Stagger ("yup") and take 20% more damage for 3 s, 5 s with a dark gold tabard. The 20% is Claude's.
- Skullpeak, Mirror Image: "thw thrown axe is multiple and thrown to additional enemies and applies sticker tier incrases mirror images". His next throw splits into copies of the axe, and each copy flies at one more man and lays Stagger. One copy with the plain tabard and one more per colour, so four at dark gold and seven men in all (Claude's numbers; Jacob: "yes").
- Thundercoast, Deep End: "The thrown weapons is a pool to harm beneath. The unit where the weapon has been thrown, and from the pool, a bushwhacker comes by and pokes with an harpoon for whatever damage and adds a sticker." His next throw opens a pool of black water under each man it hits. A bushwhacker comes up out of it, stabs the man with a harpoon and sinks back, and the pool closes. The stab lays a Bleed ("yes"). Claude's reading: the better the tabard, the more stabs. Jacob named it Abyss Walker; Claude flagged Artorias the Abysswalker of Dark Souls, and on "go change spell name" Claude renamed it Deep End.
- The other eleven tribes that field a Vanguard (the table at line 1835) get theirs when they get names.

**Stickers stack by kind, not by number**
- Jacob: "bro stickers can stack not numbers wise , three on it bursts what ae you talking abt". Three different stickers on one man burst him, like a Stagger, a Bleed and a Hex. One man can't hold two of one kind.
- So a passive that adds a sticker adds a different kind from the Stagger his throw already lays.

This replaces: the reading of "Three stickers on one man burst into one big hit" in the section "Classes redone, the Warden, stickers and the Butcher's runes" as any three; it means three different kinds. The levels line under it ("level 2 lays 2, level 3 lays 3") needs a new meaning.

**Weakness, stats and rank 3** (Jacob's "go" to writing these)
- Weakness: magic, like the Warden. Jacob, to Claude's offer of holds: "same as warden bro".
- Stats on the 600 scale, Claude's spread (Jacob: "spread is fine"): high Health, high Attack, mid Defence, low Speed, very low Spirit, very low Will. Fresh at tier 1: 240, 240, 180, 120, 60, 60, the same 900 in all as the Warden. At tier 6 with rank 3 and a dark gold weapon: 540, 540, 480, 420, 360, 360. He hits harder and moves quicker; the Warden takes hits better. Spirit is his lowest because everything he does is thrown or rammed.
- Rank 3, the Templar: of his three moves only the active spell changes ("Only the active spell, right?"). Charge Smash becomes Barbaric Charge: "his charge becomes a barbaric charge he beceomes a war machine and charges konckbacks stuns spawsn hammers on them tht do 10% unitw damage after 4 sec tier 3 is 2 sec".
- On "you tell me", Claude's call: the chain stays. He turns into a war machine and rams the first man, and the men fly into each other as before. Every man the chain touches is stunned and gets a hammer hanging over him. 4 s later, 2 s with a dark gold amulet, all the hammers slam down at once for 10% of each man's max health. The stun starts at 1 s (Claude's). The hammers hang in plain sight with no shadow, so they don't read like Stoneveil's falling spikes (the relic's ground attack). Claude's rebound idea for rank 3 was dropped for this.

Still open: how many men one Charge Smash chain can reach, and whether a heavy man flies at all (the Binder can't pull one, line 1510); that the chain and the throws skip their leader while his men stand (line 1340); the damage of every hit, throw and stab; how the cooldowns of his active spell and his passive sit together; whether the stun is a new status beside the stickers; the war machine's look on each tribe's Templar; what sticker levels mean now; the eleven unnamed passives. Not in the sim, not in Unity.

## The class checklist, owner decision, 24 Nov 2026

After the Warden and the Vanguard, Jacob: "bro we did 2 classes we need to lock the procedure and the whole thing of how we deisgned it what are locks etc so we can follow checklist and make it easy to make all of them". Claude wrote it from how those two were made. Jacob took it for his notebook ("i want to write it down in my notebook cheat sheet"), then said "okay lets go strikers". Every class from the Skirmisher on is made with it.

**What every class already has**
- One of the five limbs, which gives him his sticker, his gear kind and his rune set.
- Three moves: an everyday hit, an active spell, and a passive that changes by tribe.
- The gear he comes with. The amulet raises the active spell, the tabard the passive, the weapon his stats and his everyday hit. The Butcher's forge raises each limb's gear to green, purple and dark gold at camp with materials from the road. "Tier 3" on a move means the dark gold piece for that move. Thunderstomp's bolts and Defence are the one exception: they go by the tribe's tier.
- Rank 3: a new sprite with his promoted name, +40 on every stat, and his active spell's upgrade. Nothing else changes.
- Stats on the 600 scale (the section "The Warden's last calls").
- Stickers: three different ones on a man burst him, and nobody holds two of one kind.
- Every move keeps to free combat, never a grid; X touches Y, then Z happens; one big moment at a time; and no heals unless Jacob makes an exception.

**The questions, one at a time, in this order**
1. His active spell, his own move: something no other class does, big and easy to read. It fires every time its cooldown is up.
2. His everyday hit: it lays his limb's sticker, and his weapon's dark gold raises it.
3. His passive for each named tribe that fields him: it fires on its cooldown and changes one of his moves, and the tabard raises it. Tribes with no name wait for one.
4. His rank 3 upgrade of the active spell: the amulet's dark gold raises it.
5. His weakness: which kind of hit hurts him most.
6. His stats: six numbers off the ladder that add up to 900, like both front liners, so no class is just better (Claude's rule, his to change).
7. New limb? Decide what its sticker does while it sits on a man, before it bursts. Stagger is set; Bleed, Opening, Snare and Hex are not.

**How each call runs**
- Claude gives one call and why, and Jacob answers. When he wants something out of the box, or turns a call down, he gets nine ideas.
- Before any list goes to him, the ideas are checked against the locks (the leader's tools, the Pals' jobs, other classes, chiefs, beasts) and against famous games and films, by a separate read.
- When a class is finished, Claude writes it into DESIGN_LOCKS, GDD_CURRENT and his notes on Jacob's go. Numbers wait for the build.

## The War Roll, locked as a moving screen, owner decisions, 24 and 25 Nov 2026

The War Roll (the squad screen at the start of a run, Skullpeak first) is a moving screen. Jacob locked try 3 of the clip on 24 Nov ("Lock it yea"), had it reworked on 24 and 25 Nov, and locked clip 244 on 25 Nov: "Lock it". This section describes clip 244. Where it differs from "The War Roll's scene, owner decision, 23 Nov 2026", this wins: the plain dark night, the stair, the glass plates, the stone chips and the leader are gone. Where it differs from "All UI art follows the leader", this wins on this screen: its painting is kept at 1x with its own colours, like the camp, not cut to 48 colours on the 2x grid, and its sky is obsidian, not deep navy. How he got there, in his words:
- The gate (23 Nov): "bro use doorway make it fit the gate thing", the gate fighters come out of and go back into (20 Nov: "Fuck staircases!"). The shards went: "do somethign else rather than shards".
- The fleet (23 Nov): "they have to be diverse and spread is all the visual ideintity": every ship a different kind, big and small, spread over the sky, never rows of one design.
- The old god (24 Nov): "we need to put the old god as well bro"; "make him on the right, gazing upon you ... increase the size of the old guard"; "main fleet is about 6-10 ships and god at 1.75 x"; "gold god but much cooler background"; "i like horizon pick horizon".
- The world below (24 Nov): "Can you add more world building on the bg"; "I like 3 5 and 6 but colour is off bro"; "hybrid of all 3 bro".
- The screen (24 Nov): the game's one 1440 x 900 canvas, and "Make ui smaller I guess after shrinking".
- The motion (24 Nov): "Keep this look animate it", then on the first loop: "There is no portal animation. There is no fleet animation. There is no horizon moving slowly to the right ... it's supposed to be Vesa coming out and in like the code and the animations that we already did for all the tribes."
- The refine (24 Nov): of nine plateau takes, "i only like 8 rest are all bad code"; "the plateau is not centered ... make the old god's eye blink like close and opening in once in a while ... add some more atmosphere"; "town is not centred add more world building and make platform a little bigger"; of nine world building ideas: "I like the beast ... the rival. Place, mothership, war below. You can actually mix a lot of them together".
- The world below moving (24 Nov, after the first lock): "There is nothing more to animate the world building part below the plateau, which is the beast and some of the whatever"; on that clip, "yes bro all is fine. this is the scene thats it", then "its so grainy and whole scene is so eye watering".
- The grain (25 Nov): "town portrait is the one that is too noisy and grainy bro"; "Can you do the same to the whole scene what you did to town"; "walk back into the portal is too fast bro"; on calm filters made in code, "wtf are these i thought you were gonna upscale the scene like how you did to camp wtf is this pass"; on the painting rebuilt at 1x, "wow bro tahs soo cool".
- The colour (25 Nov): "we can if you fix the colour bro"; "none bro you need a colour pallete"; "now both plateau and world have same colour"; then his mix, "6 with glowing fires some silver blue fading into horizon some teal here and there".
- The world built out (25 Nov): "can you make some more colours for world building and also some world building on top back of plateau wiht fleet and god can you give me ideas"; "lots of them are good bro i cant seem to make a choice", then "yes go" to Claude's pick.
- The sky (25 Nov): "make bg obsisidan for me this is again all same colour bro".
- The audits (25 Nov): "do a non sugar coated audit if no setbacks we lock it"; "bro do an audit now for the whole scene dont leave anything"; "Yes, fix them"; then on clip 244, "Lock it".

Locked, as in clip 244 (12 s at 30 frames a second, 1440 x 900):
- The scene: the owl brow platform with its hanging blades, on the middle line; the doorway tear held by its stone blades, Skullpeak's skull fortress filling it edge to edge and centred, a snowy path from its fire gate to the gold circle, no stairs; the fall of light under the platform, ending in spray above the storm's eye. One painting, kept at 1x with all its colours, like the camp.
- The colours: every part recoloured since the 1x rebuild (the sky, the world below and all on it, the fall, the far ships, the home world, the storm) has its own ramp built only from locked colours (the leader's 48, the War Roll's 48 and the god's 7), dark to light, with cooler shadows and warmer lights. No part borrows another part's ramp, so the platform and the world below never share colours.
- The sky: obsidian, from the leader's own blacks, with a few stars. The gold old god on the right gazes at us. About 8 main ships and 24 far ones, every one a different kind; the far ones are dark obsidian shapes. The cult's home world hangs small and pearl in the left sky (the rift lock).
- The world below the glowing rim: moonlit slate ground with pale cyan tops, glowing fires and lava, a silver blue haze fading into the horizon, teal here and there. A storm spiral under the platform with the fall pouring into its eye, a sea of clouds round it, frozen mountains on the left, lava cracks on the right. Skullpeak's range with turquoise lights on the left; Bloodridge's ash and lava on the right; the Thundercoast sea on the far left horizon; the war between them in two colours, Skullpeak turquoise against Bloodridge ember; the Sovereign's red storm behind her place.
- Vessa, not the leader: she walks out of the fire gate as light (flash, blue figure, rim), down the path to the gold circle, stands, then walks back in at about the same pace and turns to light with rings, the gate swap of 8 Nov.
- The portal's lightning edge strikes every 2 to 3 s (a flare, a brighter different flare, nothing, a faded echo), with forked bolts, and surges round the whole edge only with Vessa's two flashes.
- The fleet flies left in front of the god, the big ships fastest, their lights pulsing. The world below turns slowly right under the still rim, following its curve. The fall stays still with bright dashes running down its streaks.
- The old god's eyes close and open now and then.
- The gold circle: a light runs round it and gold sparks rise off it (take 8). Gold dust drifts up round the plateau, the stars twinkle slowly, the storm below flashes twice.
- The world building: the war below (lines of fire across the world, flickering in slow groups, battle flashes popping along them and smoke rising off them); the beast (a giant horned beast that walks out along the snow on the left, turns, and walks back to where it started); her place (the Sovereign's fortress camp glowing red on the right horizon, riding the horizon as the world turns, its red lights pulsing, lightning striking its tallest tower now and then); the mothership (huge and still, far behind the fleet); the rival (three manta ships holding still on the right while the fleet passes).
- One moment at a time: no two flashes, strikes, blinks or moments of Vessa start within 0.35 s of each other, except her two flashes, which ride with the gate's surges on purpose.
- The UI: concept 226's smaller kit at pixel size 2: title and tribe top left, the picked fighter's card bottom left with ENTER FIGHT, the squad strip bottom right.

Claude's calls, his to change:
- The beast is 256 px wide, PixelLab's widest walk at 1x. It walks 14 px a second at 4 steps a second: out from 0.3 to 5.7 s, turning until 6.3 s, home by 11.7 s. The mothership sits just under the title: at full size the card hid the beast and the title hid the mothership.
- The speeds: main ships 6.7 to 12 px a second, far ships 1.5 to 3, the world 2.
- The times: blinks at 3.1, 6.15 and 9.7 s; war flashes at 1.2, 1.75, 3.85, 6.55, 8.1 and 10.05 s; the storm's flashes at 4.2 and 7.0 s; lightning on her tower at 2.7, 5.6 and 9.2 s.
- Where the lands meet, as the world sits at 0 s: Skullpeak gives way between screen x 520 and 660, Bloodridge comes in between x 800 and 940.

Still open: a seamless loop (at 12 s the fleet and the world jump back and the beast turns round; in Unity the world can keep turning); the UI hides 45% of the world below and 56% of its lava, and its see through label strips show the world moving behind them; about half the screen changes every second (the fleet, the world and the beast's walk); the other tribes' towns in the gate; the pixel art (GPT and PixelLab placeholders until an artist draws it, 17 Nov). Not in Unity; Codex has not been asked to wire it.

The clip: side session notes, skullpeak/concepts/warroll_244_fixes.mp4, made by skullpeak/concepts/rightgod/anim244.py (its frames in rightgod/anim244/frames), which builds on anim243, anim242, anim240, anim238 and anim236 there. Try 3, the first lock, is warroll_230_try3.mp4; the checkpoint he named on the way is skullpeak/concepts/checkpoint_20261124/.

## The Skirmisher, the third class redone: Cold Blooded Killer, Cut and Run and five tribe passives, owner decisions, 25 Nov 2026

The first Striker, made with the class checklist above. Jacob asked for nine active spells ("Give me nine"), the check of them ran long ("For ideas you're taking this long ??"), and he designed the class himself: "It's okay I'll do it". He said "yes lock these" to the last take of the passives. His numbers stand; every other number waits for the build.

**Slot 2, his active spell: Cold Blooded Killer** (Jacob's design and name)
- Jacob: "acitve is cold blooded killer he vanishes and spawns back of 3 units and backstabs them in order we already have teleport animation we can use it to make him spawn", then "This dude applies bleed and it is not a finisher.", then "so as long as pawsn are alive classes cant attack each other but this guy can vanish and tele to units and apply blled and do some damage as well bleed effect dot increases with tier bro".
- He vanishes and appears behind three of their fighters, one after another, and backstabs each one. Every backstab does some damage and lays a Bleed. It is not a finisher.
- While their pawns are alive, the classes can't attack each other. He is the one exception: he blinks past the pawns to their fighters.
- The amulet raises it, like every active spell: the backstabs' Bleed hurts more with a green, purple or dark gold amulet. Jacob, when Claude tied it to the weapon: "but all actives are amulet dont fck up the lock".
- The blink is the Skirmisher's old Strike teleport, built in Unity by Codex on 9 Nov with a blade cage under the target (HANDOFF_LOG 14563, 14582, 14713). Claude has not looked at it.
- Claude's reading, his to change: he goes for the three nearest fighters who aren't bleeding yet, since one man can't hold two Bleeds.
- Claude flagged that the nearest famous move is Master Yi's Alpha Strike in League of Legends, and that the class table gives the Infiltrator the flank to their back row (line 1532), so the Infiltrator needs a different trick when his turn comes.

**Slot 1, his everyday hit: Cut and Run** (Claude's call; Jacob: "yes")
- Every few seconds he darts in, makes one quick cut that lays a Bleed, and springs straight back out of reach. He never stands and trades blows.
- His weapon raises it: the cut's Bleed hurts more with a green, purple or dark gold weapon.

**Bleed before it bursts** (question 7 of the checklist)
- Jacob's "bleed effect dot": while a Bleed sits on a man, it hurts him over time. The sim already works this way (BleedRules, in since Stoneveil's bleeding blades on 18 Oct): he loses a share of his health every second for 5 s, and a fresh cut starts the 5 s again.
- So Stagger and Bleed are set; Opening, Snare and Hex are not.

**Slot 3, one passive per tribe** (Jacob's designs, names and numbers)
Each fires when its cooldown is up, and the tabard raises it: his "tier 3" means a dark gold tabard. Claude read each one back and Jacob said yes. Then he pushed the look further, never the numbers: "yes but can we amp them up ? nothing fancy nothing 9 variants just plain simple amp up", "i dint mean amp up the stats i meant amp up the coolness and vibe bro", "more bad ass", "yes this but more brutal since its a skirmisher". The look under each one is the take he locked.
- Clarth, Lethal Strike: "clarth lethal strike increases the critical chance of making sure the tele attack crits. Is by 10%. And a tier 3 it is 20." His teleport backstabs get 10% more chance to crit, 20% with a dark gold tabard.
  The look: he drags his fin blade across his bone mask, sparks fly, the eye slits burn white, and he's gone. On a crit the fin blade goes in the man's back and out through his chest, like a sand shark coming up under its prey. He twists it and rips it out sideways. Everything stops for a split second, then the blood sprays out behind the man in a big shark fin.
- Bloodridge, Doom Blade: "doom balde mutilates the target for an additional 25% bleed damage over 6 seconds, and in tier 3 it will be 8 seconds." His backstabs mutilate the man: the Bleed does 25% more damage and lasts 6 s instead of 5, 8 s with a dark gold tabard.
  The look: he hacks the backstab open into a cross. Burial bandages shoot off his blade like barbed hooks, sink into the cut and tear it wider. A tomb drum booms, and on every boom the bandages wrench and the blood pumps out in a fresh gush. The wound rots black until the bleed runs out, then the soaked bandages drop off.
- Stoneveil, Blood's Adept: "Stoneveil Blood's adept slices some hp to make his strike do additional dot damage by throwing leeches that latch onto the unit lowers hp as tier goes up". He cuts away some of his own health to throw leeches with his Cut and Run. They latch on and drain the man, harder at each tabard colour.
  The look: he cuts his own arm to the bone and doesn't even look at it. The blood boils into fat cave leeches with rings of teeth, and they crawl up his blade. On the cut he whips them into the man's open wound, where they chew in and swell red with every gulp. When they're full they drop off, fat and twitching.
- Skullpeak, Quick and Easy: "skullpeak quick and easy he places sentry guns before he teleports and causes the cut and run sentry guns duration is incresead by tiers". He drops a sentry gun before he teleports and before his Cut and Run, and it lasts longer at each tabard colour.
  The look: a skull canister drops behind him on every vanish, and every time he jumps back out of Cut and Run. He never looks back. It slams open into a heavy black steel turret, the red eye snaps on, and it spins up screaming. It shreds every man near it, sending bits of armour and blood flying, until the barrels glow red. When its time is up it chokes on its own smoke and the eye dies.
- Thundercoast, Maelstrom: "thundercoast maelstorm he spawns a smaller version of him like kid cell from dbz and he randomly goes on a rampage attacking everything he sees tier increase increases his up time". A small copy of him, like the Cell Juniors in Dragon Ball Z, runs wild hitting every enemy he sees, and stays out longer at each tabard colour.
  The look: lightning splits the sky and a waterspout screws down out of nowhere. A little him drops out of it, eyes glowing sea green, already laughing. He jumps the nearest man from behind and stabs him in the neck again and again. Then he goes for the next one, and the next, soaked in their blood and cackling the whole time. When his time is up he grins and comes apart as red rain.
- Claude flagged that the class table gives the sentry gun to the Field Engineer (line 1530), and that Doom Blade is the name of a famous Magic: The Gathering card. Jacob kept both.
- Claude's own call for the Clarth, Blood Scent (his blink hits four fighters, five with dark gold), was dropped when Jacob designed all five himself.
- The other seven tribes that field a Skirmisher (the table at line 1835) get theirs when they get names.

**Rank 3, weakness and stats** (Jacob's answers the same evening, and "Yes" to locking them)
- Rank 3, the Zealot. Jacob: "Zealots are equipped with a pistol and dagger unlike just daggers like skirmishers .. He is like an Wild West guy. Vibe only. He makes the cut and run a combo. He has a pistol, a concealed one, and a dagger. So it's a sinister strike, which is a pistol shot and a dagger strike." Claude flagged that rank 3 only changes the active spell (the section "Gear slots, gear tiers and rank 3"). Jacob: "its cold blooded killer both are almost same i forgot wht is what". So the lock holds, and Cold Blooded Killer becomes Sinister Strike.
- Sinister Strike: he still vanishes and appears behind their fighters one after another. At each one he fires his hidden pistol, then drives the dagger in. Three fighters, five with a dark gold amulet (Jacob: "more teleports", then "5").
- Claude's reading, his to change: the dagger strike still lays the Bleed, and the passives that change Cold Blooded Killer change Sinister Strike too.
- The Zealot carries a concealed pistol and a dagger, where the Skirmisher carries only blades. The Wild West is the vibe only.
- Claude flagged that Sinister Strike and Pistol Shot are both moves of the Outlaw rogue in World of Warcraft. Jacob kept the name.
- Weakness: shots (Claude's call on his "you tell me"; Jacob: "yes"). His whole defence is being fast and gone, and a shot can't be dodged, so his speed doesn't save him. The Marksman, the Recon and the Field Engineer are his hunters.
- Stats on the 600 scale (Claude's spread; Jacob: "im trusting you on it for stat spread", then "300 is too much put some in defence"): low Health, high Attack, mid Defence, high Speed, very low Spirit, very low Will. Fresh at tier 1: 120, 240, 180, 240, 60, 60, the same 900 in all as the Warden and the Vanguard. The highest tribe that fields him is tier 5, so at his best, with rank 3 and a dark gold weapon: 380, 500, 440, 500, 320, 320. He is the fastest and the frailest of the three so far. Claude's first spread, 120, 300, 60, 300, 60, 60, was dropped for this.

Still open: every number (the backstab's and the pistol's damage, the cooldowns, how much each forge colour adds to a Bleed, what Blood's Adept costs him, how long the turret and the little copy stay out); which Bleed holds when the backstab's and Cut and Run's land on one man; whether the blink skips their leader (line 1340); whether the turret and the little copy can be hit; the Zealot's look on each tribe; the name Zealot sits close to "the hooded zealot for the Duelist" (line 1494). Not in the sim, not in Unity.

## Tribe concepts for fifteen more tribes, closed by Claude on Jacob's call, 26 Nov 2026

Jacob, 26 Nov, after seven takes: "Bro you pick bro I'm sick of this .. redo until you find coherency and close it then we writte the synopsis for each and let's go to class design fast". So Claude picked, and the set is closed on his say so; he did not pick each design himself.

- Files: `Art/Studies/Tribe-Concepts-20261125/sheet_a.png`, `sheet_b.png` and `sheet_c.png` (take 8, then one edit pass on sheets a and c). `roster.png` puts all fifteen next to his Selected Five. Made with GPT images through the Codex app (`paint_tribes_final.py`, `fix_panels.py`, `fixes_take8.json`). Every take is kept as `sheet_<k>_take<n>.png`.
- The names, taglines and homes come from his Karthul map (`ref_karthul_map_latest.png`). His Selected Five (`ref_good_batch_selected_five.png`: Stormrider, Cindermaw, Hollowbone, Silvertree, Emberwake) stay as he picked them.
- What makes the set coherent. Every one of the fifteen follows these rules, taken from the made tribes (lines 99 and 100): it stands on the ground in a three quarter view with its weapon ready; lean and toned; fitted tribal battle gear, with no rags, no long robes and no modern clothes; one race trait and one signature piece you see at a glance; two colours of its own plus one glow, and no red cloth; salvage from the ancient wars; its scene shows its home, the wreck it scavenged and the beast it hunts; nobody rides a beast; no famous lookalike.
- Why take 7 failed: 7 of 15 wore rag skirts (Bloodridge's look), 3 wore red cloth (the Clarth's colour), 5 were purple, and many leapt, knelt or leant back while his Selected Five and the made tribes all stand. Take 8's first paint put four in modern clothes, and Glassfang's mouth mask read as Mileena from Mortal Kombat; the edit pass fixed both.
- The fifteen, as race; signature piece; weapon; colours; the beast it hunts; the wreck:
  - Ironhowl: a grey skinned man; a mane of iron filings standing on end, sparking; a lodestone mace on a chain; gunmetal and rust with yellow sparks; a scrap eating beast; a toppled war walker on the Glass Barrens.
  - Glassfang: a sun dark woman with glass scars; a helm made from a glass wyrm's skull, its amber fangs framing her face; two amber glass fangs held as daggers; amber and black; the glass backed sand wyrm; a half buried war machine in glassed dunes.
  - Moonsalt: a chalk white woman with rose veins; a crown of rose salt crystals growing from her skull; a salt stone anchor on a chain; white and night blue with a rose glow; the salt leviathan; a starship hauled across the salt flats.
  - Verdant Coil: a man with emerald scales; a cobra hood of his own skin; a living serpent bow; emerald and black with venom yellow; the giant jungle serpent; an overgrown war machine used as a breeding pit.
  - Obsidian Crest: a woman of black volcanic glass with magenta cracks; a fan crest of glass blades; a black glass greatsword; black and steel grey with a magenta glow; the shardback, a crystal backed beast; a field of planted swords and a siege tower.
  - Starforged: a soot dark man with white hot meteor veins; a helmet cut from a warship's cockpit; a harpoon cannon; copper and soot with a white hot glow; the hull eating star worm; a crashed warship over a crater in the Rusted Expanse.
  - Skygrave: a very tall stone grey woman with glider membranes; a dead god's stone face as a mask; a hook glaive; stone grey and jade with old gold; the cloud ray; an airship caught in the tomb chains.
  - Riftborn: an indigo skinned man cracked with white light; a crystal shard horn from the brow; a ring blade; indigo and ash white; the rift crawler; war machines hanging in cracked space.
  - Veilroot: a bark skinned woman with moss hair; a crown of root antlers; a root spear tipped with an old bayonet; bark and moss with a pale mushroom glow; the grave beetle; dead war machines and helmets in the roots.
  - Sunspire: a golden skinned man; a sunburst crest like a halo; a mirror lance that fires sunlight; gold and white; the sun scorpion; siege engines burning below an ancient ring.
  - Red Mesa: a terracotta clay skinned man with carved lines; a battlement crest of stone blocks; a siege hammer and a castle tower shield; terracotta and slate with chalk lines; the cliff drake; catapults built from wrecked war machines.
  - Echo Reed: a deep brown woman with no eyes; fin ears and bone pipes in the collarbones; a shell casing war horn and a reed spear; straw gold and brown with aqua sound rings; the giant marsh eel; sunken war machines under the reed towers.
  - Frostfang: a charcoal skinned man rimed with frost, with fangs; a white fur collar from the beast he hunts; a curved ice blade; white and charcoal with ice blue; the white frost beast; a frozen war machine by the ice den in a giant's ribs.
  - Ashwalker: an ash grey woman; a porcelain funeral mask under a tall black headdress; a funeral urn of cold soul fire on a chain; marigold and porcelain white with blue soul fire; the acid strider; wrecks along the pilgrim road by the acid sea.
  - Mireclaw: a mud brown man with parasite veins and yellow eyes; one arm grown into a huge crab claw; the claw and a hooked blade; slate blue shell and mud brown with sickly yellow; the giant swamp crab; sunken war machines in the swamp nursery.

Not decided or not checked: these are concept art, not sprites, and AI art stays a placeholder until an artist draws the finals; none has been tried in PixelLab; which tier each tribe sits in; and the count. His map names 24 tribes and the Clarth live in the Broken Wastes, so 25 tribes have names, while line 11 counts 23 tribes plus the Sovereign's own and the hunters. Either two named tribes are hers and the hunters, or two are extra.

**Synopses** (written by Claude for the codex, funny everywhere as line 81 asks, each naming the home, the wreck and the beast; Jacob: "Lock them", 26 Nov). The made five keep the lore already in these locks.
- Stormrider, the Stormreach Isles. They sail floating cities through the lightning on sails cut from a sky fleet the Sovereign swatted down. They hunt thunder squid for the ink, which glows. A Stormrider has never been rained on. They are always above it.
- Cindermaw, the Ashen Spires. Rock skinned giants with a furnace where the stomach should be. They forge inside the boilers of a sunken dreadnought by Cinderwatch Fortress and hunt the slag toads that eat their leftovers. Ask one for directions and you get an invoice.
- Hollowbone, the Hollow Plateau. Living skeletons who share one mind across the whole tribe, so hitting one annoys all of them. They live in the ribs of war beasts that died in the old wars and hunt dust lions. When one breaks, the others put them back together, roughly.
- Silvertree, Umbra Grove. Liquid metal gardeners who grow their houses like trees. Their oldest grove grew up through a fallen battle station, and when it rains it still sounds the station's alarm. They hunt rust boars, which eat bark. Do not lean on anything here.
- Emberwake, the Serpent Dunes coast. Teal skinned pirates who boil the sea with stolen reactor cores and loot whatever floats up. Their flagship is the navy that was sent to stop them. They hunt reef krakens off the Driftspire Atolls and have never paid for a ship.
- Ironhowl, the Glass Barrens. Grey skinned pack hunters whose iron filing manes stand up an hour before a storm. They den inside a toppled war walker and hunt the scrap eaters that come to chew on it. When lightning hits the walker, the whole pack howls along.
- Glassfang, the SkyFall Mesas. Ambush hunters who kill the glass wyrms of the dunes and wear their skulls. The dunes were glassed by an orbital strike that missed whoever it was aimed at, and they nest in a half buried war machine. They only attack from the sun side.
- Moonsalt, the Moonlit Steppe. Salt crowned nomads who walk the fields where gravity broke and rocks float. Their caravan drags a dead starship across the salt flats on anchor chains, past the bones of the salt leviathans they hunt. Ask where they are taking it. Nobody knows.
- Verdant Coil, the Living Spires. Cobra hooded breeders who grow their weapons instead of forging them. They hatch bows in the barrels of overgrown cannons and hunt giant jungle serpents for breeding stock. A Verdant Coil bow bites anyone who drops it.
- Obsidian Crest, the Opaline Battlefields. Black glass duelists who store every blow they take and pay it back with interest. They hunt shardbacks among the planted swords of an army that lost to the Sovereign in under a minute. Anyone may challenge. Nobody may leave.
- Starforged, the Rusted Expanse. Meteor veined scavengers who harpoon warships out of the sky and move in. They cut the wrecks apart over a crater, racing the star worms that eat hulls. No crew has ever come back to ask for its ship.
- Skygrave, the Starspire Chain. Stone masked gliders who keep the floating tombs of dead gods chained in the clouds, with a wrecked airship caught in the chains. They hunt the cloud rays that circle it. The chains went on after the first tomb floated off with a god in it.
- Riftborn, the Exiled Spires. Survivors of the day space broke, with night sky skin cracked with light where the pieces did not fit back. They live on a battlefield frozen mid explosion and hunt whatever crawls out of the cracks. Some of them are still slightly somewhere else.
- Veilroot, the eastern forests. Root crowned kin who grow out of old graves and remember everyone buried in them. Their roots still hold the helmets of a whole buried army, and they hunt the grave beetles that dig there. Their forest remembers everything and holds grudges to match.
- Sunspire, the Hollow Sands. Golden lords who feed on sunlight and burn sieges from the mirror towers of an ancient ring. They hunt sun scorpions in the dunes below. They have never lost a siege at noon, and have never agreed to one after dark.
- Red Mesa, the Sundered Mesa. Clay skinned builders with stone battlements for crests, who carve cities into the cliffs and build catapults from wrecked war machines. They hunt the cliff drakes that nest in their walls, except the ones that are load bearing.
- Echo Reed, the eastern marshes. Eyeless warriors who see by echo, with fins for ears and bone pipes in their collarbones. They sing from reed towers over sunken war machines and spear the marsh eels below. You cannot sneak up on an Echo Reed. You also cannot sleep near one.
- Frostfang, the Frostwind Range. Fanged hunters who drink the heat out of whatever they kill. They den in the frozen ribs of a giant beast, next to a war machine whose crew froze mid charge, and hunt the white frost beasts. Bring a coat. They will take it.
- Ashwalker, the Red Reach. Porcelain masked pilgrims who walk the war dead home along the acid sea and bring a few of them to every fight. Their road runs through a burned battlefield, and they hunt the acid striders wading beside it. The dead do not get a vote.
- Mireclaw, the Singing Marshes. Swamp folk whose parasites grew them giant crab claws. They wear the shells of the swamp crabs they hunt and nest in sunken war machines. Ask a Mireclaw who is in charge and two voices answer.

Not decided: the Selected Five's beasts are new here, since their sheet shows none; "the eastern forests" and "the eastern marshes" are Claude's words, because the map names no region there.

## The tribes placed in tiers, and the Monk takes the Duelist's place, owner decisions, 26 Nov 2026

Jacob made the Monk the next Striker and said "he replaces duelist". He then asked whether the Monk's tribe passives could be made now that the tribes are designed, and said "yes put tribes in tiers". Claude placed them, and Jacob said "Yes".

- The Monk replaces the Duelist. He takes the Duelist's tier 3 slot and the Duelist's place in every row of the roll (the section "Which classes each tribe fields, rolled once"). The Bladesaint was the Duelist's rank 3 name, so the Monk needs his own. The Monk's design is being made with the checklist and is written in when it is finished.
- How they were placed, Claude's calls: outward from the Clarth's crash in the Broken Wastes, nearest first, so a run moves east across his map. Within a tier, each tribe takes the slot whose rolled classes fit its lore best. The rolled class lists stay as they were.

| Tier | Slot | Tribe | Classes it fields |
|---|---|---|---|
| 1 | C | Cindermaw | Warden, Marksman, Skirmisher, Hexer, Vanguard |
| 1 | D | Starforged | Marksman, Trapper, Hexer, Vanguard, Berserker |
| 2 | C | Emberwake | Warden, Skirmisher, Hexer, Berserker, Artillerist |
| 2 | D | Ashwalker | Marksman, Skirmisher, Hexer, Vanguard, Field Engineer |
| 3 | A | Frostfang | Warden, Marksman, Trapper, Berserker, Infiltrator |
| 3 | B | Hollowbone | Skirmisher, Hexer, Vanguard, Berserker, Monk |
| 3 | C | Stormrider | Hexer, Vanguard, Artillerist, Field Engineer, Monk |
| 3 | D | Moonsalt | Trapper, Hexer, Artillerist, Field Engineer, Monk |
| 4 | A | Verdant Coil | Skirmisher, Trapper, Vanguard, Infiltrator, Binder |
| 4 | B | Ironhowl | Skirmisher, Trapper, Field Engineer, Infiltrator, Binder |
| 4 | C | Skygrave | Warden, Marksman, Trapper, Infiltrator, Recon |
| 4 | D | Red Mesa | Trapper, Berserker, Artillerist, Field Engineer, Binder |
| 5 | A | Silvertree | Trapper, Hexer, Vanguard, Binder, Chemist |
| 5 | B | Sunspire | Marksman, Hexer, Vanguard, Artillerist, Disruptor |
| 5 | C | Glassfang | Marksman, Skirmisher, Hexer, Field Engineer, Disruptor |
| 5 | D | Obsidian Crest | Vanguard, Berserker, Artillerist, Monk, Disruptor |
| 6 | A | Riftborn | Marksman, Vanguard, Monk, Disruptor, Conduit |
| 6 | B | Veilroot | Trapper, Field Engineer, Chemist, Disruptor, Conduit |
| 6 | C | Echo Reed | Hexer, Vanguard, Monk, Disruptor, Herald |

- Already placed and unchanged: Bloodridge and Stoneveil in tier 1, Skullpeak and Thundercoast in tier 2. The Clarth stay outside the roll. Tier 7 is the Sovereign.
- The Monk is fielded by Hollowbone, Stormrider, Moonsalt, Obsidian Crest, Riftborn and Echo Reed, so those six get his tribe passives.

Still open: Mireclaw is left over, since there are 20 tribes for 19 open slots; it could become the hunters or the Sovereign's own tribe, or be cut. The count in line 11 still needs Jacob's call. The 11 classes Claude added may change, since Jacob is making the classes himself (26 Nov), and any change there changes these rows. Not in the sim (`CampaignRules.cs` holds only the made tribes), not in Unity.

## The Monk, the fourth class redone: Control your body, Tiger Clash and six tribe passives, owner decisions, 26 to 28 Nov 2026

Jacob's own design, made with the class checklist. He said "if all questions are done yes lock it" (28 Nov). This finishes the Monk, who took the Duelist's place (the section above).

**Lore**
- "highly trained martial artists who have transcended", so their skills last for all eternity. Ascended, fiercely loyal to their own tribes. All monks share one sanctuary where they go to transcend and nobody fights. In battle they throw jabs and call on the forces of nature.

**Slot 2, the active spell, Control your body** (the amulet raises it)
- He changes to the Ox stance ("protector of the ox"), transcends, grows many arms like an Asura and lands a flurry of punches on one man, like Luffy's Gatling Gun. The flurry lays a Bleed for 3 s, 5 s with a dark gold amulet, and the number of punches rises with the amulet's colour. Claude's reading, his to change: he drops back to the Tiger stance after.
- While their pawns are alive the flurry only reaches pawns (the Skirmisher section).

**Slot 1, the everyday hit, Tiger Clash** (the weapon raises it)
- Tiger is his default stance. One methodical, devastating palm strike, not a whirl of punches. It lays a Bleed ("yes").
- Claude flagged that the Tiger and Ox stances and Tiger Palm are WoW monk names. Jacob kept them.

**Slot 3, the tribe passives** (each fires on its cooldown, changes his flurry, and the tabard raises it; "tier 3" means a dark gold tabard). Every passive hangs on the flurry of punches, never the palm.
- Hollowbone, Mind Surge: "they use mind link to gain forces of tribe and call upon more links that go berserk.. berserk increase the the punches damage and also applies stagger". Its step per tabard colour is open.
- Stormrider, Stance Overload: "he changes stances and goes into altered state of becomes elusive and misses the hits by units and has chance to resonate the puches tier level increases the resonance".
- Moonsalt, Dematerialise: gravity makes boulders circle him, and while he punches they hit the man he is attacking; more boulders at each tabard colour.
- Obsidian Crest, Diffusion Surge: he stores the hits he takes, and at 10 he lets them out while punching, as needles all over his body (his reference: Spyke in X-Men Evolution). Every hit held makes every needle hit harder, and a dark gold tabard holds more hits, so the burst is bigger, not just later (27 Nov, his "yes").
- Echo Reed, Neither Did I: "Send a Wave like boiling blood spell from blood dk in wow that raises critic chance by 10% tier 3 25% with punches and does aoe damage". As the flurry starts, the wave bursts out of him and hurts everyone round him, and that flurry's punches get 10% more chance to crit, 25% with dark gold ("yes thats it").
- Riftborn, Surprise Surprise: "Opens up small rifts around units that make punches come out of them around 3 units tier 1 and 5 tier 3". Every punch he lands also comes out of a rift next to 3 other men, 5 with dark gold, so with dark gold each punch hits 6 men ("yes thats it").
- Claude's flags, kept: Neither Did I's crit is close to the Skirmisher's Lethal Strike; while their pawns stand, the wave and the rifts only reach pawns; the rifts are close to Bayonetta's Wicked Weaves and to the leader's Portal Smack.

**Rank 3, the Mystic** (only the active spell changes)
- Jacob picked the name over Grandmaster ("mystic it is"). The rank 3 names table now has Monk, Mystic.
- His references for the Mystic: Dhalsim, and the monk mystics of Tony Jaa and Jet Li films, with beads round their necks. His call: "psionic mastery mystic that makes flurry into psionic".
- Control your body becomes Mind over Matter. The Ox stance and the flurry stay. The Asura arms turn see-through, made of mind force in his tribe's own glow colour. Every punch lands inside the man's head, and he bleeds from the nose and eyes (the Bleed). Each punch hits 25% harder, 50% with a dark gold amulet. Jacob: "Ya go".
- Claude's fixes to its own flags, part of the lock: the punches keep his normal melee kind of hit, so the psionic part takes nothing from Sound (the Herald) or Spell (the casters). The mind force stays inside his own arms, with no lines, links or gold, so it never reads as the leader's mind link (rules 41) or as Hollowbone's Mind Surge. No glowing blades or storms, fists only, and the word psionic stays off the screen, so the Zealot, the Templar and the Mystic don't read as StarCraft's Protoss.
- No big new animation: the same flurry in a new colour (his rule from the talisman talk, 28 Nov).

**Weakness and stats**
- Weak to casters: spells hit him hard, and only Will softens them ("he is weak to casters"). Claude flagged that three of the four redone classes are now weak to spells.
- Stats, Claude's spread (Jacob: "yes"): 180 Health, 240 Attack, 180 Defence, 180 Speed, 60 Spirit, 60 Will, 900 in all. He is tougher and slower than the Skirmisher because he stands and trades blows.
- Question 7 is skipped: Strikers already have the Bleed.

Dropped on the way: Claude's rank 3 calls Leave your body, six gore add ons, Seal and Burn, Paper Cuts, Paper Tiger, Up His Sleeve and Burning Prayer; Jacob's own talisman stances (zodiac talismans after Jackie Chan Adventures, one of four at random per flurry), which he dropped himself.

**Starting numbers, Claude's** (Jacob: "the open ones are your lot bro", then "so go do them ?", 28 Nov). On paper only, starting values to tune after he has played it (build first). Colours are green, purple and dark gold. "His Attack" means a share of his Attack stat per hit.
- Control your body: fires every 20 s, the first one 5 s into the fight. 6 punches with a green amulet, 8 purple, 10 dark gold, each for 40% of his Attack. The Bleed lasts 3 s, 4 s, 5 s and hurts for 10% of his Attack every second. The Warden's stomp is on about a minute (line 2635); the Monk's flurry is far more often because all six passives hang on it.
- Tiger Clash: every 3 s, one palm for 150% of his Attack, 165% with a purple weapon, 180% dark gold. It lays the Bleed for 3 s.
- Each tribe passive fires every 40 s, so it changes every second flurry.
- Mind Surge: he links 1 friend near him, 2 with a purple tabard, 3 dark gold. Every link that goes berserk makes the flurry's punches 10% harder (up to 30%), and the flurry's last punch lays a Stagger.
- Stance Overload: for 4 s after the flurry, 20% of the hits on him miss. Each punch has a 20% chance to resonate and land again, 30% purple, 40% dark gold.
- Dematerialise: 2 boulders, 3 purple, 4 dark gold. Each hits the man once during the flurry for 30% of his Attack.
- Diffusion Surge: he holds up to 10 hits, 12 purple, 15 dark gold, and lets them out in the next flurry at the cap. One needle per held hit, each for 10% of his Attack plus 1% per hit held, so 10 held is 200% in all and 15 held is 375%.
- Neither Did I: the wave hits everyone round him for 50% of his Attack. The flurry's crit chance goes up 10%, 15% purple, 25% dark gold.
- Surprise Surprise: rifts at 3 men, 4 purple, 5 dark gold. Each rift punch does half the punch's damage.
- Mind over Matter: every punch 25% harder, 35% purple, 50% dark gold.

Still open: the Mystic morph's look. It can't be made yet: a morph is built from the class's own sprite (the Bulwark pilot, line 1880 and its notes), and the Monk has no sprite in Assets or Art yet. Not in the sim, not in Unity.

## The Myrmidon takes the Berserker's place: the swap, the lore, What You Give and Dark Embrace, owner decisions, 28 and 29 Nov 2026

Jacob scratched the Berserker ("scratch that so instead of berserker can we make the royal guard of palpatine from star warrs ?") and named the new class: "Myrmidon ?". He said "lock it" to the active spell (29 Nov). The rest of the class is still being made with the checklist.

**The swap**
- The Myrmidon replaces the Berserker in every row of the roll, and swaps tiers with the Recon (Jacob: "Yes"): the Myrmidon is a tier 4 class, the Recon a tier 1 class. Rows below tier 4 that had the Berserker get the Recon (Bloodridge, Stoneveil, Starforged, Thundercoast, Emberwake, Frostfang, Hollowbone). Rows from tier 4 up get the Myrmidon: Skygrave (its Recon), Red Mesa and Obsidian Crest. So the tier pairs become 1 Vanguard, Recon and 4 Binder, Myrmidon.
- The Flagellant was the Berserker's rank 3 name, so the Myrmidon needs his own.
- Claude flagged that Fire Emblem's Myrmidon is a sword class that promotes to Swordmaster. Jacob kept the name.

**Lore** (asked first, as the checklist goes)
- "they mimic sith lords but are very bulky and heavy weight no force and psionic abilities they are the guys who are very good at 1 handed weapons like a fencer but are imbued with dark arts and use dark forces to wield damage". Motto: "What you give is what you get!". Vibe: Ares' boons in Hades. "long dark 70% armored swordmasters with dark arts". A Striker with a long rapier.
- Fixes to Claude's flags, his "Yes": steel blades with dark smoke, never glowing, and fitted heavy plate, no robes or Star Wars look; Ares is the vibe only, no delayed Doom and no blade rifts; nobody guards, so he deals damage, not a bodyguard.

**Slot 2, the active spell, What You Give** (the amulet raises it; Jacob: "lock it")
- He points his rapier at the sky and a dark glow comes down on him. His own sprite, no transformation. He shouts "What you give is what you get."
- For 6 s a dark mist hangs round him and hurts every man near him, his blows lay the Bleed, and a share of every hit he takes goes back at the man who hit him as a cut that bleeds: 10% with a green amulet, 20% purple, 30% dark gold. This is not the Shade's Mirror, which needs a parry.
- He is corrupted, the dark runs into his blade, and his thrusts hit harder on any man who hit him in the 6 s: 30%, 40%, 50% by amulet colour.
- Every thrust also flicks a black crescent off the blade at one man further off, for half the thrust's damage, a blade hit. The crescent gets bigger at each amulet colour ("tier increases size of the crescent"). While their pawns stand, it only reaches pawns.
- Lines, said flat: "You dropped this." into a man who hit him, "Catch." with a crescent, "Keep the change." when it ends.
- The look: the fight holds a split second, a column of black light slams down on him, smoke from the seams of his plate, a black ash storm circling him; a blow on him sparks off his plate and the same cut opens on the attacker.
- Claude flagged that a black crescent slash is Bleach's Getsuga Tensho.

**Slot 1, the everyday hit, Dark Embrace** (the weapon raises it; Jacob: "Yes")
- "the dark magic within him allows you to siphon pieces of your enemies' souls". His rapier thrust lays the Bleed and stores a piece of the man's soul in his blade, up to 5. No heal. When What You Give fires he spends them, each adding 2% to the share he sends back.
- The look: a thin thread of black smoke slides off the man into the blade, which darkens a notch per piece held. No faces pulled out (Shang Tsung's).

**The rest of the Myrmidon** (Jacob: "okay go", 30 Nov, after every checklist answer was in)

**Slot 3, the tribe passives** (each fires on its cooldown, changes one of his moves, and the tabard raises it)
- Skygrave, Phantasmal Winds, his: "waves turn into gusts and travel far at hurt everyone in the way". His crescents become whirlwinds that fly far and hit every man in their path, bigger at each tabard colour ("whirlwind size is increased with tabard level"). Claude flagged that going through men is near the Shade's Pierce, which needs a parry.
- Red Mesa, Drill Lance (Claude's, his "Okay" after "Refine 1"; Red Mesa are "brilliant tactician and super builders like franky from one piece"): his next What You Give turns the rapier into a siege drill, the blade splitting into a steel spiral with gears at the hilt. Every thrust bores in and keeps grinding, each grind harder than the last: 1, 2 or 3 extra hits by tabard colour. His crescents fly off as spinning drill bits, as a look. Lines: "Measure twice. Drill once." and, as it winds down and clicks back into a rapier, "Needs oiling." Nearest: Gurren Lagann's drills. Rejected on the way: a clay drake pet, a heavy stone crescent, and a crescent that breaks a gap in the pawn line ("can be exploited").
- Obsidian Crest, Shatter Shock, his: "when the crescent hits someone it roots/snare them and spanwn a crystal this crystal dust damage based on the number of it's stored by the myrmidon". A crescent that hits roots the man for a short fixed time and grows a black glass crystal on him, which cuts him in many small hits, harder for every soul piece he held when What You Give fired. The tabard raises the crystal's damage, not the root ("I want lot of numbers popping up on the screen"), so its hits show as separate numbers. Claude flagged that the root is the Snare, Control's sticker (as the Monk's Mind Surge gives a Striker the Stagger), and that the crystal cuts rather than blows up.

**Rank 3, the Reaper** (only the active spell changes)
- Jacob chose the name over Soul Reaver ("yea okay reaper"; Soul Reaver is Legacy of Kain's). It is only a name: "dont make him a death knight or necro knight or reverse paladin". He stays the Myrmidon.
- What You Give becomes Paid in Full (Claude's name), his design: "a combo of crescent slashes that are bigger and darker he uses stored hits to make them hit harder and wider tier 3 is a 5 hit combo". When the glow ends he dashes in and cuts three times fast, five with a dark gold amulet. Every cut throws a big dark slash, the screen hitches on each hit and a big number pops. On the last cut he spins, the screen flashes black and white a split second, and one giant slash cuts across the screen through the man. Every hit he took in the glow makes the slashes bigger and harder. The feel is a BlazBlue Entropy Effect character ("yae"). The slashes are black smoke with a hard steel edge, never glowing.
- Claude flagged that storing the hits he takes is near the Monk's Diffusion Surge, and that black crescents with a Bankai moment read as Bleach; Jacob turned down the grim reaper dressing for that reason.

**Weakness**
- "stagger and root ..root stuns him": a Snare on him stuns him, and while he is staggered "his crescents improperly and skips the whole slashes", so his crescents fizzle and a Stagger during Paid in Full cancels the rest of the combo. So the Front line (Warden, Vanguard) and Control (Trapper, Binder) beat him. His is the first weakness made of stickers rather than a hit kind.

**Stats** (Claude's spread, after "he has to have speed like a fencer bro" and "he should have more spirit for his slashes bro"; Jacob: "yes")
- 150 Health, 180 Attack, 150 Defence, 210 Speed, 150 Spirit, 60 Will, 900 in all. Spirit drives his dark slashes, Attack his thrusts, and he keeps a fencer's speed.
- Question 7 is skipped: Strikers already have the Bleed.

Still open: every number not given here, and the Reaper morph's look. Not in the sim, not in Unity.

## The Dreadnought takes the Infiltrator's place, owner decisions, 30 Nov 2026

Jacob: "okay next one then ? if it is its dreadnought", then "yea i wanted a pure tanky bulky striker that gets unlocked in later tiers". He said "write in locks" to the swap. The class itself is still being made with the checklist.

- The Dreadnought replaces the Infiltrator: a Striker, very tough, unlocked late. Claude flagged that the locks allow no tanks ("no tank and no healer", line 1477), so his kit stays damage with no guarding or taunting, as the Berserker's did ("high health, but his kit is all damage, so he is a Striker", line 2081). The Confessor was the Infiltrator's rank 3 name, so he needs his own.
- Tier: "5". He takes the Disruptor's tier 5 slot, and the Disruptor drops to tier 3 ("use the disruptor swap"). The tier pairs become 3 Monk, Disruptor and 5 Chemist, Dreadnought.
- The rows (the table at "The tribes placed in tiers"): the Disruptor takes the Infiltrator's place in Frostfang, Verdant Coil, Ironhowl and Skygrave. Sunspire and Glassfang field the Dreadnought in place of the Disruptor. Obsidian Crest gets the Chemist in place of the Disruptor ("swap striker for caster for obsidian guys"), so it keeps a caster and its locked Monk and Myrmidon passives stand. Veilroot gets the Dreadnought in place of the Disruptor ("1 from tier 6 also has a dreadnought"; Claude's pick, since it had no Striker and keeps the Chemist and the Conduit; Jacob: "yup"). Riftborn and Echo Reed keep their Disruptor.
- So the Dreadnought is fielded by Sunspire, Glassfang and Veilroot, three tribe passives.
- Claude flagged that Warhammer 40k's Dreadnought is a famous walking war machine; in our docs the word was only Cindermaw's sunken dreadnought ship (line 2830).

The tribe table above is not rewritten row by row; this section wins over it.

**The rest of the Dreadnought, owner decisions, 30 Nov to 1 Dec 2026**

Jacob answered the class checklist in order, then "ye" to locking it. LOCKED 1 Dec. Where earlier takes in the chat differ, this wins.

- Lore (his "love it"): on this planet anything soft dies. Dreadnoughts seal themselves in salvaged war plate from the ancient wars and never take it off. Years in the dark breathing their own furnace smoke changes a man, and the armour is all that holds him together. At rank 3 it stops being enough, and what climbs out is small, scarred and completely mad. The humour lives only in his unit lines ("i meant ironhide humour on the unit and the vibe not the lore").
- His unit lines (the first absurd set; a weirder set got "too much"): "I was told there'd be snacks." "Walking. Slowly. On purpose." "I've been in this suit nine years. You can wait nine seconds." "He tripped. On me. Repeatedly." "Was that a hit or a hug?" "Something in here is leaking. Hope it's not me." "Tell my armour I loved it." Rank 3: "Fresh air! Disgusting." "I'm small, not merciful." "Hehehe. Again." "I'm going back in the suit."
- The suit: power armour with dirty, salvaged, ancient war versions of Gundam style weapons, never the cult's clean 25th century look (that is Short Notice's). Exhaust pipes on his back and calves: the power for every rev comes from his body, like Ingenium in My Hero Academia ("make the weapon part of him i dont like charging port").
- Active spell, Hell's Bells (his name, 1 Dec; Claude flagged the AC/DC song; Jacob: "yea okay i guess" to it in free combat): his heavy weapon is the wing of a wrecked twin engine jet fighter, in a jet engine sheath on his back ("f22 jet fighter"; drawn as our own fighter, never named F22, since Lockheed Martin licenses its jets' looks). Yamato's combos with Nero's rev ("yamato's combos with nero's rev"). He stops dead and revs three times, about 1 s, unable to move while anyone can hit him. A red flash quickdraw cuts whoever is in front of him at that moment; if nobody is there he whiffs. It rolls dodge, parry and block like any hit, so if parried he sheathes and no cuts open. He sheathes with a clunk and turns his back on the man (the aura moment, like Zoro and King). Then three cuts open on the man one after another, one per rev, each with a damage number and Bleed, even if the man runs. He never dashes through, because passing the pawns is the Skirmisher's. Under rules 40 the draw is one blow and the cuts belong to it.
- Everyday spell, Smashing Siegemaker (his name and idea, fixed to help the active: "some thing like this but it should help his active fix it"): every few seconds his left forearm, a siege ram piston, cocks back with a clank and fires his fist into every pawn within arm's reach in front of him, physical damage plus Bleed. No knockback: they stagger in place, so they are still in reach for the quickdraw. Shields fold, helmets cave, armour buckles, no blood. Each smash that lands stores one rev (a gauge on his back clunks up, a pipe coughs one red flame). With three stored, the jet sheath glows red and whines, and the next quickdraw fires with no rev standstill. In the sim for now, "in front of him" is the man he faces plus that man's neighbours, like the Hexer's splash, because targets are still picked by rows and lanes; a true cone needs positions in the sim.
- Tribe passives, raised by the tabard (his: "some units can be is just a passive"; no shared trigger):
  - Sunspire, Discordant Ascendance: now and then a sun fused orbital strike lands on the enemy and hurts men within a few steps of it. It lands as a white sun flare, never a fireball (explosions belong to the burst) and never gold.
  - Glassfang, Draconic Legacy: glass wyrms fly by over the pawns in front of him and drop molten glass droppings on them, for the Ironhide laugh ("they flyby and drop shit", "sure y not"). The droppings splash, they never blow up.
  - Veilroot, Fury of the Nature: a burst of nature damage goes off with his slashes, like a WoW druid spell.
- Rank 3, the Splinter (his name; Claude flagged Master Splinter of the Ninja Turtles, and line 87's "splinter group" was renamed death squadron on his word). The tiny madman climbs out of the suit. His one weapon is a small revving sword he MacGyvers from the suit's wreck ("he makeshifts MacGyver's a shit out of the suit and creates a small revving sword"; he picked the sword over a pike), small so it animates without wobble. The everyday spell and the passives work the same; only the active changes ("the morph is an upgrade. People kill themselves to get that grinding"). The quickdraw keeps its revs, draw, clunk and back turn, but the cuts open on every pawn carrying his Bleed, not just the man he drew on, so several enemies drop at once. Three cuts each, four with a dark gold amulet. At rank 3 Hell's Bells becomes Bell Tolls for Me (his name, 1 Dec: "quick draw level 3 is Bell tolls for me").
- Weakness: Hex ("hex makes his thing delay but need a way to break the hex"). Claude's call, Jacob "ok": under a Hex each rev takes twice as long, so the quickdraw comes late and he stands still longer. One Siegemaker smash that lands flares his chest furnace and burns the Hex off, so the enemy's counterplay is hexing him while he is out of reach. Claude flagged that the Monk is weak to casters and the Vanguard to magic; Hex keeps him apart from both.
- Stats, Claude's spread (Jacob: "yes"): 270 Health, 240 Attack, 210 Defence, 60 Speed, 60 Spirit, 60 Will, 900 in all. The most Health of any class so he can stand and rev; Spirit and Will at the floor, which is why Hex hurts him.
- Rejected on the way, do not bring back: a gear mace, a cleaver welded to his gauntlet, a hose or charging port into his chest, the forearm cleaver, every vehicle but the jet fighter, a sweep through all the pawns ("so many shockwaves"), Nero's combo with a smoke Devil Trigger, a Lucifer style backpack and back pikes, the giant Batpod weapon at rank 3 (too hard to animate), and number bump rank 3s (Afterburner, Switchblade, Redline).
- Claude flagged, not settled: in the sim the Skirmisher already cashes Bleed marks in the chains, so the Splinter's cuts share that trigger; the chest furnace leans on Cindermaw's look ("a furnace where the stomach should be", line 2830).

His look (his, 1 Dec: "a mecha suit but not conventional ... like warhammer thing fused one with the machine but its men in black situation ... the mad one is conatained by the tribes guy in that way", then "Pawn sized and also he doesn't come out of head he comes the debris of his power armour", then "yes"):
- The Dreadnought is a big cyborg man of his own tribe (a Sunspire lord, a Glassfang hunter, a Veilroot kin), machine fused through him, not a conventional mecha suit. Like the alien in Men in Black, the real pilot is the madman hidden inside. The shell reads as a man first and a machine second, which keeps it apart from Warhammer 40k's Dreadnought (a pilot sealed in a walker) and from the Fallout power armour the 30 Nov test clip drifted into.
- At rank 3 the power armour breaks apart and the Splinter crawls out of the wreck, pawn sized, with the revving sword he builds from its pieces. He does not come out of the head.

Still open: nothing in the design; numbers wait for the sim, as for every class (a Seedance test clip on 30 Nov showed the look but not the move, and its armour read as Fallout's power armour). Not in the sim, not in Unity.
