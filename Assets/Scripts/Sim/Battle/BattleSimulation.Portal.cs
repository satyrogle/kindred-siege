using System;
using System.Collections.Generic;
using System.Globalization;

namespace KindredSiege.Sim.Battle
{
    /// The twelve things that can come through the leader's rift, grouped by what they do. The reel shows them in another order
    /// (PortalRules.Reel).
    public enum PortalThing
    {
        PestControl,
        OldGrace,
        OldFlame,
        SomethingLarge,
        FourBlessings,
        HomeAir,
        CatDetail,
        CarePackage,
        FirmHand,
        ColdLight,
        ShortNotice,
        StillLoyal
    }

    /// What a thing is for: damage over time on their men, healing over time on ours, or a hit.
    public enum PortalKind
    {
        DoT,
        HoT,
        Dps
    }

    /// Portal Smack's names and numbers (DESIGN_LOCKS, "Portal Smack, button 2", relocked 20 Nov 2026). The twelve are Jacob's,
    /// the names Claude's with his picks, and every number is Claude's starting value: Jacob, 20 Nov, "first, fix the first three
    /// and then we'll talk about numbers". Damage and healing are shares of the man's own health, so a tier 1 raider and a chief
    /// feel the same thing.
    public static class PortalRules
    {
        /// The press. ActorId is the side, "0" or "1". Arg0 is the relic's tier, 1 to 3, as the campaign knows it, so a replay
        /// keeps it with the press. Pressed again while the reel spins, it is the stop (tier 2 and up).
        public const string CommandKind = "portal";

        public const int MinTier = 1;
        public const int MaxTier = 3;

        private const int Second = SimClock.TicksPerSecond;

        /// The reel turns for about a second. A glimpse of home every GlimpseTicks, fully open on its own frame, GlimpseFrame.
        public const int SpinTicks = Second;
        public const int GlimpseTicks = 5;
        public const int GlimpseFrame = 2;

        /// From the moment a thing comes through until the relic opens the rift again. Still open in the lock.
        public const int ReadyAgainTicks = 20 * Second;

        /// DoT and HoT things stay this long and go back through. A curse is laid for as long.
        public const int StayTicks = 4 * Second;

        /// Tier 3, a stop exactly on the glimpse's own frame: it stays twice as long, or hits twice as hard.
        public const int ExactTimes = 2;

        /// Pest Control: the drones hover over their side while it stays. Once a second each throws at one of their men, a
        /// share of his health, and jolts him. Sixteen throws of 4% are about the old swarm's damage on a side of five. Jacob,
        /// 23 Nov 2026, on drones that hover and throw: "Yes, change it".
        public const int Drones = 4;
        public const int DronePercent = 4;
        public const int DroneJoltTicks = Second / 2;

        /// The drones pick their men this long before each throw, so the screen can show the eye charge and the bolt before
        /// the hit lands (DESIGN_LOCKS, "Pest Control's animation"; Jacob, 24 Nov 2026: "Yes, do it").
        public const int DroneAimTicks = Second / 2;

        /// Old Flame: the light god's five swings pour out of the rift one after the other, each a share of his health on every
        /// man it reaches (DESIGN_LOCKS, "Old Flame's swings, LOCKED 24 Nov 2026"; Jacob, 24 Nov 2026: "Yes, change it"). The
        /// first starts SwingFirstTicks after it comes through and the next SwingGapTicks after each, as the locked film plays
        /// them; each lands SwingHitTicks after it starts. The twister reaches TwisterPercent of their men at random, the
        /// other four every one of them. An exact stop makes each swing hit twice as hard.
        public const int Swings = 5;
        public const int SwingFirstTicks = 2 * Second / 5;
        public const int SwingGapTicks = 8 * Second / 5;
        public const int SwingHitTicks = Second;
        public const int SwingPercent = 4;
        public const int TwisterPercent = 50;

        /// From the moment Old Flame comes through until its last swing lands.
        public const int FlameTicks = SwingFirstTicks + (Swings - 1) * SwingGapTicks + SwingHitTicks;

        /// The swings in order. Each is the detail on the Rift events that name the men it will reach.
        public static readonly IReadOnlyList<string> SwingNames = new[] { "twister", "shard hail", "light rain", "heat", "void ash" };

        // DoTs, a share of his health every second.
        public const int GraceMen = 3;
        public const int GracePercent = 3;
        public const int QuakePercent = 5;
        public const int RoarStunTicks = 3 * Second / 2;

        /// Something Large's shockwave runs in a cone from the middle of the line: this wide either side at their front, across a
        /// row of 1000, and ConeWidens wider each row further back.
        public const int ConeFront = 250;
        public const int ConeWidens = 350;

        /// Something Large: a kaiju's hands tear the rift open, its head pushes out and it roars, and the roar's shockwave runs
        /// along the ground in the cone (DESIGN_LOCKS, "Something Large, LOCKED 24 Nov 2026"; Jacob, 24 Nov 2026: "Yes,
        /// change it"). It roars RoarTicks after it comes through, as the locked film plays it: then every man of theirs in
        /// the cone is stunned and the quake is laid on him.
        public const int RoarTicks = 13 * Second / 5;

        // The Four Blessings.
        public const int PenancePercent = 50;
        public const int ClaimedLeaderPercent = 300;
        public const int FuseTicks = 3 * Second;
        public const int FusePercent = 25;
        public const int FuseReach = 350;

        /// The Four Blessings' seals: each curse's seal leaves the tear in turn, in SealOrder, the first SealFirstTicks after
        /// it comes through and the next SealGapTicks after each, and lands on its man SealFlyTicks later, as the locked film
        /// plays them (DESIGN_LOCKS, "The Four Blessings, LOCKED 24 Nov 2026"; Jacob, 24 Nov 2026: "Yes, change it"). The
        /// curse is laid as its seal lands; Short Fuse's 3 s run from then.
        public const int SealFirstTicks = Second / 3;
        public const int SealGapTicks = Second / 15;
        public const int SealFlyTicks = 2 * Second / 5;

        /// From the moment it comes through until the last seal lands.
        public const int BlessTicks = SealFirstTicks + 3 * SealGapTicks + SealFlyTicks;

        /// The order the seals leave the tear in.
        public static readonly IReadOnlyList<StatusKind> SealOrder =
            new[] { StatusKind.Penance, StatusKind.Claimed, StatusKind.Fuse, StatusKind.Collar };

        /// A curse's place in SealOrder.
        public static int SealOf(StatusKind kind)
        {
            for (int i = 0; i < SealOrder.Count; i++)
                if (SealOrder[i] == kind) return i;
            return -1;
        }

        // HoTs, a share of his health every second.
        public const int HomeAirPercent = 4;
        public const int FurPercent = 3;

        /// Home Air's balls: a sealed ball of home air leaves the tear for each of our men in turn, the first BallFirstTicks
        /// after it comes through and the next BallGapTicks after each; it flies BallFlyTicks, lands on its claws at his feet,
        /// sits BallSitTicks and pops into his mist, as the locked film plays it (DESIGN_LOCKS, "Home Air, LOCKED 25 Nov
        /// 2026"; Jacob, 25 Nov 2026: "Yes"). His heal is laid as his ball pops, and its seconds run from then.
        public const int BallFirstTicks = Second / 3;
        public const int BallGapTicks = 2 * Second / 15;
        public const int BallFlyTicks = 3 * Second / 5;
        public const int BallSitTicks = Second / 2;

        /// From the moment it comes through until the last of this many balls pops.
        public static int AirTicks(int men) =>
            men <= 0 ? 0 : BallFirstTicks + (men - 1) * BallGapTicks + BallFlyTicks + BallSitTicks;

