using System;
using System.Collections.Generic;
using KindredSiege.Sim;
using KindredSiege.Sim.Battle;
using UnityEngine;
using UnityEngine.UI;

namespace KindredSiege.Slice
{
    public sealed partial class CampaignArtLoop
    {
        // Progression does not yet award relic tiers. Only the isolated review can override tier one.
        int _portalTier = PortalRules.MinTier;
        bool PortalControl => _playback == null && _fight != null && _fight.RulesVersion >= 46 &&
            _fight.Encounter.Kind != KindredSiege.Sim.Learning.EncounterKind.Tutorial;

        [Serializable] sealed class PortalFrame { public string tex; public int x,y,w,h,dx,dy,ms; }
        [Serializable] sealed class PortalClip { public string name; public int start; public PortalFrame[] frames; }
        [Serializable] sealed class PortalAtlas { public PortalClip[] clips; }
        readonly Dictionary<string,PortalClip> _portalClips = new Dictionary<string,PortalClip>();
        readonly Dictionary<string,Texture2D> _portalPages = new Dictionary<string,Texture2D>();
        readonly List<RawImage> _portalImages = new List<RawImage>();
        readonly List<BattleEvent> _portalRecent = new List<BattleEvent>();
        int _portalCursor, _portalUsed;

        void ClearPortal()
        {
            _portalRecent.Clear();
            _portalCursor = 0;
            _portalImages.Clear(); // Their stage is destroyed with the battle.
            ClearGrace();
        }

        void LoadPortalAtlas()
        {
            if (_portalClips.Count != 0) return;
            var asset = Resources.Load<TextAsset>("PortalSmack/clips");
            foreach (var clip in JsonUtility.FromJson<PortalAtlas>(asset.text).clips)
                _portalClips.Add(clip.name,clip);
        }

        RawImage PortalImage(Transform layer)
        {
            if (_portalUsed == _portalImages.Count)
                _portalImages.Add(Raw(layer,"Relic effect",0,0,1,1));
            var image = _portalImages[_portalUsed++];
            image.transform.SetParent(layer,false);
            image.enabled = true;
            image.material = null;
            image.color = Color.white;
            image.rectTransform.localScale = Vector3.one;
            image.rectTransform.localRotation = Quaternion.identity;
            image.rectTransform.anchorMin = image.rectTransform.anchorMax = image.rectTransform.pivot = new Vector2(0,1);
            return image;
        }

        // All positions below use the reference film's top-left pixel coordinates.
        void PortalSprite(string key, int age, Vector2 anchor, bool mirror=false, float angle=0, bool behind=false, bool loop=false)
        {
            LoadPortalAtlas();
            if (!_portalClips.TryGetValue(key,out var clip)) return;
            int ms = age * 1000 / SimClock.TicksPerSecond;
            ms -= clip.start * clip.frames[0].ms;
            if (ms < 0) return;
            if (loop)
            {
                int period=0;
                foreach(var frame in clip.frames) period+=frame.ms;
                ms %= period;
            }
            PortalFrame f=null;
            foreach(var frame in clip.frames)
            {
                if(ms<frame.ms){f=frame;break;}
                ms-=frame.ms;
            }
            if(f==null)return;
            if(!_portalPages.TryGetValue(f.tex,out var tex))
                _portalPages.Add(f.tex,tex=Resources.Load<Texture2D>("PortalSmack/"+f.tex));
            var im=PortalImage(_stage);
            im.texture=tex;
            im.uvRect=new Rect(f.x/(float)tex.width,1-(f.y+f.h)/(float)tex.height,f.w/(float)tex.width,f.h/(float)tex.height);
            var rect=im.rectTransform;
            rect.sizeDelta=new Vector2(f.w,f.h);
            rect.pivot=new Vector2(-f.dx/(float)f.w,1+f.dy/(float)f.h);
            rect.anchoredPosition=new Vector2(anchor.x,-anchor.y);
            rect.localRotation=Quaternion.Euler(0,0,-angle);
            rect.localScale=new Vector3(mirror?-1:1,1,1);
            PlacePortalLayer(rect,behind);
        }

        void PlacePortalLayer(RectTransform rt,bool behind)
        {
            int index=_readoutLayer.GetSiblingIndex();
            if(behind)foreach(var fig in _figures) index=Math.Min(index,fig.root.GetSiblingIndex());
            if(rt.GetSiblingIndex()<index)index--;
            rt.SetSiblingIndex(Math.Max(0,index));
        }

        static Vector2 PortalHead(Figure f) => new Vector2(f.root.anchoredPosition.x,-f.root.anchoredPosition.y-f.head*.82f);
        Vector2 PortalEdge(int side)
        {
            foreach(var f in _figures)if(f.unit.Side==side&&f.unit.IsLeader)return PortalHead(f)+new Vector2(side==0?-34:34,-20);
            return new Vector2(side==0?210:1200,410);
        }

        static bool IsPortalVisual(BattleEvent e) => e.Kind==BattleEventKind.Rift ||
            ((e.Kind==BattleEventKind.Mark||e.Kind==BattleEventKind.Hit) &&
            (e.Detail=="Old Grace"||e.Detail=="Old Flame"||e.Detail=="Pest Control"));

