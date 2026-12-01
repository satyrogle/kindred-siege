using System.Collections;
using System.IO;
using System.Linq;
using KindredSiege.Sim.Battle;
using KindredSiege.Sim.Learning;

namespace KindredSiege.Slice
{
    public sealed partial class CampaignArtLoop
    {
        IEnumerator ValidatePortalPlayer()
        {
            string initialSavePath = _savePath;
            foreach(var thing in new[]{PortalThing.PestControl,PortalThing.OldGrace,PortalThing.OldFlame})
            {
                string label=thing.ToString();
                _fight=null;_playback=null;_campaign=FreshRoadPreview();
                _savePath=Path.Combine(_capture,label+"-active.txt");
                SetPage(Page.Offers);yield return null;
                Check(Click("offer-0"),label+" road choice");yield return null;
                Check(Click("start-fight"),label+" enter battle");yield return RealtimeQaWaitForBattle();
                _paused=true;_speed=0;_pilotOn=false;_portalTier=2;RefreshFight();
                yield return null; // The previous squad canvas is destroyed at the end of its frame.
                Capture(label+"-controls");
                Check(_orderTitle[1].key.Contains("PORTAL SMACK"),label+" title "+_orderTitle[1].key);
                Check(_buttons["order-1"].interactable,label+" button two available");
                Check(Click("order-1"),label+" press button two");
                Check(ViewSim.RiftSpinning(0),label+" reel opened");
                while(ViewSim.RiftSpinning(0)&&ViewSim.RiftGlimpse(0)!=thing)HudTicks(1);
                Check(ViewSim.RiftGlimpse(0)==thing&&Click("order-1"),label+" stop on visible glimpse");
                HudTicks(1);RefreshFight();DrawBattle();
                Check(ViewSim.RiftLast(0)==thing&&!_buttons["order-1"].interactable,label+" cooldown and receipt");
                for(int i=0;i<240&&!_fight.Over;i++)
                {
                    HudTicks(1);DrawBattle();
                    if(i==24)
                    {
                        if(thing==PortalThing.PestControl)
                            Check(_portalRecent.Any(e=>e.Detail==PortalRules.AimDetail)&&_portalUsed>=4,"assigned drones drawn");
                        if(thing==PortalThing.OldGrace)
                            Check(_graceBodies.Values.Any(g=>g.image.enabled&&g.distance!=null),"void fire follows a marked body");
                        if(thing==PortalThing.OldFlame)
                            Check(_portalRecent.Any(e=>e.Detail==PortalRules.SwingNames[0])&&_portalUsed>0,"twister layers drawn from its swing event");
                    }
                    if(i==24||i==31||i==61||i==100||i==210)
                    {
                        string state=ViewSim.OrderedStateSnapshot;
                        string save=CampaignSave.Write(_campaign);
                        var restored=CampaignSave.Read(save,ReviewTuning);
                        Check(restored.Active!=null&&restored.Active.Sim.OrderedStateSnapshot==state,label+" save reload tick "+i);
                        yield return null;Capture(label+"-"+i);
                    }
                    if(i%20==0)yield return null;
                }
                Check(_portalRecent.Any(e=>e.Detail==PortalRules.Name(thing)),label+" sim effect received");
                yield return Rules46FightAndReplay(label);
            }
            SetPage(Page.Title);_playback=null;_fight=null;
            _savePath=initialSavePath;
            yield return ValidateRules46();
        }
    }
}