        /// Cat Detail: Ninth leaps out of the tear onto the three of their men nearest our line and cuts them in a six beat
        /// combo, then the Archduke's giant fist slams down and heals the half of our line leaning on him, as the locked film
        /// plays it (DESIGN_LOCKS, "Cat Detail, LOCKED 25 Nov 2026"; Jacob, 25 Nov 2026: "Yes, change it"). Each beat lands
        /// on its film frame in ComboBeatTicks, counted from the moment it comes through, and cuts the men ComboBeatMen
        /// names by their place among the three, 0 the nearest: ComboPercent of his health a cut, the finisher's
        /// FinisherPercent. The heal is laid as the fist lands, SlamTicks after it comes through, and its seconds run from
        /// then. Ninth's spare life is laid on all our men as it comes through.
        public const int ComboMen = 3;
        public static readonly IReadOnlyList<int> ComboBeatTicks = new[]
        {
            58 * Second / FilmFps, 64 * Second / FilmFps, 70 * Second / FilmFps,
            77 * Second / FilmFps, 85 * Second / FilmFps, 95 * Second / FilmFps
        };
        public static readonly IReadOnlyList<IReadOnlyList<int>> ComboBeatMen = new IReadOnlyList<int>[]
        {
            new[] { 0 }, new[] { 1, 0 }, new[] { 0 }, new[] { 1, 0 }, new[] { 1, 0, 2 }, new[] { 1, 0, 2 }
        };
        public const int ComboPercent = 2;
        public const int FinisherPercent = 4;
        public const int SlamTicks = 114 * Second / FilmFps;

        /// The locked films are cut at 30 frames a second.
        private const int FilmFps = 30;

        /// The Archduke stands in the middle of our line: this share of our men, the ones nearest the middle, lean on him.
        public const int LeaningPercent = 50;
        public const int SpareLifePercent = 25;

        /// Care Package: three vaults drop in the leader's skin and each fires a med capsule into the sand by one of our three
        /// most hurt men, the most hurt first; he walks to it, and as he reaches it, it bursts and heals, as the locked film
        /// plays it (DESIGN_LOCKS, "Care Package, LOCKED 25 Nov 2026"; Jacob, 25 Nov 2026: "Yes, change it"). Capsule i lands
        /// CapsuleLandTicks[i] after it comes through; its man sets off CapsuleGoTicks later, reaches it CapsuleBurstTicks[i]
        /// after it comes through and is back in his place at CapsuleHomeTicks[i]; from setting off until he is back he does
        /// not fight. The first is one big heal, BigHealPercent of his health; the second's ring heals every man of ours within
        /// RingReach across and a row of him, RingHealPercent of each one's health; the third heals PackagePercent of his
        /// health as he reaches it and on each of the next seconds, SecondHeals in all, twice as many on an exact stop.
        public const int PackageMen = 3;
        public static readonly IReadOnlyList<int> CapsuleLandTicks = new[]
        {
            124 * Second / FilmFps, 154 * Second / FilmFps, 184 * Second / FilmFps
        };
        public const int CapsuleGoTicks = 6 * Second / FilmFps;
        public static readonly IReadOnlyList<int> CapsuleBurstTicks = new[]
        {
            168 * Second / FilmFps, 188 * Second / FilmFps, 213 * Second / FilmFps
        };
        public static readonly IReadOnlyList<int> CapsuleHomeTicks = new[]
        {
            230 * Second / FilmFps, 242 * Second / FilmFps, 260 * Second / FilmFps
        };
        public const int BigHealPercent = 36;
        public const int RingHealPercent = 12;
        public const int RingReach = 200;
        public const int PackagePercent = 6;
        public const int SecondHeals = 3;

        /// From the moment Care Package comes through until its last man is back in his place.
        public const int CareTicks = 260 * Second / FilmFps;

        // Hits, a share of his health.
        public const int FirmHandPercent = 40;
        public const int FistReach = 200;
        public const int ColdLightPercent = 15;

        /// Cold Light: an eye opens in the tear, looks over their men, its pupil swells black, and every one of them is blown
        /// up at once by a burst under his feet (DESIGN_LOCKS, "Cold Light, LOCKED again 28 Nov 2026"; Jacob, 28 Nov 2026:
        /// "Yes, change it"). The bursts land LightTicks after it comes through, as the locked film plays them: then every
        /// man of theirs standing is hit for ColdLightPercent of his health.
        public const int LightTicks = 62 * Second / FilmFps;
        public const int Volunteers = 2;
        public const int VolunteerStrikes = 3;
        public const int VolunteerPercent = 10;

        /// Short Notice: two of the cult's mini mechs burst out of the tear and strike two of their men three times, a combo
        /// with a finisher, then go back through (DESIGN_LOCKS, "Short Notice, LOCKED 28 Nov 2026"; Jacob, 28 Nov 2026: "Yes,
        /// change it"). Each strike lands on its film frame in StrikeTicks, counted from the moment it comes through, as the
        /// locked film plays them: then each of the Volunteers goes for one of the healthiest of their men standing then, for
        /// VolunteerPercent of his health.
        public static readonly IReadOnlyList<int> StrikeTicks = new[] { 96 * Second / FilmFps, 126 * Second / FilmFps, NoticeTicks };

        /// From the moment Short Notice comes through until its last strike.
        public const int NoticeTicks = 158 * Second / FilmFps;
        public const int LoyalSwings = 2;
        public const int LoyalPercent = 25;

        /// A Rift event's detail when the rift tears open (amount: the relic's tier), and when Ninth stands a man back up
        /// (amount: the health he got back). When a thing comes through the detail is its name. Each drone's aim is a Rift
        /// event on the man it will throw at, AimDetail, half a second before; its throw is one more on the beat, Pest
        /// Control's name. Both carry the drone, 1 to Drones, as their amount. As each of Old Flame's swings starts it is a Rift
        /// event on every man it will reach, the swing's name as the detail (SwingNames) and the swing, 1 to Swings, as the
        /// amount; its hit on them follows SwingHitTicks later, under Old Flame's name. Something Large's roar is a Mark event
        /// on each man of theirs in the cone, RoarTicks after it comes through, its name as the detail and the quake's ticks
        /// as the amount. Each of The Four Blessings' seals leaving the tear is a Rift event on the man it flies to,
        /// SealDetail, its place in SealOrder (1 to 4) as the amount; its curse is laid on him SealFlyTicks later, a Mark event.
        /// Each of Home Air's balls leaving the tear is a Rift event on the man of ours it flies to, BallDetail, its place in
        /// turn (1 up) as the amount; his heal is laid on him as it pops, BallFlyTicks + BallSitTicks later, a Mark event.
        /// Each beat of Cat Detail's combo is a Rift event on the first man it cuts, ComboDetail, the beat (1 to 6) as the
        /// amount; its cuts follow at once, Hit events under Cat Detail's name. The Archduke's heal is a Mark event on each
        /// man leaning on him, SlamTicks after it comes through. Each Care Package capsule stabbing into the sand is a Rift
        /// event on the man of ours it is for, CapsuleDetail, its place as the amount (1 the big heal, 2 the ring, 3 the every
        /// second one); as he reaches it, one more on him, BurstDetail, the same amount, and its heals follow at once, Heal
        /// events under Care Package's name (the every second one's later seconds come from the Kit, a Mark event).
        public const string OpenDetail = "open";
        public const string HexDetail = "hex";
        public const string AimDetail = "aim";
        public const string SealDetail = "seal";
        public const string BallDetail = "ball";
        public const string ComboDetail = "combo";
        public const string CapsuleDetail = "capsule";
        public const string BurstDetail = "burst";

        /// The reel: a different kind every glimpse, the ring's join included, so a late stop always lands a different kind.
        public static readonly IReadOnlyList<PortalThing> Reel = new[]
        {
            PortalThing.PestControl, PortalThing.FirmHand, PortalThing.OldGrace, PortalThing.HomeAir,
            PortalThing.OldFlame, PortalThing.ColdLight, PortalThing.SomethingLarge, PortalThing.CatDetail,
            PortalThing.FourBlessings, PortalThing.ShortNotice, PortalThing.CarePackage, PortalThing.StillLoyal
        };

