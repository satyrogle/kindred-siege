using System.Collections;
using System.IO;
using KindredSiege.Sim.Battle;
using KindredSiege.Sim.Learning;
using UnityEngine;

namespace KindredSiege.Slice
{
    public sealed partial class CampaignArtLoop
    {
        IEnumerator TapCamp(string id)
        {
            yield return null;
            Check(Click(id),"camp raycast "+id);
            yield return null;
        }
        IEnumerator ValidateCampStations()
        {
            yield return null;
            Check(Click("camp"),"title opens camp without a loaded campaign");
            yield return null;
            Capture("camp-title-map");
            yield return TapCamp("map-leader");
            Check(!_buttons.ContainsKey("station-start"),"title war table is view only");
            HandleUiKey(KeyCode.Escape);
            yield return TapCamp("camp-close");
            Check(_modal==null,"title camp closes");
            ContinueSaved();
            yield return null;
            Check(_page==Page.ChooseTribe,"isolated review starts at camp");
            string saved=CampaignSave.Write(_campaign);
            Capture("camp-home");
            foreach(Station station in System.Enum.GetValues(typeof(Station)))
            {
                string key=StationKey(station);
                yield return TapCamp("figure-"+key);
                Check(_station==station,key+" camp figure");
                Capture("camp-"+key);
                foreach(var other in StationColumns[(int)station])
                {
                    yield return TapCamp("portrait-"+StationKey(other));
                    Check(_station==other,key+" portrait opens "+other);
                    HandleUiKey(KeyCode.Escape);
                    Check(_modal==null,key+" Escape returns to camp");
                    yield return TapCamp("figure-"+key);
                }
                yield return TapCamp("station-back");
                Check(_modal==null,key+" back control returns to camp");
            }
            foreach(string id in new[]{"camp","map-butcher","pal-forge"})yield return TapCamp(id);
            Check(_buttons.ContainsKey("forge-buy"),"map opens genuine Forge");
            yield return TapCamp("modal-close");
            Check(_stationView==_modal,"details return to Forge");
            foreach(string id in new[]{"portrait-glutton","pal-tree","modal-close","pal-feed","modal-close",
                "portrait-whisperer","pal-habits","modal-close","portrait-shade",
                "station-route-"+(int)ShadeRoute.RiftMine,"pal-routes","shade-form-2"})
                yield return TapCamp(id);
            Check(_guideRoute==ShadeRoute.RiftMine && _guideForm==2,"authoritative form guide follows selected route");
            foreach(string id in new[]{"modal-close","station-back","camp-close"})yield return TapCamp(id);
            Check(saved==CampaignSave.Write(_campaign),"all camp visits preserve the full save");
            var first=_campaign.Choosable()[0];
            yield return TapCamp("figure-leader"); yield return TapCamp("station-start");
            yield return null;
            Check(_page==Page.Offers && _campaign.Target.Id==first.Id,"campaign starts the displayed road "+first.Name);
            yield return TapCamp("camp"); yield return TapCamp("map-leader"); Check(!_buttons.ContainsKey("station-start"),"active run cannot restart from table");
            Check(_campaign.TryTakeRoute(ShadeRoute.Mirror),"QA campaign earns Mirror");
            yield return TapCamp("portrait-shade");
            Check(_modal.Find("Mirror")!=null,"held Mirror route is printed on the command strip");
            Capture("camp-held-route");
            string originalSave=_savePath;
            _savePath=Path.Combine(_capture,"alternate-camp.txt");
            string checkpoint=File.ReadAllText(ReviewCampPath).Replace("\r\n","\n");
            for(int seed=1;seed<=64;seed++)
            {
                _campaign=CampaignSave.Read(checkpoint.Replace("seed\t21\n","seed\t"+seed+"\n"),ReviewTuning);
                if(_campaign.NextRunTribe.Id!=CampaignTribes.BloodridgeId)break;
            }
            var alternate=_campaign.NextRunTribe;
            Check(alternate.Id!=CampaignTribes.BloodridgeId,"second camp fixture rolls a different opening tribe");
            SetPage(Page.ChooseTribe);
            yield return TapCamp("figure-leader");
            Capture("camp-alternate-road");
            yield return TapCamp("station-start");
            Check(_campaign.Target.Id==alternate.Id,"second table starts its own road "+alternate.Name);
            _saveWriter.Flush();
            _savePath=originalSave;
            yield return ValidatePortalPlayer();
        }
    }
}
