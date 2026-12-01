using System;
using System.Linq;
using KindredSiege.Sim.Battle;
using KindredSiege.Sim.Learning;
using UnityEngine;

namespace KindredSiege.Slice
{
    public sealed partial class CampaignArtLoop
    {
        static readonly ShadeRoute[] StationRoutes = { ShadeRoute.Sanctuary, ShadeRoute.Mirror,
            ShadeRoute.Backstab, ShadeRoute.RiftMine, ShadeRoute.Fear, ShadeRoute.Rupture, ShadeRoute.Breach, ShadeRoute.Echo };

        void StationText(int x, int y, string words, Color32 color, int align=0)
        {
            var label=PxLabel(_modal,x/2,y/2,align);
            label.root.name=words;
            SetPx(label,words,color);
        }

        void StationCounter(int? number, string label, string context="AVAILABLE")
        {
            var value = _logoFont.Render(number?.ToString() ?? "-",PxBone,PxGold,1,true);
            _screenTextures.Add(value);
            float scale = Mathf.Min(2f,112f/value.width,58f/value.height);
            Raw(_modal,"Campaign counter",1164,68-value.height*scale/2,value.width*scale,value.height*scale).texture=value;
            StationText(1290,54,label,PxBone);
            StationText(1290,74,number.HasValue?context:"PREVIEW",PxMuted);
        }

        void StationInfo(string title,string body)
        {
            StationText(180,664,title,PxGold);
            PxWrite(_modal,90,347,155,new PxLines().Add(body,PxBone));
        }

        void StationAction(string id,string label,Action action,int x=28,int width=216)
        {
            PxButton(id,label,x,398,width,25,action,_modal);
        }

        void DrawStation(Station station)
        {
            var camp=StationCampaign;
            switch(station)
            {
                case Station.Leader: DrawWarTable(camp); break;
                case Station.Shade: DrawCommandStation(camp); break;
                case Station.Butcher:
                    StationCounter(camp?.Materials,"MATERIALS");
                    StationText(1278,128,"CAMP FORGE",PxGold,1);
                    StationInfo("BLACK HOLE ROUND",
                        "Mould study. The shot drags nearby enemies together and lays the Crush stack.");
                    if(camp!=null) StationAction("pal-forge","OPEN FORGE",()=>StationDetails(()=>ShowForge()));
                    DrawStationRoster(camp); break;
                case Station.Glutton:
                    StationCounter(camp?.TalentPoints,"POINTS");
                    StationText(1278,128,"TALENT TREE",PxGold,1);
                    StationText(1278,620,camp!=null?"TIER "+camp.ReachedTier:"CODEX",PxGold,1);
                    StationInfo("THE GLUTTON","Inspect the limbs and the talents your company holds.");
                    if(camp!=null && GluttonUi)
                    {
                        StationAction("pal-tree","TALENT TREE",()=>StationDetails(ShowTalentTree),28,130);
                        StationAction("pal-feed","FEED",()=>StationDetails(ShowFeed),162,82);
                    }
                    break;
                case Station.Whisperer:
                    StationCounter(camp?.Materials,"MATERIALS");
                    StationText(1278,128,"SQUAD HABITS",PxGold,1);
                    StationInfo("THE WHISPERER","Choose a habit for each class at camp. The company carries those habits on the road.");
                    if(camp!=null && WhispererRun) StationAction("pal-habits","SQUAD HABITS",()=>StationDetails(ShowHabits));
                    DrawStationRoster(camp); break;
            }
        }

        void DrawStationRoster(Campaign camp)
        {
            int count=camp?.Reserve.Count??0;
            int pages=Math.Max(1,(count+4)/5);
            _stationRosterPage=Mathf.Clamp(_stationRosterPage,0,pages-1);
            StationText(1378,705,"YOUR SQUAD",PxGold,2);
            if(count==0){StationText(1088,770,"NO FIGHTERS",PxMuted,1);return;}
            int start=_stationRosterPage*5;
            for(int i=start;i<Math.Min(start+5,count);i++)
            {
                var fighter=camp.Reserve[i];
                int x=784+(i-start)*122;
                var slot=Rect(_modal,fighter.Id,x,732,114,114);
                SquadPortrait(slot,fighter);
                // The existing portrait crop is 48 source pixels wide.
                if(slot.childCount>0)
                {
                    var portrait=(RectTransform)slot.GetChild(0);
                    portrait.sizeDelta=new Vector2(76,76);
                    portrait.anchoredPosition=new Vector2(19,0);
                }
                StationText(x+57,812,SliceClasses.Name(fighter.Class),PxGold,1);
                StationText(x+57,835,fighter.Name,PxBone,1);
            }
            if(pages>1) PxButton("station-roster-next",(_stationRosterPage+1)+"/"+pages,392,350,82,18,()=>{
                _stationRosterPage=(_stationRosterPage+1)%pages;OpenStation(_station.Value);SelectControl("station-roster-next");
            },_modal);
        }