        private static readonly PortalThing[][] ByKind =
        {
            new[] { PortalThing.PestControl, PortalThing.OldGrace, PortalThing.OldFlame, PortalThing.SomethingLarge, PortalThing.FourBlessings },
            new[] { PortalThing.HomeAir, PortalThing.CatDetail, PortalThing.CarePackage },
            new[] { PortalThing.FirmHand, PortalThing.ColdLight, PortalThing.ShortNotice, PortalThing.StillLoyal }
        };

        public static PortalKind KindOf(PortalThing thing) =>
            thing <= PortalThing.FourBlessings ? PortalKind.DoT : thing <= PortalThing.CarePackage ? PortalKind.HoT : PortalKind.Dps;

        public static IReadOnlyList<PortalThing> Of(PortalKind kind) => ByKind[(int)kind];

        /// The reel's glimpse at a slot, round the ring.
        public static PortalThing At(int slot) => Reel[((slot % Reel.Count) + Reel.Count) % Reel.Count];

        public static int SlotOf(PortalThing thing)
        {
            for (int i = 0; i < Reel.Count; i++) if (Reel[i] == thing) return i;
            return 0;
        }

        public static string Name(PortalThing thing)
        {
            switch (thing)
            {
                case PortalThing.PestControl: return "Pest Control";
                case PortalThing.OldGrace: return "Old Grace";
                case PortalThing.OldFlame: return "Old Flame";
                case PortalThing.SomethingLarge: return "Something Large";
                case PortalThing.FourBlessings: return "The Four Blessings";
                case PortalThing.HomeAir: return "Home Air";
                case PortalThing.CatDetail: return "Cat Detail";
                case PortalThing.CarePackage: return "Care Package";
                case PortalThing.FirmHand: return "Firm Hand";
                case PortalThing.ColdLight: return "Cold Light";
                case PortalThing.ShortNotice: return "Short Notice";
                default: return "Still Loyal";
            }
        }

        /// What the screen calls a status the rift left on a man: its thing's name, a blessing's or a cat's own, or the Hex.
        public static string Name(StatusKind kind)
        {
            switch (kind)
            {
                case StatusKind.Grace: return Name(PortalThing.OldGrace);
                case StatusKind.Hex: return HexDetail;
                case StatusKind.Quake: return Name(PortalThing.SomethingLarge);
                case StatusKind.Penance: return "Penance";
                case StatusKind.Claimed: return "Claimed";
                case StatusKind.Fuse: return "Short Fuse";
                case StatusKind.Collar: return "Conversion";
                case StatusKind.HomeAir: return Name(PortalThing.HomeAir);
                case StatusKind.Fur: return "The Archduke";
                case StatusKind.Kit: return Name(PortalThing.CarePackage);
                case StatusKind.SpareLife: return "Ninth";
                default: return string.Empty;
            }
        }

        /// The statuses that pulse once a second while they stay: two DoTs on their men, three HoTs on ours.
        internal static readonly StatusKind[] Pulses =
        {
            StatusKind.Grace, StatusKind.Quake,
            StatusKind.HomeAir, StatusKind.Fur, StatusKind.Kit
        };

        /// The ones that only hold, then go: the Hex, three of the Four Blessings and the lean cat's spare life. Short Fuse burns
        /// down on its own.
        internal static readonly StatusKind[] Holds =
        {
            StatusKind.Hex, StatusKind.Penance, StatusKind.Claimed, StatusKind.Collar, StatusKind.SpareLife
        };

        internal static bool Heals(StatusKind kind) => kind == StatusKind.HomeAir || kind == StatusKind.Fur || kind == StatusKind.Kit;

        /// Rift damage that is no blow, as a bleed is none: a DoT's second, and Penance's cut. A drone's throw is a blow, as a
        /// volunteer's strike is.
        internal static bool NoBlow(string detail) =>
            detail == Name(PortalThing.OldGrace) || detail == Name(PortalThing.OldFlame) ||
            detail == Name(PortalThing.SomethingLarge) || detail == Name(StatusKind.Penance);
    }

    /// Portal Smack, button 2 (DESIGN_LOCKS, "Portal Smack, button 2"). Jacob, 20 Nov 2026, on his twelve: "Go log them, write the
    /// code fast, but please don't make it sloppy, make it beautiful."
    ///
    /// The leader's relic tears the rift a little above him. For about a second the reel flicks through glimpses of home, then
    /// one thing comes through: onto their men for a DoT or a hit, onto ours for a HoT. The kind first, one in three, then the
    /// thing in it; never the one that came last. Tier 2 stops the reel on a second press. Tier 3 doubles a stop made exactly on
    /// a glimpse's own frame. DoT and HoT things stay 4 s, as statuses on the men where the screen can show them, or as Pest
    /// Control's drones over their side; Old Flame's five swings pour out one after the other; Something Large roars 2.6 s
    /// after it comes through, once its hands have torn the rift open and its head is out; The Four Blessings' seals fly to
    /// their men and each curse lands as its seal does; Home Air's balls fly to our men and each heal starts as its ball
    /// pops; Cat Detail's Ninth cuts the three of theirs nearest our line on six beats and the Archduke's heal lands with
    /// his slam, 3.8 s in; Care Package's capsules stab into the sand by our three most hurt men, and each walks to his and
    /// is healed as he reaches it, 5.6, 6.3 and 7.1 s in; hits land once.
    /// Rift damage never lands a killing blow, the men keep that, and the leader's heal is the only heal in the game.
    ///
    /// Nothing here runs until a side presses, so a fight that never opens the rift plays, replays and checksums as it did.
    /// Its dice are its own stream (SimStream.Rift): a roll never moves a miss.
    ///
    /// Claude's calls while building, Jacob's to change: a stun is the rift's knock and push too, as the Tidal Bore's knock is,
    /// since no panel moves; the cone and the Archduke's half of the line are measured from its middle; Old Grace picks its
    /// three at random; Pest Control's drones each take a different man a second while there are enough to go round; Old
    /// Flame's twister reaches half their men at random, and an exact stop makes its swings twice as hard, not twice as many; the Four
    /// Blessings go to the four men nearest our line, Conversion to the first who can be turned; Ninth's cuts are 2% of his
    /// health and the finisher's 4%, and an exact stop keeps the cats' heal and spare life twice as long, not their cuts
    /// twice as hard; Care Package's most hurt man gets the big heal, the next the ring and the third the every second one,
    /// a man away for his capsule does not fight but can still be hit, the ring reaches as far as Firm Hand's fist, and an
    /// exact stop doubles the every second heals, not the others; an
    /// exact stop makes Short Fuse's blast twice as hard, not its fuse twice as long; the Hex lands as a mark the Warden and the
    /// Conduit will cash once their pieces are built, and nothing cashes it yet.
    public sealed partial class BattleSimulation
    {
        // One side's rift. Shut while SpunAt is -1.
        private sealed class Rift
        {
            public int Tier;
            public long SpunAt = -1;
            public int FirstSlot;
            public int StopSlot = -1;
            public int StopTimes = 1;
            public long ReadyAt;
            public int Last = -1;
            public int VolunteerTicks;
            public int VolunteerTimes = 1;
            public int DroneTicks;
            public readonly string[] DroneAims = NoAims();
            public int FlameTicks;
            public int FlameTimes = 1;
            public readonly List<string> SwingMen = new List<string>();
            public int RoarTicks;
            public int RoarStay;
            public int LightTicks;
            public int LightTimes = 1;
            public int BlessTicks;
            public readonly string[] SealMen = Empty(PortalRules.SealOrder.Count);
            public readonly int[] SealTicks = new int[PortalRules.SealOrder.Count];
            public readonly int[] SealPercent = new int[PortalRules.SealOrder.Count];
            public int AirTicks;
            public int AirStay;
            public readonly List<string> BallMen = new List<string>();
            public int CatTicks;
            public int CatStay;
            public readonly List<string> ComboMen = new List<string>();
            public int CareTicks;
            public int CareTimes = 1;
            public readonly List<string> CapsuleMen = new List<string>();

