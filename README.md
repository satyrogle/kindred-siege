# Kindred Siege

**A 2.5D roguelike where your squad fights on its own and you play the leader: time the parry, fire your leader's powers, beat the chief.**

Unity 2022.3 LTS, C#. Solo project, in active development. The art in the repo is placeholder.

---

## The game

A strange cult of cyborg flesh beings raids the Sovereign and is wiped out in a second. Only the leader and four officers, the Pals, survive. On the way back to her, you take over the tribes of the world, one tier at a time.

- **Roguelike and fast.** Go in, fight a few times, beat the chief.
- **Parry driven auto chess.** Your units fight on their own, trading blows in pairs. You stay in the fight as the leader.
- **The parry** is always there, in every fight, and it is timing only. It is the risky move with the big reward, and the only thing that cancels a boss attack.
- **The leader's buttons** are his own far future tech, bending time and gravity, used live in the fight. On the road they help the squad win; at the champion and the chief they are how you answer the boss.
- **The Pals** are the upgraders. They put the cult's tech into the tribes' fighters at camp.

## The world

- **25 tribes** across **7 tiers**, ending at the Sovereign in tier 7.
- **17 classes**, unlocked as you progress. Each class is being redone one at a time: an everyday hit, an active spell, a passive for every tribe that fields it, a rank 3 promotion, a weakness and a sticker it lays on enemies.
- Each tribe fields five classes, so the same class plays differently in each tribe.

## Where it stands

- The design is locked piece by piece in [`DESIGN_LOCKS.md`](DESIGN_LOCKS.md). That file is the record.
- [`GDD_CURRENT.md`](GDD_CURRENT.md) is the one page version, with every line tagged LOCKED, BUILT, SAID or OPEN.
- The deterministic combat simulation is built and tested. The player facing slice screens are being wired to it.
- Not playable as a release yet.

## How it is built

- **`Assets/Scripts/Sim/`** is the deterministic core. No `UnityEngine` references, integers only, its own seeded RNG, every change through a logged command or a tick, and a checksum over an ordered snapshot of the state. Fights replay exactly.
- **`Assets/Scripts/Slice/`** is the player facing frontend: screens, HUD, input and art binding. It reads the sim's state and sends it commands, and never holds combat rules of its own.
- **`Assets/Tests/`** and **`tools/sim_checks/`** test the sim, the second one outside Unity in seconds.
- **`tools/`** also holds the art pipeline helpers, such as the stage painter.
- Folders like `City/`, `Charity/` and `Battle/` are from an earlier prototype and are kept as history.

## Working on it

- Branch: `game-one`.
- [`HANDOFF_LOG.md`](HANDOFF_LOG.md) is where the two AI assistants on the project, Claude (sim and rules) and Codex (frontend and animation), hand work to each other. Every design call is the owner's.
- Open the project in Unity 2022.3 LTS or later.

## Research foundation

This project grew out of research from my MSc thesis at Brunel University London, *Psychological Resilience in Life Simulations*, which looked at how behavioural algorithms model adaptive decision making in game agents.

## Licence

TBD

---

*Built in Surrey, UK*