        void DrawCommandStation(Campaign camp)
        {
            StationCounter(camp?.ShadeRoutes.Count,"ROUTES","HELD");
            StationText(1278,118,"ROAD BUTTON 2",PxMuted,1);
            StationText(1278,140,"PORTAL SMACK",PxGold,1);
            for(int i=0;i<StationRoutes.Length;i++)
            {
                var route=StationRoutes[i];
                int x=i<4?160:1056, y=204+(i/2%2)*220+(i%2)*62;
                int form=camp?.ShadeRoutes.FirstOrDefault(r=>r.Route==route)?.Form??0;
                string id="station-route-"+(int)route;
                PxButton(id,ShadeRules.Name(route),x/2,y/2,107,26,()=>{
                    _guideRoute=route; OpenStation(Station.Shade);SelectControl(id);
                },_modal);
                if(route==_guideRoute || form>0)
                    Panel(_modal,x+4,y+4,4,44,route==_guideRoute?PxGold:PxMint);
            }
            for(int i=0;i<4;i++)
            {
                var directive=(Directive)i;
                var held=camp?.ShadeRoutes.FirstOrDefault(r=>ShadeRules.ButtonOf(r.Route)==directive);
                int x=929+i*136;
                StationText(x,804,OrderName(directive),PxBone,1);
                StationText(x,828,held==null?"PLAIN":ShadeRules.Name(held.Route),held==null?PxMuted:PxGold,1);
            }
            int rank=camp?.ShadeRoutes.FirstOrDefault(r=>r.Route==_guideRoute)?.Form??0;
            var selectedButton=ShadeRules.ButtonOf(_guideRoute);
            Raw(_modal,"Selected command",74,681,72,72).texture=_kitIcons[OrderIcons[(int)selectedButton]];
            StationInfo(ShadeRules.Name(_guideRoute)+" / "+OrderName(ShadeRules.ButtonOf(_guideRoute)),
                (rank>0?"Held form "+rank+". ":"Forms on the road. ")+
                string.Join(" / ",Enumerable.Range(1,ShadeRules.MaxForm).Select(f=>ShadeRules.FormName(_guideRoute,f)))+".");
            if(camp!=null && camp.ShadeFormsRun)StationAction("pal-routes","FORM GUIDE",()=>StationDetails(ShowShadeRoutes));
        }

        void TableRoad(Vector2 from,Vector2 to)
        {
            Vector2 delta=to-from;
            var line=Panel(_modal,from.x,from.y,delta.magnitude,4,PxGold).rectTransform;
            line.localRotation=Quaternion.Euler(0,0,-Mathf.Atan2(delta.y,delta.x)*Mathf.Rad2Deg);
        }

        void DrawWarTable(Campaign camp)
        {
            StationCounter(camp?.Lives,"LIVES","THIS RUN");
            StationText(1278,128,"THE RUN'S ROAD",PxGold,1);
            string[] ids={CampaignTribes.BloodridgeId,CampaignTribes.StoneveilId,CampaignTribes.SkullpeakId,CampaignTribes.ThundercoastId};
            var points=new[]{new Vector2(620,470),new Vector2(860,470),new Vector2(650,320),new Vector2(830,320)};
            var route=camp?.RunRoute;
            var from=new Vector2(740,680);
            if(route!=null)
            {
                foreach(var tribe in route)
                {
                    int at=Array.IndexOf(ids,tribe.Id);
                    if(at<0)continue;
                    TableRoad(from,points[at]+new Vector2(0,44));
                    from=points[at]-new Vector2(0,40);
                }
                TableRoad(from,new Vector2(740,234));
            }
            for(int i=0;i<ids.Length;i++)
            {
                var tribe=CampaignTribes.Find(ids[i]);
                StationText((int)points[i].x,(int)points[i].y+50,tribe.Name,
                    route!=null && route.Any(t=>t.Id==tribe.Id)?PxGold:PxBone,1);
            }
            StationText(740,230,"THE HUNTERS",PxGold,1);
            var first=camp?.Stage==CampaignStage.ChooseTribe?camp.Choosable().FirstOrDefault():null;
            StationInfo(first?.Name??camp?.Target?.Name??"THE ROAD",route!=null?
                string.Join(" / ",route.Select(t=>t.Name))+" / The Hunters":"Open a campaign to see its road.");
            if(first!=null)StationAction("station-start","START RUN",()=>GoAfter(first.Id));
            DrawStationRoster(camp);
        }
    }
}