            private static string[] NoAims() => Empty(PortalRules.Drones);

            private static string[] Empty(int count)
            {
                var ids = new string[count];
                for (int i = 0; i < ids.Length; i++) ids[i] = string.Empty;
                return ids;
            }
        }

        // Both sides' rifts and their dice, made on the first press.
        private Rift[] _rifts;
        private DeterministicRng _riftDice;

        private bool PortalOn => _rifts != null;

        // ------------------------------------------------------------ questions the screen asks
        // Read only, no dice: the screen may ask every frame.

        /// True while this side's reel turns.
        public bool RiftSpinning(int side) => PortalOn && _rifts[side].SpunAt >= 0;

        /// The glimpse this side's reel shows now, or null while the rift is shut.
        public PortalThing? RiftGlimpse(int side)
        {
            if (!RiftSpinning(side)) return null;
            Rift rift = _rifts[side];
            return PortalRules.At(rift.FirstSlot + (int)((_tick - rift.SpunAt) / PortalRules.GlimpseTicks));
        }

        /// Ticks until this side's relic can tear the rift again, 0 when it can.
        public int RiftReadyIn(int side) => PortalOn ? (int)Math.Max(0L, _rifts[side].ReadyAt - _tick) : 0;

        /// What came through this side's rift last, or null.
        public PortalThing? RiftLast(int side) => PortalOn && _rifts[side].Last >= 0 ? (PortalThing?)_rifts[side].Last : null;

        /// Ticks this side's Pest Control drones still hover over their men, 0 when none are out.
        public int RiftDronesFor(int side) => PortalOn ? _rifts[side].DroneTicks : 0;

        /// Ticks until this side's Old Flame lands its last swing, 0 when none is out.
        public int RiftFlameFor(int side) => PortalOn ? _rifts[side].FlameTicks : 0;

        /// Ticks until this side's Something Large roars, 0 when none is coming.
        public int RiftRoarIn(int side) => PortalOn ? _rifts[side].RoarTicks : 0;

        /// Ticks until this side's Cold Light bursts go off, 0 when none are coming.
        public int RiftLightIn(int side) => PortalOn ? _rifts[side].LightTicks : 0;

        /// Ticks until this side's Short Notice mechs land their last strike, 0 when none are out.
        public int RiftNoticeFor(int side) => PortalOn ? _rifts[side].VolunteerTicks : 0;

        /// Ticks until the last of this side's Four Blessings seals lands, 0 when none are flying.
        public int RiftSealsFor(int side) => PortalOn ? _rifts[side].BlessTicks : 0;

        /// Ticks until the last of this side's Home Air balls pops, 0 when none are out.
        public int RiftAirFor(int side) => PortalOn ? _rifts[side].AirTicks : 0;

        /// Ticks until this side's Archduke slams his fist down, 0 when none is coming.
        public int RiftSlamIn(int side) => PortalOn ? _rifts[side].CatTicks : 0;

        /// Ticks until the last of this side's Care Package men is back in his place, 0 when none are out.
        public int RiftCareFor(int side) => PortalOn ? _rifts[side].CareTicks : 0;

        // ------------------------------------------------------------ the press

        private bool TryPortal(SimCommand command, out string failure)
        {
            failure = string.Empty;
            int side = command.ActorId == "0" ? 0 : command.ActorId == "1" ? 1 : -1;
            if (side < 0) failure = "The rift opens for side 0 or 1.";
            else if (_finished) failure = "The battle is over.";
            else if (_halted) failure = "A kneeling chief waits for the verdict.";
            if (failure.Length > 0) return false;

            Rift rift = RiftOf(side);
            if (rift.SpunAt >= 0) return Stop(rift, out failure);
            if (_tick < rift.ReadyAt)
            {
                failure = "The relic is not ready.";
                return false;
            }
            rift.Tier = Math.Max(PortalRules.MinTier, Math.Min(PortalRules.MaxTier, command.Arg0));
            rift.SpunAt = _tick;
            rift.FirstSlot = rift.Last < 0 ? 0 : PortalRules.SlotOf((PortalThing)rift.Last) + 1;
            rift.StopSlot = -1;
            Emit(RiftEvent(BattleEventKind.Rift, side, null, rift.Tier, PortalRules.OpenDetail));
            return true;
        }

        // A second press while it turns, tier 2 and up: the glimpse it shows, or the next one when the press comes after that
        // glimpse's own frame. Tier 3 doubles a press exactly on it. It comes through on the next tick.
        private bool Stop(Rift rift, out string failure)
        {
            failure = string.Empty;
            if (rift.Tier < 2 || rift.StopSlot >= 0)
            {
                failure = rift.Tier < 2 ? "Only a tier 2 relic stops the reel." : "The reel has stopped.";
                return false;
            }
            long into = _tick - rift.SpunAt;
            int frame = (int)(into % PortalRules.GlimpseTicks);
            rift.StopSlot = rift.FirstSlot + (int)(into / PortalRules.GlimpseTicks) + (frame > PortalRules.GlimpseFrame ? 1 : 0);
            rift.StopTimes = rift.Tier >= 3 && frame == PortalRules.GlimpseFrame ? PortalRules.ExactTimes : 1;
            return true;
        }

        private Rift RiftOf(int side)
        {
            if (_rifts == null)
            {
                _rifts = new[] { new Rift(), new Rift() };
                _riftDice = DeterministicRng.ForStream(_setup.Seed, SimStream.Rift);
            }
            return _rifts[side];
        }

        // ------------------------------------------------------------ every tick

        // What came through acts, the volunteers strike and the drones throw, then each reel turns: a stopped one lands, a full
        // turn rolls.
        private void TickPortal()
        {
            for (int i = 0; i < _units.Count && !Stopped; i++) TickThings(_units[i]);
            for (int side = 0; side < 2 && !Stopped; side++)
            {
                Rift rift = _rifts[side];
                if (rift.VolunteerTicks > 0) Volunteer(side, rift);
                if (rift.DroneTicks > 0 && !Stopped) Drones(side, rift);
                if (rift.FlameTicks > 0 && !Stopped) Flame(side, rift);
                if (rift.RoarTicks > 0 && !Stopped) Roar(side, rift);
                if (rift.LightTicks > 0 && !Stopped) Light(side, rift);
                if (rift.BlessTicks > 0 && !Stopped) Seals(side, rift);
                if (rift.AirTicks > 0 && !Stopped) Balls(side, rift);
                if (rift.CatTicks > 0 && !Stopped) Combo(side, rift);
                if (rift.CareTicks > 0 && !Stopped) Care(side, rift);
                if (rift.SpunAt < 0 || Stopped) continue;
                if (rift.StopSlot >= 0) ComeThrough(side, rift, PortalRules.At(rift.StopSlot), rift.StopTimes);
                else if (_tick - rift.SpunAt >= PortalRules.SpinTicks - 1) ComeThrough(side, rift, Roll(rift), 1);
            }
            if (!_finished) CheckWipe();
        }

        // One man's things from the rift: each pulse once a second while it stays, the holds run out, a fuse burns down.
        private void TickThings(BattleUnit u)
        {
            StatusList on = u.Statuses;
            // Only the chief kits count a stun down; anywhere else the rift's stun is the only one, so it counts its own.
            if (!_kitsOn) on.CountDown(StatusKind.Stun);
            // Nobody leaning on the Archduke is stunned or knocked.
            if (on[StatusKind.Fur].On) on.Clear(StatusKind.Stun);
            if (!u.Alive) return;

            foreach (StatusKind kind in PortalRules.Pulses)
            {
                Status pulse = on[kind];
                if (!pulse.On) continue;
                pulse.Ticks--;
                if (pulse.Ticks % SimClock.TicksPerSecond == 0) Pulse(u, kind, pulse.Size);
                if (!u.Alive || Stopped) return;
            }
            foreach (StatusKind kind in PortalRules.Holds) on.CountDown(kind);
            if (on.CountDown(StatusKind.Fuse)) Blast(u, on[StatusKind.Fuse].Size);
        }

