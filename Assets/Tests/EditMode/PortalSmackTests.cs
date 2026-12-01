using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using KindredSiege.Sim.Battle;
using NUnit.Framework;

namespace KindredSiege.Sim.Tests
{
    /// Portal Smack, button 2 (DESIGN_LOCKS "Portal Smack, button 2", Jacob's twelve, 20 Nov 2026; BattleSimulation.Portal.cs).
    /// Plain slice fights with no fight rules, so each test sees the rift and nothing else. A tier 3 relic walks the reel to
    /// the thing a test wants: each stop lands the glimpse it shows, a spin or two away.
    public class PortalSmackTests
    {
        private const int Second = SimClock.TicksPerSecond;

        private static UnitSpec Man(string id, UnitClass c, Row row, int health, int power = 100) =>
            new UnitSpec(id, c, row, UnitRole.Fighter, power, health);

        // Four of ours against four of theirs, and any extra spearmen of theirs on their front.
        private static BattleSimulation Fight(ulong seed = 41UL, int ours = 2000, int theirs = 2000, int theirPower = 100, int extra = 0)
        {
            var a = new[]
            {
                Man("a.warden", UnitClass.Warden, Row.Front, ours), Man("a.skirmisher", UnitClass.Skirmisher, Row.Front, ours),
                Man("a.marksman", UnitClass.Marksman, Row.Back, ours), Man("a.medic", UnitClass.Medic, Row.Back, ours)
            };
            var b = new List<UnitSpec>
            {
                Man("b.warden", UnitClass.Warden, Row.Front, theirs, theirPower), Man("b.skirmisher", UnitClass.Skirmisher, Row.Front, theirs, theirPower),
                Man("b.trapper", UnitClass.Trapper, Row.Front, theirs, theirPower), Man("b.marksman", UnitClass.Marksman, Row.Back, theirs, theirPower)
            };
            for (int i = 0; i < extra; i++)
                b.Add(Man("b.spear" + i.ToString(CultureInfo.InvariantCulture), UnitClass.Skirmisher, Row.Front, theirs, theirPower));
            return new BattleSimulation(new BattleSetup("portal-smack", seed, a, b, null, null, 40000, BattleSetup.DefaultDirectivePoints));
        }

        private static bool Press(BattleSimulation sim, int tier, int side, out string failure) =>
            sim.TryApply(new SimCommand(1, sim.CurrentTick, 0, PortalRules.CommandKind, side.ToString(CultureInfo.InvariantCulture),
                string.Empty, tier, 0, string.Empty), out failure);

        private static void Press(BattleSimulation sim, int tier = 1, int side = 0)
        {
            Assert.IsTrue(Press(sim, tier, side, out string failure), failure);
        }

        private static void Ticks(BattleSimulation sim, int ticks)
        {
            for (int t = 0; t < ticks && !sim.IsFinished; t++) sim.Tick();
        }

        // Walks the reel with tier 3 stops until the thing comes through. Exact doubles it.
        private static void Summon(BattleSimulation sim, PortalThing thing, bool exact = false, int side = 0)
        {
            int perSpin = PortalRules.SpinTicks / PortalRules.GlimpseTicks;
            while (true)
            {
                Ticks(sim, sim.RiftReadyIn(side));
                Press(sim, 3, side);
                int steps = (PortalRules.SlotOf(thing) - PortalRules.SlotOf(sim.RiftGlimpse(side).Value) + PortalRules.Reel.Count) % PortalRules.Reel.Count;
                int reach = Math.Min(steps, perSpin - 1);
                Ticks(sim, reach * PortalRules.GlimpseTicks + (exact && reach == steps ? PortalRules.GlimpseFrame : 0));
                Press(sim, 3, side);
                sim.Tick();
                if (reach == steps) return;
            }
        }

        private static List<BattleEvent> Through(BattleSimulation sim) =>
            sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.TargetId.Length == 0 && e.Detail != PortalRules.OpenDetail).ToList();

        private static BattleUnit Unit(BattleSimulation sim, string id) => sim.Units.First(u => u.Id == id);

        private static IEnumerable<BattleUnit> Side(BattleSimulation sim, int side) => sim.Units.Where(u => u.Side == side);

        [Test]
        public void AFightThatNeverPressesNeverOpensIt()
        {
            BattleSimulation sim = Fight(7UL, 100, 100);
            sim.RunUntilFinished();
            Assert.IsFalse(sim.Events.Any(e => e.Kind == BattleEventKind.Rift));
            StringAssert.DoesNotContain("rift", sim.OrderedStateSnapshot);
        }

        [Test]
        public void ARollComesThroughAfterASecondAndNeverTwiceInARow()
        {
            // Sixteen of theirs hitting softly, so the fight outlasts fifteen presses whatever the rift rolls: four of theirs
            // lasted them on only 6 seeds in 40, this on all 40 (23 Nov).
            BattleSimulation sim = Fight(41UL, 20000, 20000, theirPower: 20, extra: 12);
            var landed = new List<string>();
            var kinds = new HashSet<PortalKind>();
            for (int press = 0; press < 15; press++)
            {
                Ticks(sim, sim.RiftReadyIn(0));
                long opened = sim.CurrentTick;
                Press(sim);
                Assert.IsTrue(sim.RiftSpinning(0));
                Ticks(sim, PortalRules.SpinTicks);
                BattleEvent came = Through(sim).Last();
                Assert.AreEqual(opened + PortalRules.SpinTicks - 1, came.Tick, "a second of glimpses, then it comes through");
                Assert.AreEqual(1, came.Amount, "a roll is never doubled");
                landed.Add(came.Detail);
                kinds.Add(PortalRules.KindOf(sim.RiftLast(0).Value));
                Assert.IsFalse(Press(sim, 1, 0, out _), "the relic waits before it opens again");
            }
            for (int i = 1; i < landed.Count; i++) Assert.AreNotEqual(landed[i - 1], landed[i], "press " + i);
            Assert.AreEqual(3, kinds.Count, "DoTs, HoTs and hits all come up");
        }