        void DrawPortal(BattleSimulation sim)
        {
            if(_readoutLayer==null)return;
            var events=sim.Events;
            for(;_portalCursor<events.Count;_portalCursor++)
                if(IsPortalVisual(events[_portalCursor]))_portalRecent.Add(events[_portalCursor]);
            long now=sim.CurrentTick;
            while(_portalRecent.Count>0&&now-_portalRecent[0].Tick>PortalRules.StayTicks*PortalRules.ExactTimes+24)
                _portalRecent.RemoveAt(0);
            _portalUsed=0;
            if(_portalRecent.Count!=0)
            {
                for(int side=0;side<2;side++)
                {
                    DrawDrones(sim,side);
                    DrawSwings(sim,side);
                }
                DrawPortalTargets(sim);
            }
            for(int i=_portalUsed;i<_portalImages.Count;i++)_portalImages[i].enabled=false;
        }

        void DrawDrones(BattleSimulation sim,int side)
        {
            long arrival=-1;
            foreach(var e in _portalRecent)
                if(e.Kind==BattleEventKind.Rift&&e.ActorSide==side&&e.Detail=="Pest Control"&&string.IsNullOrEmpty(e.TargetId))arrival=e.Tick;
            if(arrival<0)return;
            int remaining=sim.RiftDronesFor(side);
            for(int d=1;d<=PortalRules.Drones;d++)
            {
                BattleEvent? aim=null,prior=null,hit=null;
                foreach(var e in _portalRecent)
                {
                    if(e.Tick<arrival||e.Kind!=BattleEventKind.Rift||e.ActorSide!=side||e.Amount!=d)continue;
                    if(e.Detail==PortalRules.AimDetail){prior=aim;aim=e;}
                    if(e.Detail=="Pest Control"&&!string.IsNullOrEmpty(e.TargetId))hit=e;
                }
                Vector2 edge=PortalEdge(side);
                Vector2 spot=edge+new Vector2((side==0?1:-1)*(16+d*12),-8*d);
                Figure target=aim.HasValue?FindFigure(aim.Value.TargetId):null;
                int age=aim.HasValue?(int)(sim.CurrentTick-aim.Value.Tick):-1;
                int hitAge=hit.HasValue?(int)(sim.CurrentTick-hit.Value.Tick):999;
                if(remaining<=0&&hitAge>=10)continue;
                Vector2 head=target!=null?PortalHead(target):spot;
                float sign=head.x>720?-1:1;
                if(target!=null)spot=head+new Vector2(sign*46,-46);
                if(age>=0&&age<5)
                {
                    PortalRing(spot,age,5);
                    var prev=prior.HasValue?FindFigure(prior.Value.TargetId):null;
                    var from=prev!=null?PortalHead(prev):edge;
                    if(prev!=null)from+=new Vector2(from.x>720?-46:46,-46);
                    PortalRing(from,age,5);
                    if(age<3)continue;
                }
                if(remaining<=0)spot=Vector2.Lerp(spot,edge,Mathf.Clamp01(hitAge/9f));
                if(target!=null)PortalDisc(new Vector2(spot.x,-target.root.anchoredPosition.y),new Vector2(19,5),new Color(0,0,0,.27f));
                int travel=age-(PortalRules.DroneAimTicks-4);
                if(travel>=0&&travel<4)spot+=new Vector2(sign*(travel<2?3:4-travel),travel<2?-2:-1);
                bool left=head.x<spot.x;
                PortalSprite(age>=1&&age<=13?"drone-hot":"drone",(int)(sim.CurrentTick-arrival)+d*6,spot,left,0,false,true);
                Vector2 eye=spot+new Vector2(left?-4:3,-2);
                if(age>=1&&age<=13)PortalSprite("eye-charge",age-1,eye);
                if(travel>=0&&travel<4)
                {
                    float angle=Mathf.Atan2(head.y-eye.y,head.x-eye.x)*Mathf.Rad2Deg;
                    PortalSprite("muzzle-flash",travel,eye,false,angle);
                    PortalSprite("eye-bolt",travel,Vector2.Lerp(eye,head,travel/4f),false,angle,false,true);
                }
                if(hitAge<10)
                {
                    var victim=FindFigure(hit.Value.TargetId);
                    if(victim!=null)PortalSprite("hit-star-red",hitAge,PortalHead(victim));
                }
            }
        }

        void DrawSwings(BattleSimulation sim,int side)
        {
            for(int k=1;k<=PortalRules.SwingNames.Count;k++)
            {
                long start=-1;Vector2 centre=Vector2.zero;int count=0;
                foreach(var e in _portalRecent)
                {
                    if(e.ActorSide!=side||e.Kind!=BattleEventKind.Rift||e.Detail!=PortalRules.SwingNames[k-1])continue;
                    if(e.Tick!=start){start=e.Tick;centre=Vector2.zero;count=0;}
                    var f=FindFigure(e.TargetId);
                    if(f!=null){centre+=PortalHead(f);count++;}
                }
                if(start<0)continue;
                int age=(int)(sim.CurrentTick-start);
                if(age>62)continue;
                Vector2 offset=side==0?Vector2.zero:new Vector2(W,0);
                if(k==1&&count>0)
                {
                    // Retarget the sample twister path to the centroid reported by this swing.
                    Vector2 reference=new Vector2(side==0?1240:W-1240,820);
                    offset+=(centre/count-reference)*Mathf.SmoothStep(0,1,age/(float)PortalRules.SwingHitTicks);
                    PortalSprite("swing1-behind",age,offset,side==1,0,true);
                }
                PortalSprite("swing"+k+"-front",age,offset,side==1);
            }
        }
    }
}