        // One second of a DoT on their man, or a HoT on ours. The Archduke heals more the more hurt the man is, up to twice.
        private void Pulse(BattleUnit u, StatusKind kind, int percent)
        {
            string detail = PortalRules.Name(kind);
            if (!PortalRules.Heals(kind))
            {
                Wound(1 - u.Side, u, percent, detail);
                return;
            }
            int share = u.MaxHp * percent;
            if (kind == StatusKind.Fur) share = share * (2000 - u.HpPermille) / 1000;
            Mend(u.Side, u, Math.Max(1, share / 100), detail);
        }

        // ------------------------------------------------------------ the roll and what comes through

        // The kind first, one in three, then the thing in it; the one that came last rolls again.
        private PortalThing Roll(Rift rift)
        {
            while (true)
            {
                IReadOnlyList<PortalThing> things = PortalRules.Of((PortalKind)_riftDice.Next(3));
                PortalThing thing = things[_riftDice.Next(things.Count)];
                if ((int)thing != rift.Last) return thing;
            }
        }

        private void ComeThrough(int side, Rift rift, PortalThing thing, int times)
        {
            rift.SpunAt = -1;
            rift.StopSlot = -1;
            rift.Last = (int)thing;
            rift.ReadyAt = _tick + PortalRules.ReadyAgainTicks;
            Emit(RiftEvent(BattleEventKind.Rift, side, null, times, PortalRules.Name(thing)));

            // A DoT or HoT thing stays twice as long on an exact stop; a hit lands twice as hard.
            bool hit = PortalRules.KindOf(thing) == PortalKind.Dps;
            int stay = PortalRules.StayTicks * (hit ? 1 : times);
            int hard = hit ? times : 1;
            int foe = 1 - side;
            switch (thing)
            {
                case PortalThing.PestControl:
                    rift.DroneTicks = stay;
                    break;
                case PortalThing.OldGrace:
                    foreach (BattleUnit u in Picked(Hittable(foe), PortalRules.GraceMen))
                    {
                        Lay(side, u, StatusKind.Grace, stay, PortalRules.GracePercent);
                        Lay(side, u, StatusKind.Hex, stay, 0);
                    }
                    break;
                case PortalThing.OldFlame:
                    rift.FlameTicks = PortalRules.FlameTicks;
                    rift.FlameTimes = times;
                    rift.SwingMen.Clear();
                    break;
                case PortalThing.SomethingLarge:
                    rift.RoarTicks = PortalRules.RoarTicks;
                    rift.RoarStay = stay;
                    break;
                case PortalThing.FourBlessings:
                    Bless(side, rift, stay, times);
                    break;
                case PortalThing.HomeAir:
                    Air(side, rift, stay);
                    break;
                case PortalThing.CatDetail:
                    foreach (BattleUnit u in Standing(side)) Lay(side, u, StatusKind.SpareLife, stay, 0);
                    Cats(side, rift, stay);
                    break;
                case PortalThing.CarePackage:
                    Capsules(side, rift, times);
                    break;
                case PortalThing.FirmHand:
                    Punch(side, hard);
                    break;
                case PortalThing.ColdLight:
                    rift.LightTicks = PortalRules.LightTicks;
                    rift.LightTimes = hard;
                    break;
                case PortalThing.ShortNotice:
                    rift.VolunteerTicks = PortalRules.NoticeTicks;
                    rift.VolunteerTimes = hard;
                    break;
                case PortalThing.StillLoyal:
                    BattleUnit strongest = Healthiest(Hittable(foe), 0);
                    for (int swing = 0; swing < PortalRules.LoyalSwings && strongest != null && !Stopped; swing++)
                        Wound(side, strongest, PortalRules.LoyalPercent * hard, PortalRules.Name(thing));
                    break;
            }
        }

        // The Four Blessings, one each on the four men nearest our line as it comes through: Conversion on the first who can
        // be turned (never a chief, a champion or a Pal), then Penance, Claimed and Short Fuse on the others in order. Each
        // is laid when its seal lands on him (Seals).
        private void Bless(int side, Rift rift, int stay, int times)
        {
            List<BattleUnit> near = Hittable(1 - side);
            near.Sort((a, b) => Depth(a) != Depth(b) ? Depth(a).CompareTo(Depth(b)) : NearestTheMiddle(a, b));
            if (near.Count > 4) near.RemoveRange(4, near.Count - 4);

            for (int i = 0; i < rift.SealMen.Length; i++) rift.SealMen[i] = string.Empty;
            BattleUnit turned = near.Find(u => !u.IsLeader);
            if (turned != null)
            {
                near.Remove(turned);
                Aim(rift, StatusKind.Collar, turned, stay, 0);
            }
            StatusKind[] rest = { StatusKind.Penance, StatusKind.Claimed, StatusKind.Fuse };
            for (int i = 0; i < near.Count && i < rest.Length; i++)
            {
                if (rest[i] == StatusKind.Fuse) Aim(rift, StatusKind.Fuse, near[i], PortalRules.FuseTicks, PortalRules.FusePercent * times);
                else Aim(rift, rest[i], near[i], stay, 0);
            }
            rift.BlessTicks = PortalRules.BlessTicks;
        }

        private static void Aim(Rift rift, StatusKind kind, BattleUnit u, int ticks, int percent)
        {
            int seal = PortalRules.SealOf(kind);
            rift.SealMen[seal] = u.Id;
            rift.SealTicks[seal] = ticks;
            rift.SealPercent[seal] = percent;
        }

        // The Four Blessings' seals: each leaves the tear in turn for its man, a Rift event on him so the screen can send it,
        // and lands SealFlyTicks later, laying its curse. One who fell or went out of reach while it flew is missed.
        private void Seals(int side, Rift rift)
        {
            rift.BlessTicks--;
            int since = PortalRules.BlessTicks - rift.BlessTicks;
            for (int i = 0; i < rift.SealMen.Length && !Stopped; i++)
            {
                string id = rift.SealMen[i];
                int leaves = PortalRules.SealFirstTicks + i * PortalRules.SealGapTicks;
                if (id.Length == 0 || (since != leaves && since != leaves + PortalRules.SealFlyTicks)) continue;
                BattleUnit u = Hittable(1 - side).Find(x => x.Id == id);
                if (since == leaves)
                {
                    if (u != null) Emit(RiftEvent(BattleEventKind.Rift, side, u, i + 1, PortalRules.SealDetail));
                    continue;
                }
                if (u != null) Lay(side, u, PortalRules.SealOrder[i], rift.SealTicks[i], rift.SealPercent[i]);
                rift.SealMen[i] = string.Empty;
            }
        }

        // Home Air, one ball for each of our men standing as it comes through, in setup order. Each heal is laid when its
        // ball pops at his feet (Balls).
        private void Air(int side, Rift rift, int stay)
        {
            rift.BallMen.Clear();
            foreach (BattleUnit u in Standing(side)) rift.BallMen.Add(u.Id);
            rift.AirStay = stay;
            rift.AirTicks = PortalRules.AirTicks(rift.BallMen.Count);
        }