        [Test]
        public void TierTwoStopsOnTheGlimpseALateStopLandsTheNextAndTierThreeDoublesAnExactOne()
        {
            BattleSimulation early = Fight();
            Press(early, 2);
            PortalThing first = early.RiftGlimpse(0).Value;
            Ticks(early, PortalRules.GlimpseFrame);
            Press(early, 2);
            early.Tick();
            Assert.AreEqual(PortalRules.Name(first), Through(early).Last().Detail);
            Assert.AreEqual(1, Through(early).Last().Amount, "tier 2 never doubles");

            BattleSimulation late = Fight();
            Press(late, 2);
            Ticks(late, PortalRules.GlimpseFrame + 1);
            Press(late, 2);
            late.Tick();
            BattleEvent next = Through(late).Last();
            Assert.AreEqual(PortalRules.Name(PortalRules.At(PortalRules.SlotOf(first) + 1)), next.Detail);
            Assert.AreNotEqual(PortalRules.KindOf(first), PortalRules.KindOf(late.RiftLast(0).Value), "a late stop lands a different kind");

            BattleSimulation exact = Fight();
            Press(exact, 3);
            Ticks(exact, PortalRules.GlimpseFrame);
            Press(exact, 3);
            exact.Tick();
            Assert.AreEqual(PortalRules.ExactTimes, Through(exact).Last().Amount);

            BattleSimulation tierOne = Fight();
            Press(tierOne, 1);
            Assert.IsFalse(Press(tierOne, 1, 0, out _), "tier 1 cannot stop the reel");
        }

        [Test]
        public void TheReelChangesKindEveryGlimpseRoundTheRing()
        {
            for (int slot = 0; slot < PortalRules.Reel.Count; slot++)
                Assert.AreNotEqual(PortalRules.KindOf(PortalRules.At(slot)), PortalRules.KindOf(PortalRules.At(slot + 1)), "slot " + slot);
            Assert.AreEqual(5, PortalRules.Of(PortalKind.DoT).Count);
            Assert.AreEqual(3, PortalRules.Of(PortalKind.HoT).Count);
            Assert.AreEqual(4, PortalRules.Of(PortalKind.Dps).Count);
        }