        // Home Air's balls: each leaves the tear in turn for its man, a Rift event on him so the screen can lob it, lands on
        // its claws at his feet and pops BallFlyTicks + BallSitTicks later, laying his heal. One who fell meanwhile gets none.
        private void Balls(int side, Rift rift)
        {
            rift.AirTicks--;
            int since = PortalRules.AirTicks(rift.BallMen.Count) - rift.AirTicks;
            for (int i = 0; i < rift.BallMen.Count && !Stopped; i++)
            {
                string id = rift.BallMen[i];
                int leaves = PortalRules.BallFirstTicks + i * PortalRules.BallGapTicks;
                int pops = leaves + PortalRules.BallFlyTicks + PortalRules.BallSitTicks;
                if (id.Length == 0 || (since != leaves && since != pops)) continue;
                BattleUnit u = Standing(side).Find(x => x.Id == id);
                if (since == leaves)
                {
                    if (u != null) Emit(RiftEvent(BattleEventKind.Rift, side, u, i + 1, PortalRules.BallDetail));
                    continue;
                }
                if (u != null) Lay(side, u, StatusKind.HomeAir, rift.AirStay, PortalRules.HomeAirPercent);
                rift.BallMen[i] = string.Empty;
            }
            if (rift.AirTicks == 0) rift.BallMen.Clear();
        }

        // Cat Detail: Ninth marks the three of their men nearest our line as it comes through, the front first, then the
        // nearest the middle, and the Archduke's heal waits for his slam (Combo).
        private void Cats(int side, Rift rift, int stay)
        {
            List<BattleUnit> near = Hittable(1 - side);
            near.Sort((a, b) => Depth(a) != Depth(b) ? Depth(a).CompareTo(Depth(b)) : NearestTheMiddle(a, b));
            rift.ComboMen.Clear();
            for (int i = 0; i < near.Count && i < PortalRules.ComboMen; i++) rift.ComboMen.Add(near[i].Id);
            rift.CatStay = stay;
            rift.CatTicks = PortalRules.SlamTicks;
        }

        // Ninth's combo: on each beat a Rift event on the first man it cuts, so the screen can snap its pose, then a cut on each
        // man the beat names, the finisher harder; one who fell or went out of reach is missed. Then the Archduke's fist lands
        // and the half of our men nearest the middle lean on him: his heal is laid on them, its seconds running from then.
        private void Combo(int side, Rift rift)
        {
            rift.CatTicks--;
            int since = PortalRules.SlamTicks - rift.CatTicks;
            int last = PortalRules.ComboBeatTicks.Count - 1;
            for (int beat = 0; beat <= last && !Stopped; beat++)
            {
                if (since != PortalRules.ComboBeatTicks[beat]) continue;
                bool shown = false;
                foreach (int place in PortalRules.ComboBeatMen[beat])
                {
                    if (place >= rift.ComboMen.Count || Stopped) continue;
                    string id = rift.ComboMen[place];
                    BattleUnit u = Hittable(1 - side).Find(x => x.Id == id);
                    if (u == null) continue;
                    if (!shown) Emit(RiftEvent(BattleEventKind.Rift, side, u, beat + 1, PortalRules.ComboDetail));
                    shown = true;
                    Wound(side, u, beat == last ? PortalRules.FinisherPercent : PortalRules.ComboPercent,
                        PortalRules.Name(PortalThing.CatDetail));
                }
            }
            if (rift.CatTicks > 0) return;
            rift.ComboMen.Clear();
            if (Stopped) return;
            List<BattleUnit> line = Standing(side);
            line.Sort(NearestTheMiddle);
            int leaning = (line.Count * PortalRules.LeaningPercent + 99) / 100;
            for (int i = 0; i < leaning; i++) Lay(side, line[i], StatusKind.Fur, rift.CatStay, PortalRules.FurPercent);
        }

        // Care Package: a capsule for each of our three most hurt men as it comes through, the most hurt first: the big heal,
        // then the ring, then the every second one. Each man walks to his once it lands and is healed as he reaches it (Care).
        private void Capsules(int side, Rift rift, int times)
        {
            List<BattleUnit> hurt = Standing(side);
            hurt.Sort((a, b) => a.HpPermille != b.HpPermille ? a.HpPermille.CompareTo(b.HpPermille) : a.Index.CompareTo(b.Index));
            rift.CapsuleMen.Clear();
            for (int i = 0; i < hurt.Count && i < PortalRules.PackageMen; i++) rift.CapsuleMen.Add(hurt[i].Id);
            rift.CareTimes = times;
            rift.CareTicks = PortalRules.CareTicks;
        }

        // Care Package's capsules: each stabs into the sand on its beat, a Rift event on its man so the screen can drop it by
        // him and send him walking, and bursts as he reaches it, one more Rift event, then its heal. One who fell meanwhile
        // gets none.
        private void Care(int side, Rift rift)
        {
            rift.CareTicks--;
            int since = PortalRules.CareTicks - rift.CareTicks;
            for (int i = 0; i < rift.CapsuleMen.Count && !Stopped; i++)
            {
                bool lands = since == PortalRules.CapsuleLandTicks[i];
                if (!lands && since != PortalRules.CapsuleBurstTicks[i]) continue;
                string id = rift.CapsuleMen[i];
                BattleUnit u = Standing(side).Find(x => x.Id == id);
                if (u == null) continue;
                Emit(RiftEvent(BattleEventKind.Rift, side, u, i + 1, lands ? PortalRules.CapsuleDetail : PortalRules.BurstDetail));
                if (!lands) Burst(side, rift, i, u);
            }
            if (rift.CareTicks == 0) rift.CapsuleMen.Clear();
        }

        // A capsule bursting at its man's feet: the first heals him once, big; the second's ring heals every man of ours near
        // him; the third heals him now and on each of the next seconds.
        private void Burst(int side, Rift rift, int capsule, BattleUnit u)
        {
            string name = PortalRules.Name(PortalThing.CarePackage);
            if (capsule == 0)
            {
                Mend(side, u, Math.Max(1, u.MaxHp * PortalRules.BigHealPercent / 100), name);
                return;
            }
            if (capsule == 1)
            {
                foreach (BattleUnit m in Standing(side))
                    if (InRing(u, m)) Mend(side, m, Math.Max(1, m.MaxHp * PortalRules.RingHealPercent / 100), name);
                return;
            }
            Mend(side, u, Math.Max(1, u.MaxHp * PortalRules.PackagePercent / 100), name);
            int more = PortalRules.SecondHeals * rift.CareTimes - 1;
            if (more > 0) Lay(side, u, StatusKind.Kit, more * SimClock.TicksPerSecond, PortalRules.PackagePercent);
        }

        private bool InRing(BattleUnit centre, BattleUnit u) =>
            Math.Abs(Across(u) - Across(centre)) <= PortalRules.RingReach && Math.Abs(Depth(u) - Depth(centre)) <= 1;

        // True while one of ours is away for his capsule, from setting off until he is back in his place: he does not fight.
        private bool FetchingCapsule(BattleUnit u)
        {
            if (u.Side < 0 || u.Side > 1) return false;
            Rift rift = _rifts[u.Side];
            if (rift.CareTicks <= 0) return false;
            int place = rift.CapsuleMen.IndexOf(u.Id);
            if (place < 0) return false;
            int since = PortalRules.CareTicks - rift.CareTicks;
            return since >= PortalRules.CapsuleLandTicks[place] + PortalRules.CapsuleGoTicks &&
                   since < PortalRules.CapsuleHomeTicks[place];
        }

        // Firm Hand: the arm comes down where their men stand thickest, and everyone there takes it.
        private void Punch(int side, int hard)
        {
            List<BattleUnit> theirs = Hittable(1 - side);
            BattleUnit centre = null;
            int most = 0;
            foreach (BattleUnit c in theirs)
            {
                int under = theirs.FindAll(u => UnderFist(c, u)).Count;
                if (under > most)
                {
                    centre = c;
                    most = under;
                }
            }
            if (centre == null) return;
            foreach (BattleUnit u in theirs.FindAll(u => UnderFist(centre, u)))
            {
                Wound(side, u, PortalRules.FirmHandPercent * hard, PortalRules.Name(PortalThing.FirmHand));
                if (Stopped) return;
            }
        }

        private bool UnderFist(BattleUnit centre, BattleUnit u) =>
            Math.Abs(Across(u) - Across(centre)) <= PortalRules.FistReach && Math.Abs(Depth(u) - Depth(centre)) <= 1;

        // Short Notice: on each of the locked film's strike beats (StrikeTicks) the two mechs each go for one of the healthiest
        // of their men standing then; after the last strike they go back through.
        private void Volunteer(int side, Rift rift)
        {
            rift.VolunteerTicks--;
            int since = PortalRules.NoticeTicks - rift.VolunteerTicks;
            bool beat = false;
            for (int s = 0; s < PortalRules.StrikeTicks.Count; s++) beat |= since == PortalRules.StrikeTicks[s];
            if (!beat) return;
            List<BattleUnit> theirs = Hittable(1 - side);
            for (int v = 0; v < PortalRules.Volunteers && theirs.Count > 0 && !Stopped; v++)
                Wound(side, Healthiest(theirs, v), PortalRules.VolunteerPercent * rift.VolunteerTimes, PortalRules.Name(PortalThing.ShortNotice));
        }

        // Pest Control: half a second before each throw every drone takes aim at one of their men, picked at random, a
        // different man for each drone while there are enough to go round; on the beat it throws at the man it aimed at and
        // jolts him. One who fell or went out of reach since is missed. The first aims come half a second after the drones
        // come through, the first throws a second after.
        private void Drones(int side, Rift rift)
        {
            rift.DroneTicks--;
            int beat = rift.DroneTicks % SimClock.TicksPerSecond;
            if (beat == PortalRules.DroneAimTicks)
            {
                List<BattleUnit> theirs = Picked(Hittable(1 - side), PortalRules.Drones);
                for (int drone = 0; drone < PortalRules.Drones; drone++)
                {
                    BattleUnit u = theirs.Count > 0 ? theirs[drone % theirs.Count] : null;
                    rift.DroneAims[drone] = u == null ? string.Empty : u.Id;
                    if (u != null) Emit(RiftEvent(BattleEventKind.Rift, side, u, drone + 1, PortalRules.AimDetail));
                }
                return;
            }
            if (beat != 0) return;
            List<BattleUnit> reach = Hittable(1 - side);
            string name = PortalRules.Name(PortalThing.PestControl);
            for (int drone = 0; drone < PortalRules.Drones && !Stopped; drone++)
            {
                string id = rift.DroneAims[drone];
                rift.DroneAims[drone] = string.Empty;
                BattleUnit u = id.Length == 0 ? null : reach.Find(x => x.Id == id);
                if (u == null) continue;
                Emit(RiftEvent(BattleEventKind.Rift, side, u, drone + 1, name));
                Wound(side, u, PortalRules.DronePercent, name);
                if (u.Alive) u.Statuses.Apply(StatusKind.Stun, PortalRules.DroneJoltTicks, keepLonger: true);
            }
        }

        // Old Flame: five swings pour out of the rift one after the other. As each starts it names the men it will reach, so the
        // screen can send it at them: the twister half their men at random, the others every one. A second later it lands on
        // those still in reach. One who fell or went out of reach since is missed.
        private void Flame(int side, Rift rift)
        {
            rift.FlameTicks--;
            int since = PortalRules.FlameTicks - rift.FlameTicks - PortalRules.SwingFirstTicks;
            if (since < 0) return;
            int swing = since / PortalRules.SwingGapTicks;
            int into = since % PortalRules.SwingGapTicks;
            if (swing >= PortalRules.Swings) return;
            if (into == 0)
            {
                List<BattleUnit> reach = Hittable(1 - side);
                if (swing == 0) reach = Picked(reach, (reach.Count * PortalRules.TwisterPercent + 99) / 100);
                rift.SwingMen.Clear();
                foreach (BattleUnit u in reach)
                {
                    rift.SwingMen.Add(u.Id);
                    Emit(RiftEvent(BattleEventKind.Rift, side, u, swing + 1, PortalRules.SwingNames[swing]));
                }
                return;
            }
            if (into != PortalRules.SwingHitTicks) return;
            List<BattleUnit> still = Hittable(1 - side);
            string name = PortalRules.Name(PortalThing.OldFlame);
            for (int i = 0; i < rift.SwingMen.Count && !Stopped; i++)
            {
                string id = rift.SwingMen[i];
                BattleUnit u = still.Find(x => x.Id == id);
                if (u != null) Wound(side, u, PortalRules.SwingPercent * rift.FlameTimes, name);
            }
            rift.SwingMen.Clear();
        }

        // Something Large: its hands tear the rift open and its head comes out first. RoarTicks after it came through it roars,
        // and every man of theirs in the cone then (they have moved since) is stunned and has the quake laid on him.
        private void Roar(int side, Rift rift)
        {
            if (--rift.RoarTicks > 0) return;
            foreach (BattleUnit u in Hittable(1 - side))
            {
                if (Math.Abs(Across(u) - 500) > PortalRules.ConeFront + Depth(u) * PortalRules.ConeWidens) continue;
                Lay(side, u, StatusKind.Quake, rift.RoarStay, PortalRules.QuakePercent);
                u.Statuses.Apply(StatusKind.Stun, PortalRules.RoarStunTicks, keepLonger: true);
            }
        }

        // Cold Light: the eye looks them over and its pupil swells black. LightTicks after it came through every man of theirs
        // standing then is blown up at once.
        private void Light(int side, Rift rift)
        {
            if (--rift.LightTicks > 0) return;
            string name = PortalRules.Name(PortalThing.ColdLight);
            foreach (BattleUnit u in Hittable(1 - side))
            {
                if (Stopped) return;
                Wound(side, u, PortalRules.ColdLightPercent * rift.LightTimes, name);
            }
        }

        // ------------------------------------------------------------ the curses at work

        // Claimed: the next blow from one of the side that cursed him kills him outright. A leader takes it three times as hard.
        private int Claim(BattleUnit source, int sourceSide, BattleUnit victim, int amount, string detail)
        {
            if (!victim.Statuses[StatusKind.Claimed].On || source == null || sourceSide != 1 - victim.Side || NoBlow(detail)) return amount;
            victim.Statuses.Clear(StatusKind.Claimed);
            return victim.IsLeader ? amount * PortalRules.ClaimedLeaderPercent / 100 : Math.Max(amount, victim.Hp);
        }

        // Penance: every blow the hooked man lands cuts him open for a share of it.
        private void Penance(BattleUnit source, int sourceSide, int landed, string detail)
        {
            if (source == null || !source.Alive || sourceSide != source.Side || landed <= 0 || NoBlow(detail)) return;
            if (!source.Statuses[StatusKind.Penance].On) return;
            ApplyDamage(null, 1 - source.Side, source, Math.Max(1, landed * PortalRules.PenancePercent / 100),
                PortalRules.Name(StatusKind.Penance), leaveOne: true);
        }

        // Short Fuse: he blows, and his own men around him take it. He is fine.
        private void Blast(BattleUnit bomb, int percent)
        {
            int count = 0;
            foreach (BattleUnit u in Hittable(bomb.Side))
            {
                if (ReferenceEquals(u, bomb) || Math.Abs(Across(u) - Across(bomb)) > PortalRules.FuseReach || Math.Abs(Depth(u) - Depth(bomb)) > 1)
                    continue;
                Wound(1 - bomb.Side, u, percent, PortalRules.Name(StatusKind.Fuse));
                count++;
                if (Stopped) break;
            }
            Emit(RiftEvent(BattleEventKind.Rift, 1 - bomb.Side, bomb, count, PortalRules.Name(StatusKind.Fuse)));
        }

        // Conversion: while the collar holds he swings at the nearest of his own side.
        private bool Collared(BattleUnit unit) => unit.Statuses[StatusKind.Collar].On;

        private void TurnOnOwn(BattleUnit unit)
        {
            BattleUnit nearest = null;
            int best = int.MaxValue;
            foreach (BattleUnit u in Hittable(unit.Side))
            {
                if (ReferenceEquals(u, unit)) continue;
                int distance = Math.Abs(Across(u) - Across(unit)) + 1000 * Math.Abs(Depth(u) - Depth(unit));
                if (distance >= best) continue;
                nearest = u;
                best = distance;
            }
            if (nearest != null) Blow(unit, nearest, unit.Power, BlowKind.Auto);
        }