        [Test]
        public void OldFlameSwingsFiveTimesOneAfterTheOtherOnTheMenEachNames()
        {
            // Healthy men on both sides, so nobody falls while the swings run.
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Summon(sim, PortalThing.OldFlame);
            long landed = Through(sim).Last().Tick;
            Assert.AreEqual(PortalRules.FlameTicks, sim.RiftFlameFor(0), "the swings are coming");
            Ticks(sim, PortalRules.FlameTicks + 2);
            Assert.AreEqual(0, sim.RiftFlameFor(0), "all five have swung");

            string name = PortalRules.Name(PortalThing.OldFlame);
            int theirs = Side(sim, 1).Count();
            int hits = 0;
            for (int k = 0; k < PortalRules.Swings; k++)
            {
                string swing = PortalRules.SwingNames[k];
                long starts = landed + PortalRules.SwingFirstTicks + k * PortalRules.SwingGapTicks;
                List<BattleEvent> named = sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == swing).ToList();
                Assert.IsTrue(named.All(e => e.Tick == starts && e.Amount == k + 1 && e.ActorSide == 0), swing + " starts on its beat");
                Assert.AreEqual(k == 0 ? (theirs + 1) / 2 : theirs, named.Count, swing + (k == 0 ? " reaches half of them" : " reaches them all"));
                Assert.IsTrue(named.All(e => Unit(sim, e.TargetId).Side == 1), swing + " only at their men");
                string[] landedOn = sim.Events.Where(e => e.Kind == BattleEventKind.Hit && e.Detail == name &&
                    e.Tick == starts + PortalRules.SwingHitTicks).Select(e => e.TargetId).ToArray();
                CollectionAssert.AreEquivalent(named.Select(e => e.TargetId).ToArray(), landedOn, swing + " lands a second later on the men it named");
                hits += landedOn.Length;
            }
            Assert.AreEqual(hits, sim.Events.Count(e => e.Kind == BattleEventKind.Hit && e.Detail == name), "no other Old Flame hits");
            Assert.IsFalse(sim.Events.Any(e => e.Kind == BattleEventKind.Mark && e.Detail == name), "no weather laid on them any more");
        }

        [Test]
        public void AnExactStopMakesOldFlamesSwingsTwiceAsHard()
        {
            int Rain(bool exact)
            {
                BattleSimulation sim = Fight(41UL, 20000, 20000);
                Summon(sim, PortalThing.OldFlame, exact);
                Assert.AreEqual(exact ? PortalRules.ExactTimes : 1, Through(sim).Last().Amount);
                long rain = Through(sim).Last().Tick + PortalRules.SwingFirstTicks + 2 * PortalRules.SwingGapTicks + PortalRules.SwingHitTicks;
                Ticks(sim, PortalRules.FlameTicks + 2);
                return sim.Events.First(e => e.Kind == BattleEventKind.Hit && e.Detail == PortalRules.Name(PortalThing.OldFlame) &&
                    e.Tick == rain && e.TargetId == "b.warden").Amount;
            }
            Assert.AreEqual(2 * Rain(false), Rain(true));
        }

        [Test]
        public void RiftDamageNeverLandsTheKillingBlow()
        {
            // Still Loyal at tier 3 is two swings of half his health each: all of it, and he keeps 1.
            BattleSimulation sim = Fight();
            Summon(sim, PortalThing.StillLoyal, exact: true);
            string name = PortalRules.Name(PortalThing.StillLoyal);
            BattleUnit loyalTo = Unit(sim, sim.Events.Last(e => e.Kind == BattleEventKind.Hit && e.Detail == name).TargetId);
            Assert.AreEqual(PortalRules.ExactTimes, Through(sim).Last().Amount);
            Assert.IsTrue(loyalTo.Alive);
            Assert.AreEqual(1, loyalTo.Hp);
            Assert.IsFalse(sim.Events.Any(e => e.Kind == BattleEventKind.Kill && e.Detail == name));
        }

        [Test]
        public void HomeAirHealsOursAndOnlyOurs()
        {
            BattleSimulation sim = Fight(41UL, 2000, 2000, theirPower: 400);
            Ticks(sim, 20 * Second);
            Summon(sim, PortalThing.HomeAir);
            Ticks(sim, PortalRules.StayTicks + 1);
            string name = PortalRules.Name(PortalThing.HomeAir);
            List<BattleEvent> heals = sim.Events.Where(e => e.Kind == BattleEventKind.Heal && e.Detail == name).ToList();
            Assert.Greater(heals.Count, 0);
            Assert.IsTrue(heals.All(e => Unit(sim, e.TargetId).Side == 0 && e.ActorSide == 0));
        }

        [Test]
        public void EachHomeAirHealStartsAsItsBallPops()
        {
            // Jacob, 25 Nov 2026: "Yes" (each heal starts when the locked film's ball pops at his feet).
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Ticks(sim, 2 * Second);
            Summon(sim, PortalThing.HomeAir);
            long landed = Through(sim).Last().Tick;
            BattleUnit[] ours = Side(sim, 0).Where(u => u.Alive).ToArray();
            int all = PortalRules.AirTicks(ours.Length);
            Assert.AreEqual(all, sim.RiftAirFor(0), "the balls are coming");
            Assert.IsFalse(ours.Any(u => u.Statuses[StatusKind.HomeAir].On), "no heal before a ball pops");
            Ticks(sim, all);
            Assert.AreEqual(0, sim.RiftAirFor(0), "every ball has popped");

            string name = PortalRules.Name(PortalThing.HomeAir);
            for (int i = 0; i < ours.Length; i++)
            {
                long leaves = landed + PortalRules.BallFirstTicks + i * PortalRules.BallGapTicks;
                BattleEvent ball = sim.Events.Single(e => e.Kind == BattleEventKind.Rift && e.Detail == PortalRules.BallDetail && e.Amount == i + 1);
                Assert.AreEqual(leaves, ball.Tick, "ball " + (i + 1) + " leaves on its beat");
                Assert.AreEqual(ours[i].Id, ball.TargetId, "ball " + (i + 1) + " goes to our men in setup order");
                BattleEvent mark = sim.Events.Single(e => e.Kind == BattleEventKind.Mark && e.Detail == name && e.TargetId == ball.TargetId);
                Assert.AreEqual(43 + 4 * i, mark.Tick - landed, "his heal starts as his ball pops, on the film's frame");
                Assert.AreEqual(PortalRules.StayTicks, mark.Amount, "for 4 s");
            }

            Ticks(sim, PortalRules.StayTicks + 1);
            List<BattleEvent> heals = sim.Events.Where(e => e.Kind == BattleEventKind.Heal && e.Detail == name).ToList();
            Assert.Greater(heals.Count, 0, "someone was hurt");
            foreach (BattleEvent heal in heals)
            {
                long popped = sim.Events.Single(e => e.Kind == BattleEventKind.Mark && e.Detail == name && e.TargetId == heal.TargetId).Tick;
                long after = heal.Tick - popped;
                Assert.IsTrue(after % Second == 0 && after >= Second && after <= PortalRules.StayTicks,
                    heal.TargetId + " heals on the seconds from his pop, not " + after);
            }
        }

        [Test]
        public void PestControlsDronesThrowAtRandomMenOnceASecondAndJoltThem()
        {
            // Eight of theirs, so four drones a second have men to pick from.
            BattleSimulation sim = Fight(extra: 4);
            Summon(sim, PortalThing.PestControl);
            long landed = Through(sim).Last().Tick;
            Assert.AreEqual(PortalRules.StayTicks, sim.RiftDronesFor(0), "the drones are out");
            Assert.IsTrue(Side(sim, 1).All(u => u.StunTicks == 0), "nobody jolted before they throw");

            string name = PortalRules.Name(PortalThing.PestControl);
            List<BattleEvent> Throws() => sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == name && e.TargetId.Length > 0).ToList();
            while (Throws().Count == 0) sim.Tick();
            BattleUnit[] jolted = Throws().Select(e => Unit(sim, e.TargetId)).ToArray();
            Assert.IsTrue(jolted.All(u => u.StunTicks > 0), "each throw jolts its man");
            int at = sim.Events.Count;
            Ticks(sim, PortalRules.DroneJoltTicks);
            // A plain swing has no detail; a trap he laid before can still spring.
            Assert.IsFalse(sim.Events.Skip(at).Any(e => (e.Kind == BattleEventKind.Hit || e.Kind == BattleEventKind.Miss) &&
                e.Detail.Length == 0 && jolted.Any(u => u.Id == e.ActorId)), "the jolted don't swing");
            Assert.IsTrue(jolted.All(u => u.StunTicks == 0), "only half a second");

            Ticks(sim, PortalRules.StayTicks + 2);
            Assert.AreEqual(0, sim.RiftDronesFor(0), "gone back through");
            List<BattleEvent> throws = Throws();
            Assert.AreEqual(4 * PortalRules.Drones, throws.Count, "every drone throws once a second for 4 s");
            for (int s = 1; s <= 4; s++)
            {
                BattleEvent[] volley = throws.Where(e => e.Tick == landed + s * Second).ToArray();
                CollectionAssert.AreEqual(Enumerable.Range(1, PortalRules.Drones).ToArray(), volley.Select(e => e.Amount).ToArray(),
                    "second " + s + ", drones in order");
                Assert.AreEqual(PortalRules.Drones, volley.Select(e => e.TargetId).Distinct().Count(), "second " + s + ", a man each");
            }
            Assert.IsTrue(throws.All(e => Unit(sim, e.TargetId).Side == 1 && e.ActorSide == 0), "only at their men");
            // Each drone aims half a second before its throw, at the man it then hits (24 Nov: the screen shows the shot first).
            List<BattleEvent> aims = sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == PortalRules.AimDetail).ToList();
            Assert.AreEqual(throws.Count, aims.Count, "one aim a throw");
            for (int s = 1; s <= 4; s++)
            {
                BattleEvent[] aimed = aims.Where(e => e.Tick == landed + s * Second - PortalRules.DroneAimTicks).ToArray();
                BattleEvent[] hit = throws.Where(e => e.Tick == landed + s * Second).ToArray();
                CollectionAssert.AreEqual(aimed.Select(e => e.Amount + ">" + e.TargetId).ToArray(),
                    hit.Select(e => e.Amount + ">" + e.TargetId).ToArray(), "second " + s + ", half a second ahead");
            }
            Assert.Greater(throws.Select(e => e.TargetId).Distinct().Count(), PortalRules.Drones, "picked at random, not the same four");
            Assert.AreEqual(throws.Count, sim.Events.Count(e => e.Kind == BattleEventKind.Hit && e.Detail == name), "every throw lands");

            BattleSimulation exact = Fight(extra: 4);
            Summon(exact, PortalThing.PestControl, exact: true);
            Assert.AreEqual(PortalRules.ExactTimes * PortalRules.StayTicks, exact.RiftDronesFor(0), "an exact stop keeps them out twice as long");
        }

        [Test]
        public void SomethingLargeRoarsLaterAndShakesTheConeAndOnlyTheCone()
        {
            // Healthy men on both sides, so nobody falls before it roars (Jacob, 24 Nov 2026: "Yes, change it").
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Summon(sim, PortalThing.SomethingLarge);
            long landed = Through(sim).Last().Tick;
            string name = PortalRules.Name(PortalThing.SomethingLarge);
            Assert.AreEqual(PortalRules.RoarTicks, sim.RiftRoarIn(0), "its hands tear the rift open first");
            Ticks(sim, PortalRules.RoarTicks - 1);
            Assert.IsFalse(Side(sim, 1).Any(u => u.Statuses[StatusKind.Quake].On || u.StunTicks > 0), "nothing before it roars");
            Ticks(sim, 1);
            Assert.AreEqual(0, sim.RiftRoarIn(0), "it has roared");

            BattleUnit[] quaking = Side(sim, 1).Where(u => u.Statuses[StatusKind.Quake].On).ToArray();
            Assert.Greater(quaking.Length, 0);
            Assert.Less(quaking.Length, Side(sim, 1).Count(), "the cone misses the edge of their front");
            Assert.IsTrue(quaking.All(u => u.StunTicks > 0), "the roar knocks them flat");
            List<BattleEvent> marks = sim.Events.Where(e => e.Kind == BattleEventKind.Mark && e.Detail == name).ToList();
            Assert.IsTrue(marks.All(e => e.Tick == landed + PortalRules.RoarTicks && e.Amount == PortalRules.StayTicks),
                "laid as it roars, 2.6 s after it came through, for 4 s");
            CollectionAssert.AreEquivalent(quaking.Select(u => u.Id).ToArray(), marks.Select(e => e.TargetId).ToArray(),
                "a mark on each man it shakes");
        }

        [Test]
        public void AnExactStopKeepsSomethingLargesQuakeTwiceAsLong()
        {
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Summon(sim, PortalThing.SomethingLarge, exact: true);
            Ticks(sim, PortalRules.RoarTicks);
            BattleEvent mark = sim.Events.First(e => e.Kind == BattleEventKind.Mark && e.Detail == PortalRules.Name(PortalThing.SomethingLarge));
            Assert.AreEqual(PortalRules.ExactTimes * PortalRules.StayTicks, mark.Amount);
        }

        [Test]
        public void ColdLightBlowsThemAllUpAtOnceWhenTheFilmsBurstsGoOff()
        {
            // Healthy men on both sides, so nobody falls before the bursts (Jacob, 28 Nov 2026: "Yes, change it").
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Summon(sim, PortalThing.ColdLight);
            long landed = Through(sim).Last().Tick;
            string name = PortalRules.Name(PortalThing.ColdLight);
            Assert.AreEqual(62, PortalRules.LightTicks, "frame 62 of the locked film, 2.07 s");
            Assert.AreEqual(PortalRules.LightTicks, sim.RiftLightIn(0), "the eye opens and looks first");
            Ticks(sim, PortalRules.LightTicks - 1);
            Assert.IsFalse(sim.Events.Any(e => e.Kind == BattleEventKind.Hit && e.Detail == name), "nothing before the bursts");
            Ticks(sim, 1);
            Assert.AreEqual(0, sim.RiftLightIn(0), "the bursts have gone off");

            List<BattleEvent> hits = sim.Events.Where(e => e.Kind == BattleEventKind.Hit && e.Detail == name).ToList();
            Assert.IsTrue(hits.All(e => e.Tick == landed + PortalRules.LightTicks && e.ActorSide == 0), "all at once, 2.07 s in");
            CollectionAssert.AreEquivalent(Side(sim, 1).Where(u => u.Alive).Select(u => u.Id).ToArray(),
                hits.Select(e => e.TargetId).ToArray(), "one burst under every man of theirs, none of ours");
        }

        [Test]
        public void AnExactStopMakesColdLightTwiceAsHard()
        {
            int Burst(bool exact)
            {
                BattleSimulation sim = Fight(41UL, 20000, 20000);
                Summon(sim, PortalThing.ColdLight, exact);
                Ticks(sim, PortalRules.LightTicks);
                return sim.Events.First(e => e.Kind == BattleEventKind.Hit && e.Detail == PortalRules.Name(PortalThing.ColdLight) &&
                    e.TargetId == "b.warden").Amount;
            }
            Assert.AreEqual(2 * Burst(false), Burst(true));
        }

        [Test]
        public void ShortNoticeStrikesOnTheFilmsBeats()
        {
            // Healthy men on both sides, so nobody falls before the last strike (Jacob, 28 Nov 2026: "Yes, change it").
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Summon(sim, PortalThing.ShortNotice);
            long landed = Through(sim).Last().Tick;
            string name = PortalRules.Name(PortalThing.ShortNotice);
            Assert.AreEqual(PortalRules.VolunteerStrikes, PortalRules.StrikeTicks.Count);
            CollectionAssert.AreEqual(new[] { 96, 126, 158 }, PortalRules.StrikeTicks.ToArray(),
                "frames 96, 126 and 158 of the locked film, 3.2, 4.2 and 5.3 s");
            Assert.AreEqual(PortalRules.NoticeTicks, sim.RiftNoticeFor(0), "they burst out and size them up first");
            Ticks(sim, PortalRules.StrikeTicks[0] - 1);
            Assert.IsFalse(sim.Events.Any(e => e.Kind == BattleEventKind.Hit && e.Detail == name), "nothing before the first strike");
            Ticks(sim, PortalRules.NoticeTicks - PortalRules.StrikeTicks[0] + 1);
            Assert.AreEqual(0, sim.RiftNoticeFor(0), "they have gone back through");

            List<BattleEvent> hits = sim.Events.Where(e => e.Kind == BattleEventKind.Hit && e.Detail == name).ToList();
            CollectionAssert.AreEqual(
                PortalRules.StrikeTicks.SelectMany(t => Enumerable.Repeat(landed + t, PortalRules.Volunteers)).ToArray(),
                hits.Select(e => (long)e.Tick).ToArray(), "both strike on each beat, and nothing else");
            Assert.IsTrue(hits.All(e => Unit(sim, e.TargetId).Side == 1 && e.ActorSide == 0), "only their men");
        }

        [Test]
        public void AnExactStopMakesShortNoticeTwiceAsHard()
        {
            Dictionary<string, int> FirstStrike(bool exact)
            {
                BattleSimulation sim = Fight(41UL, 20000, 20000);
                Summon(sim, PortalThing.ShortNotice, exact);
                long landed = Through(sim).Last().Tick;
                Ticks(sim, PortalRules.StrikeTicks[0]);
                return sim.Events.Where(e => e.Kind == BattleEventKind.Hit && e.Detail == PortalRules.Name(PortalThing.ShortNotice) &&
                    e.Tick == landed + PortalRules.StrikeTicks[0]).ToDictionary(e => e.TargetId, e => e.Amount);
            }
            Dictionary<string, int> plain = FirstStrike(false), exactly = FirstStrike(true);
            string[] both = plain.Keys.Intersect(exactly.Keys).OrderBy(k => k, StringComparer.Ordinal).ToArray();
            Assert.Greater(both.Length, 0, "the same man struck both times");
            foreach (string id in both) Assert.AreEqual(2 * plain[id], exactly[id], id);
        }

        // Brings The Four Blessings through and waits until the last seal has landed.
        private static void Blessed(BattleSimulation sim, bool exact = false)
        {
            Summon(sim, PortalThing.FourBlessings, exact);
            Ticks(sim, PortalRules.BlessTicks);
        }

        [Test]
        public void TheFourBlessingsCurseFourMenOneEach()
        {
            BattleSimulation sim = Fight();
            Blessed(sim);
            StatusKind[] four = { StatusKind.Penance, StatusKind.Claimed, StatusKind.Fuse, StatusKind.Collar };
            foreach (StatusKind curse in four)
                Assert.AreEqual(1, Side(sim, 1).Count(u => u.Statuses[curse].On), curse.ToString());
            Assert.IsTrue(Side(sim, 1).All(u => four.Count(c => u.Statuses[c].On) <= 1), "one each");
        }

        [Test]
        public void EachBlessingLandsAsItsSealDoes()
        {
            // Jacob, 24 Nov 2026: "Yes, change it" (the curses land when the locked film's seals arrive).
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Summon(sim, PortalThing.FourBlessings);
            long landed = Through(sim).Last().Tick;
            Assert.AreEqual(PortalRules.BlessTicks, sim.RiftSealsFor(0), "the seals are coming");
            Assert.IsFalse(Side(sim, 1).Any(u => PortalRules.SealOrder.Any(c => u.Statuses[c].On)), "nothing before a seal lands");
            Ticks(sim, PortalRules.BlessTicks);
            Assert.AreEqual(0, sim.RiftSealsFor(0), "all four have landed");
            for (int i = 0; i < PortalRules.SealOrder.Count; i++)
            {
                long leaves = landed + PortalRules.SealFirstTicks + i * PortalRules.SealGapTicks;
                BattleEvent seal = sim.Events.Single(e => e.Kind == BattleEventKind.Rift && e.Detail == PortalRules.SealDetail && e.Amount == i + 1);
                Assert.AreEqual(leaves, seal.Tick, "seal " + (i + 1) + " leaves on its beat");
                string curse = PortalRules.Name(PortalRules.SealOrder[i]);
                BattleEvent mark = sim.Events.Single(e => e.Kind == BattleEventKind.Mark && e.Detail == curse);
                Assert.AreEqual(leaves + PortalRules.SealFlyTicks, mark.Tick, curse + " lands as its seal does");
                Assert.AreEqual(seal.TargetId, mark.TargetId, curse + " lands on the man its seal flew to");
                Assert.AreEqual(1, Unit(sim, mark.TargetId).Side, curse + " on their man");
            }
        }

        [Test]
        public void ClaimedFallsToTheNextBlowFromUs()
        {
            BattleSimulation sim = Fight();
            Blessed(sim);
            BattleUnit claimed = Side(sim, 1).First(u => u.Statuses[StatusKind.Claimed].On);
            Assert.IsTrue(sim.TryApply(new SimCommand(1, sim.CurrentTick, 1, Directives.CommandKind, "0", claimed.Id, 0, 0, "FocusFire"),
                out string failure), failure);
            int at = sim.Events.Count;
            while (claimed.Statuses[StatusKind.Claimed].On && !sim.IsFinished) sim.Tick();
            if (!sim.Events.Skip(at).Any(e => e.Kind == BattleEventKind.Hit && e.TargetId == claimed.Id && e.ActorSide == 0 && e.ActorId.Length > 0))
                Assert.Inconclusive("nobody of ours struck him while he was claimed");
            Assert.IsFalse(claimed.Alive, "claimed, and our blow took him");
        }

        [Test]
        public void ConversionTurnsHimOnHisOwnSide()
        {
            BattleSimulation sim = Fight();
            Blessed(sim);
            BattleUnit turned = Side(sim, 1).First(u => u.Statuses[StatusKind.Collar].On);
            int at = sim.Events.Count;
            Ticks(sim, PortalRules.StayTicks);
            Assert.IsTrue(sim.Events.Skip(at).Any(e => (e.Kind == BattleEventKind.Hit || e.Kind == BattleEventKind.Miss) &&
                e.ActorId == turned.Id && Unit(sim, e.TargetId).Side == 1), "he swung at his own");
        }

        [Test]
        public void ShortFuseBlowsUpOnHisOwnMenAndLeavesHimStanding()
        {
            BattleSimulation sim = Fight();
            Blessed(sim);
            BattleUnit bomb = Side(sim, 1).First(u => u.Statuses[StatusKind.Fuse].On);
            int hpBefore = bomb.Hp;
            Ticks(sim, PortalRules.FuseTicks);
            string name = PortalRules.Name(StatusKind.Fuse);
            BattleEvent blew = sim.Events.Last(e => e.Kind == BattleEventKind.Rift && e.TargetId == bomb.Id);
            Assert.AreEqual(name, blew.Detail);
            List<BattleEvent> blast = sim.Events.Where(e => e.Kind == BattleEventKind.Hit && e.Detail == name).ToList();
            Assert.AreEqual(blew.Amount, blast.Count);
            Assert.IsTrue(blast.All(e => Unit(sim, e.TargetId).Side == 1 && e.TargetId != bomb.Id), "his own men, never him");
        }

        [Test]
        public void PenanceCutsTheManForEveryBlowHeLands()
        {
            BattleSimulation sim = Fight();
            Blessed(sim);
            BattleUnit hooked = Side(sim, 1).First(u => u.Statuses[StatusKind.Penance].On);
            int at = sim.Events.Count;
            Ticks(sim, PortalRules.StayTicks);
            List<BattleEvent> after = sim.Events.Skip(at).ToList();
            int blows = after.Count(e => e.Kind == BattleEventKind.Hit && e.ActorId == hooked.Id);
            int cuts = after.Count(e => e.Kind == BattleEventKind.Hit && e.TargetId == hooked.Id && e.Detail == PortalRules.Name(StatusKind.Penance));
            Assert.Greater(blows, 0);
            Assert.AreEqual(blows, cuts);
        }

        // A seed whose first tier 1 roll is Cat Detail, so the cats come at the first press.
        private static ulong CatSeed()
        {
            for (ulong seed = 1; ; seed++)
            {
                var dice = DeterministicRng.ForStream(seed, SimStream.Rift);
                IReadOnlyList<PortalThing> things = PortalRules.Of((PortalKind)dice.Next(3));
                if (things[dice.Next(things.Count)] == PortalThing.CatDetail) return seed;
            }
        }

        [Test]
        public void TheArchdukeHealsTheHalfOfUsLeaningOnHim()
        {
            BattleSimulation sim = Fight(CatSeed(), 2000, 2000, theirPower: 400);
            Ticks(sim, 11 * Second);
            Press(sim);
            Ticks(sim, PortalRules.SpinTicks);
            Assert.AreEqual(PortalThing.CatDetail, sim.RiftLast(0));
            Assert.IsFalse(Side(sim, 0).Any(u => u.Statuses[StatusKind.Fur].On), "nobody leans on him before his slam");
            Ticks(sim, PortalRules.SlamTicks);
            BattleUnit[] standing = Side(sim, 0).Where(u => u.Alive).ToArray();
            BattleUnit[] leaning = standing.Where(u => u.Statuses[StatusKind.Fur].On).ToArray();
            Assert.AreEqual((standing.Length + 1) / 2, leaning.Length, "half of us, rounded up");
            Ticks(sim, PortalRules.StayTicks);
            string name = PortalRules.Name(StatusKind.Fur);
            List<BattleEvent> heals = sim.Events.Where(e => e.Kind == BattleEventKind.Heal && e.Detail == name).ToList();
            Assert.Greater(heals.Count, 0);
            Assert.IsTrue(heals.All(e => leaning.Any(u => u.Id == e.TargetId)), "only those leaning on him");
        }

        [Test]
        public void NinthCutsTheirFrontThreeOnTheFilmsBeatsAndTheHealLandsWithTheSlam()
        {
            // Jacob, 25 Nov 2026: "Yes, change it" (Ninth's combo hits their men, and the heal lands with the locked film's slam).
            BattleSimulation sim = Fight(41UL, 20000, 20000);
            Ticks(sim, 2 * Second);
            Summon(sim, PortalThing.CatDetail);
            long landed = Through(sim).Last().Tick;
            BattleUnit[] ours = Side(sim, 0).Where(u => u.Alive).ToArray();
            Assert.AreEqual(PortalRules.SlamTicks, sim.RiftSlamIn(0), "the fist is coming");
            Assert.IsTrue(ours.All(u => u.Statuses[StatusKind.SpareLife].On), "Ninth's spare life comes with the cats");
            Assert.IsFalse(ours.Any(u => u.Statuses[StatusKind.Fur].On), "no heal before the slam");
            Ticks(sim, PortalRules.SlamTicks);
            Assert.AreEqual(0, sim.RiftSlamIn(0), "the fist has landed");

            List<BattleEvent> beats = sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == PortalRules.ComboDetail).ToList();
            CollectionAssert.AreEqual(new long[] { 58, 64, 70, 77, 85, 95 }, beats.Select(e => (long)e.Tick - landed), "on the film's frames");
            CollectionAssert.AreEqual(new[] { 1, 2, 3, 4, 5, 6 }, beats.Select(e => e.Amount), "the beat as the amount");

            string name = PortalRules.Name(PortalThing.CatDetail);
            List<BattleEvent> cuts = sim.Events.Where(e => e.Kind == BattleEventKind.Hit && e.Detail == name).ToList();
            CollectionAssert.AreEquivalent(new[] { "b.warden", "b.skirmisher", "b.trapper" }, cuts.Select(e => e.TargetId).Distinct(),
                "the three of theirs nearest our line, never the marksman behind them");
            Assert.AreEqual(6, cuts.Count(e => e.TargetId == beats[0].TargetId), "the nearest takes every beat");
            CollectionAssert.AreEqual(new[] { 6, 4, 2 }, cuts.GroupBy(e => e.TargetId).Select(g => g.Count()).OrderByDescending(n => n));
            foreach (BattleEvent cut in cuts)
            {
                int percent = (long)cut.Tick - landed == 95 ? PortalRules.FinisherPercent : PortalRules.ComboPercent;
                Assert.AreEqual(Unit(sim, cut.TargetId).MaxHp * percent / 100, cut.Amount, "a share of his health, the finisher's twice");
                Assert.AreEqual(0, cut.ActorSide);
            }

            string fur = PortalRules.Name(StatusKind.Fur);
            List<BattleEvent> leaning = sim.Events.Where(e => e.Kind == BattleEventKind.Mark && e.Detail == fur).ToList();
            Assert.AreEqual((ours.Length + 1) / 2, leaning.Count, "half of us lean on him");
            Assert.IsTrue(leaning.All(e => (long)e.Tick - landed == 114 && e.Amount == PortalRules.StayTicks),
                "his heal is laid as the fist lands, on the film's frame, for 4 s");

            Ticks(sim, PortalRules.StayTicks + 1);
            foreach (BattleEvent heal in sim.Events.Where(e => e.Kind == BattleEventKind.Heal && e.Detail == fur))
            {
                long after = heal.Tick - landed - 114;
                Assert.IsTrue(after % Second == 0 && after >= Second && after <= PortalRules.StayTicks,
                    heal.TargetId + " heals on the seconds from the slam, not " + after);
            }
        }

        [Test]
        public void NinthStandsAManBackUpOnce()
        {
            // Our men soft and theirs heavy, so men of ours drop while the lean cat walks the line.
            BattleSimulation sim = Fight(CatSeed(), 60, 2000, theirPower: 600);
            Press(sim);
            Ticks(sim, PortalRules.SpinTicks);
            Assert.IsTrue(Side(sim, 0).All(u => !u.Alive || u.Statuses[StatusKind.SpareLife].On), "the lean cat walks the whole line");
            Ticks(sim, PortalRules.StayTicks);
            string ninth = PortalRules.Name(StatusKind.SpareLife);
            List<BattleEvent> stood = sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == ninth).ToList();
            Assert.Greater(stood.Count, 0, "a man dropped and got back up");
            Assert.AreEqual(stood.Count, stood.Select(e => e.TargetId).Distinct().Count(), "once each");
            foreach (BattleEvent e in stood)
                Assert.AreEqual(Unit(sim, e.TargetId).MaxHp * PortalRules.SpareLifePercent / 100, e.Amount, "a quarter of his health");
        }

        [Test]
        public void CarePackagesCapsulesLandByOurMostHurtThreeAndEachHealsAsHeReachesIt()
        {
            // Jacob, 25 Nov 2026: "Yes, change it" (the sim matches the locked film: capsules in the sand by our hurt men, each
            // man walks to his, and three different heals land as each reaches his).
            BattleSimulation sim = Fight(41UL, 4000, 4000, theirPower: 400);
            Ticks(sim, 8 * Second);
            Summon(sim, PortalThing.CarePackage);
            long landed = Through(sim).Last().Tick;
            string name = PortalRules.Name(PortalThing.CarePackage);
            Assert.AreEqual(PortalRules.CareTicks, sim.RiftCareFor(0), "the capsules are coming");
            Assert.IsFalse(sim.Events.Any(e => e.Kind == BattleEventKind.Heal && e.Detail == name), "no heal as it comes through");
            Ticks(sim, PortalRules.CareTicks);
            Assert.AreEqual(0, sim.RiftCareFor(0), "every man is back in his place");
            Ticks(sim, 2 * Second);

            List<BattleEvent> capsules = sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == PortalRules.CapsuleDetail).ToList();
            CollectionAssert.AreEqual(new long[] { 124, 154, 184 }, capsules.Select(e => e.Tick - landed), "they stab into the sand on the film's frames");
            CollectionAssert.AreEqual(new[] { 1, 2, 3 }, capsules.Select(e => e.Amount), "the big heal, the ring, the every second one");
            Assert.AreEqual(3, capsules.Select(e => e.TargetId).Distinct().Count(), "one capsule a man");
            Assert.IsTrue(capsules.All(e => e.ActorSide == 0 && Unit(sim, e.TargetId).Side == 0), "only our men");
            List<BattleEvent> bursts = sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == PortalRules.BurstDetail).ToList();
            CollectionAssert.AreEqual(new long[] { 168, 188, 213 }, bursts.Select(e => e.Tick - landed), "each bursts as its man reaches it");
            CollectionAssert.AreEqual(capsules.Select(e => e.TargetId), bursts.Select(e => e.TargetId), "each man reaches his own");

            List<BattleEvent> heals = sim.Events.Where(e => e.Kind == BattleEventKind.Heal && e.Detail == name).ToList();
            Assert.IsTrue(heals.All(e => e.ActorSide == 0 && Unit(sim, e.TargetId).Side == 0), "it heals only ours");
            CollectionAssert.IsSubsetOf(heals.Select(e => e.Tick - landed).Distinct(), new long[] { 168, 188, 213, 243, 273 },
                "nothing heals but the bursts and the every second one's seconds");
            BattleEvent big = heals.Single(e => e.Tick - landed == 168);
            Assert.AreEqual(capsules[0].TargetId, big.TargetId, "the big heal is the most hurt man's alone");
            Assert.LessOrEqual(big.Amount, Unit(sim, big.TargetId).MaxHp * PortalRules.BigHealPercent / 100);
            List<BattleEvent> ring = heals.Where(e => e.Tick - landed == 188).ToList();
            Assert.IsTrue(ring.Any(e => e.TargetId == capsules[1].TargetId), "the ring heals the man who reached it");
            Assert.IsTrue(ring.All(e => e.Amount <= Unit(sim, e.TargetId).MaxHp * PortalRules.RingHealPercent / 100));
            BattleEvent kit = sim.Events.Single(e => e.Kind == BattleEventKind.Mark && e.Detail == name);
            Assert.AreEqual(capsules[2].TargetId, kit.TargetId, "the every second one stays with the third man");
            Assert.AreEqual(213, kit.Tick - landed, "from when he reaches it");
            Assert.AreEqual((PortalRules.SecondHeals - 1) * Second, kit.Amount, "two more seconds after the first heal");

            Assert.IsTrue(capsules.Any(c => sim.Events.Any(e => e.ActorId == c.TargetId && e.Kind == BattleEventKind.Hit && e.Tick < landed)),
                "they were fighting before");
            for (int i = 0; i < capsules.Count; i++)
            {
                long goes = landed + PortalRules.CapsuleLandTicks[i] + PortalRules.CapsuleGoTicks;
                long back = landed + PortalRules.CapsuleHomeTicks[i];
                string id = capsules[i].TargetId;
                List<BattleEvent> fought = sim.Events.Where(e => e.ActorId == id && e.Kind == BattleEventKind.Hit && e.Tick >= goes && e.Tick < back).ToList();
                Assert.AreEqual(0, fought.Count, id + " does not fight while he is away for his capsule" +
                    string.Concat(fought.Select(e => "; " + e.Detail + " on " + e.TargetId + " at " + (e.Tick - landed))));
            }
        }

        [Test]
        public void AnExactStopDoublesTheEverySecondCapsulesHealsNotTheOthers()
        {
            BattleSimulation sim = Fight(41UL, 4000, 4000, theirPower: 400);
            Ticks(sim, 8 * Second);
            Summon(sim, PortalThing.CarePackage, exact: true);
            long landed = Through(sim).Last().Tick;
            Ticks(sim, PortalRules.CareTicks + 4 * Second);
            string name = PortalRules.Name(PortalThing.CarePackage);
            List<BattleEvent> capsules = sim.Events.Where(e => e.Kind == BattleEventKind.Rift && e.Detail == PortalRules.CapsuleDetail).ToList();
            BattleEvent kit = sim.Events.Single(e => e.Kind == BattleEventKind.Mark && e.Detail == name);
            Assert.AreEqual(capsules[2].TargetId, kit.TargetId);
            Assert.AreEqual((2 * PortalRules.SecondHeals - 1) * Second, kit.Amount, "six heals in all, a second apart");
            List<BattleEvent> heals = sim.Events.Where(e => e.Kind == BattleEventKind.Heal && e.Detail == name).ToList();
            Assert.AreEqual(1, heals.Count(e => e.Tick - landed == 168), "still one big heal");
            CollectionAssert.IsSubsetOf(heals.Where(e => e.TargetId == kit.TargetId && e.Tick - landed >= 213).Select(e => e.Tick - landed),
                new long[] { 213, 243, 273, 303, 333, 363 });
        }

        [Test]
        public void TheHitsLandOnTheirMen()
        {
            foreach (PortalThing thing in PortalRules.Of(PortalKind.Dps))
            {
                // Healthy men, so the fight is still on when Short Notice's last strike lands, 5.3 s in.
                BattleSimulation sim = Fight(41UL, 20000, 20000);
                Summon(sim, thing);
                Ticks(sim, PortalRules.NoticeTicks);
                string name = PortalRules.Name(thing);
                List<BattleEvent> hits = sim.Events.Where(e => e.Kind == BattleEventKind.Hit && e.Detail == name).ToList();
                Assert.Greater(hits.Count, 0, name);
                Assert.IsTrue(hits.All(e => Unit(sim, e.TargetId).Side == 1 && e.ActorSide == 0), name);
            }
        }

        [Test]
        public void TheSamePressesReplayTheSameFight()
        {
            string[] Run()
            {
                BattleSimulation sim = Fight(99UL, 300, 300);
                Summon(sim, PortalThing.FourBlessings, exact: true);
                sim.RunUntilFinished();
                return new[] { sim.EventHash.ToString(CultureInfo.InvariantCulture), sim.OrderedStateSnapshot };
            }
            string[] first = Run();
            string[] second = Run();
            Assert.AreEqual(first[0], second[0]);
            Assert.AreEqual(first[1], second[1]);
        }
    }
}