        // Ninth: a man of ours who drops while the lean cat walks the line gets straight back up, once.
        private void SpareLife(BattleUnit victim)
        {
            if (!victim.Statuses[StatusKind.SpareLife].On) return;
            victim.Statuses.Clear(StatusKind.SpareLife);
            victim.Hp = Math.Max(1, victim.MaxHp * PortalRules.SpareLifePercent / 100);
            Emit(RiftEvent(BattleEventKind.Rift, victim.Side, victim, victim.Hp, PortalRules.Name(StatusKind.SpareLife)));
        }

        // A man the rift has stunned waits it out, where no chief kit holds him already, and one of ours away for his Care
        // Package capsule does not fight until he is back.
        private bool PortalHolds(BattleUnit unit) => (!_kitsOn && unit.StunTicks > 0) || FetchingCapsule(unit);

        // ------------------------------------------------------------ the pieces

        private void Lay(int side, BattleUnit u, StatusKind kind, int ticks, int percent)
        {
            u.Statuses.Apply(kind, ticks, percent);
            Emit(RiftEvent(BattleEventKind.Mark, side, u, ticks, PortalRules.Name(kind)));
        }

        // Rift damage, a share of his health. It never lands the killing blow.
        private void Wound(int side, BattleUnit u, int percent, string detail)
        {
            if (!u.Alive) return;
            ApplyDamage(null, side, u, Math.Max(1, ShareHealth(u) * percent / 100), detail, leaveOne: true);
        }

        // The leader's heal is his own, the only one in the game (19 Nov), so no Medic's talent or vow touches it.
        private void Mend(int side, BattleUnit u, int amount, string detail)
        {
            int healed = Math.Min(amount, u.MaxHp - u.Hp);
            if (!u.Alive || healed <= 0) return;
            u.Hp += healed;
            Emit(RiftEvent(BattleEventKind.Heal, side, u, healed, detail));
        }

        private BattleEvent RiftEvent(BattleEventKind kind, int side, BattleUnit target, int amount, string detail) =>
            new BattleEvent(_tick, kind, side, string.Empty, -1,
                target == null ? string.Empty : target.Id, target == null ? -1 : (int)target.Class, amount, detail);

        // Their men the rift can reach, in setup order. A chief his band still guards is not one of them, so it lands on his band.
        private List<BattleUnit> Hittable(int side) =>
            _units.FindAll(u => u.Alive && !u.Benched && u.Side == side && u.EvacTicks <= 0 && !LeaderProtected(u));

        // Our men standing, in setup order.
        private List<BattleUnit> Standing(int side) => _units.FindAll(u => u.Alive && !u.Benched && u.Side == side);

        // A few of them at random, from the rift's own dice.
        private List<BattleUnit> Picked(List<BattleUnit> men, int count)
        {
            for (int i = 0; i < men.Count && i < count; i++)
            {
                int j = i + _riftDice.Next(men.Count - i);
                BattleUnit swap = men[i];
                men[i] = men[j];
                men[j] = swap;
            }
            if (men.Count > count) men.RemoveRange(count, men.Count - count);
            return men;
        }

        // The one with the most health left, or the next after him; setup order breaks a tie.
        private static BattleUnit Healthiest(List<BattleUnit> men, int rank)
        {
            if (men.Count == 0) return null;
            var sorted = new List<BattleUnit>(men);
            sorted.Sort((a, b) => a.Hp != b.Hp ? b.Hp.CompareTo(a.Hp) : a.Index.CompareTo(b.Index));
            return sorted[rank % sorted.Count];
        }

        // Where a man stands across his line, 0 to 1000, and how far back from its front, 0 for the front: from his panel on the
        // grid, else from his row and his place in it.
        private int Across(BattleUnit u) => _gridOn && u.GridLane >= 0 ? u.GridLane * 1000 / (GridRules.Size - 1) : LanePosition(u);

        private int Depth(BattleUnit u) => _gridOn && u.GridCol >= 0 ? GridRules.Front - u.GridCol : (int)u.Row;

        // Nearest the middle of the line first, then nearest its front, then setup order.
        private int NearestTheMiddle(BattleUnit a, BattleUnit b)
        {
            int middle = Math.Abs(Across(a) - 500).CompareTo(Math.Abs(Across(b) - 500));
            if (middle != 0) return middle;
            return Depth(a) != Depth(b) ? Depth(a).CompareTo(Depth(b)) : a.Index.CompareTo(b.Index);
        }

        // Written only once a rift has opened, so every older fight keeps its checksum.
        private void AppendPortal(SnapshotBuilder b)
        {
            b.Section("rift");
            b.Field("dice", _riftDice.State);
            for (int side = 0; side < 2; side++)
            {
                Rift rift = _rifts[side];
                string name = "rift" + side.ToString(CultureInfo.InvariantCulture) + ".";
                b.Field(name + "tier", rift.Tier);
                b.Field(name + "spunAt", rift.SpunAt);
                b.Field(name + "firstSlot", rift.FirstSlot);
                b.Field(name + "stopSlot", rift.StopSlot);
                b.Field(name + "stopTimes", rift.StopTimes);
                b.Field(name + "readyAt", rift.ReadyAt);
                b.Field(name + "last", rift.Last);
                b.Field(name + "volunteers", rift.VolunteerTicks);
                b.Field(name + "volunteerTimes", rift.VolunteerTimes);
                b.Field(name + "drones", rift.DroneTicks);
                b.Field(name + "aims", string.Join(",", rift.DroneAims));
                b.Field(name + "flame", rift.FlameTicks);
                b.Field(name + "flameTimes", rift.FlameTimes);
                b.Field(name + "swingMen", string.Join(",", rift.SwingMen));
                b.Field(name + "roar", rift.RoarTicks);
                b.Field(name + "roarStay", rift.RoarStay);
                b.Field(name + "light", rift.LightTicks);
                b.Field(name + "lightTimes", rift.LightTimes);
                b.Field(name + "bless", rift.BlessTicks);
                b.Field(name + "sealMen", string.Join(",", rift.SealMen));
                for (int i = 0; i < rift.SealMen.Length; i++)
                {
                    string seal = name + "seal" + i.ToString(CultureInfo.InvariantCulture) + ".";
                    b.Field(seal + "ticks", rift.SealTicks[i]);
                    b.Field(seal + "percent", rift.SealPercent[i]);
                }
                b.Field(name + "air", rift.AirTicks);
                b.Field(name + "airStay", rift.AirStay);
                b.Field(name + "ballMen", string.Join(",", rift.BallMen));
                b.Field(name + "cat", rift.CatTicks);
                b.Field(name + "catStay", rift.CatStay);
                b.Field(name + "comboMen", string.Join(",", rift.ComboMen));
                b.Field(name + "care", rift.CareTicks);
                b.Field(name + "careTimes", rift.CareTimes);
                b.Field(name + "capsuleMen", string.Join(",", rift.CapsuleMen));
            }
            foreach (BattleUnit u in _units)
            {
                foreach (StatusKind kind in PortalRules.Pulses) AppendRiftStatus(b, u, kind);
                foreach (StatusKind kind in PortalRules.Holds) AppendRiftStatus(b, u, kind);
                AppendRiftStatus(b, u, StatusKind.Fuse);
                if (!_kitsOn) b.Field(u.Id + ".stun", u.StunTicks);
            }
        }

        private static void AppendRiftStatus(SnapshotBuilder b, BattleUnit u, StatusKind kind)
        {
            Status s = u.Statuses[kind];
            if (!s.On) return;
            string name = u.Id + "." + kind.ToString().ToLowerInvariant();
            b.Field(name, s.Ticks);
            b.Field(name + "Size", s.Size);
        }
    }
}
