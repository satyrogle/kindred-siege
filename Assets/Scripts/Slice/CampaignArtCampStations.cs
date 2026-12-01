using System;
using System.Collections;
using System.IO;
using KindredSiege.Sim.Learning;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;
using UnityEngine.Video;

namespace KindredSiege.Slice
{
    public sealed partial class CampaignArtLoop
    {
        enum Station { Leader, Butcher, Glutton, Shade, Whisperer }
        static readonly string[] StationTitles = { "WAR TABLE", "FORGE", "TALENTS", "COMMANDS", "SQUAD" };
        static readonly RectInt[] CampFigures = {
            new RectInt(636,198,68,104), new RectInt(300,268,152,156), new RectInt(985,330,215,142),
            new RectInt(285,455,135,237), new RectInt(1098,498,194,164)
        };
        static readonly Station[][] StationColumns = {
            new[] { Station.Butcher, Station.Glutton, Station.Shade, Station.Whisperer },
            new[] { Station.Glutton, Station.Shade, Station.Whisperer },
            new[] { Station.Butcher, Station.Shade, Station.Whisperer },
            new[] { Station.Butcher, Station.Glutton, Station.Whisperer },
            new[] { Station.Butcher, Station.Shade, Station.Glutton }
        };

        Station? _station;
        RectTransform _stationView;
        GameObject _stationEntry;
        bool _stationDetail, _stationFromHome, _campStationsReview;
        int _stationRosterPage;
        Campaign StationCampaign => _page == Page.Title ? null : _campaign;
        bool ModernCamp => StationCampaign != null ? StationCampaign.Tuning.RulesCap >= Campaign.TreeRules
            : !_gatesReview || ReviewRulesCap >= Campaign.TreeRules;

        static string StationKey(Station station) => station.ToString().ToLowerInvariant();
        static Texture2D StationArt(string name)
        {
            var texture = Resources.Load<Texture2D>("CampStations/" + name);
            if (texture == null) throw new InvalidOperationException("Missing camp station art " + name);
            return texture;
        }

        void CampHotspot(Transform parent, string id, int x, int y, int w, int h, Action action)
        {
            var target = Panel(parent, x, y, w, h, Color.white);
            target.raycastTarget = true;
            target.canvasRenderer.cullTransparentMesh = false;
            var button = target.gameObject.AddComponent<Button>();
            button.name = id;
            button.targetGraphic = target;
            var colors = button.colors;
            colors.normalColor = Color.clear;
            colors.highlightedColor = colors.selectedColor = new Color(1f,.82f,.47f,.22f);
            colors.pressedColor = new Color(1f,.85f,.52f,.38f);
            colors.fadeDuration = 0;
            button.colors = colors;
            button.onClick.AddListener(() => action());
            _buttons[id] = button;
        }

        void CampFiguresOn(Transform parent, bool home)
        {
            for (int i=0; i<CampFigures.Length; i++)
            {
                var station = (Station)i;
                var box = CampFigures[i];
                int x = 32 + box.x, y = 66 + box.y;
                var title = _tinyFont.Render(StationTitles[i], PxBone, PxBone, 1, true);
                _screenTextures.Add(title);
                int w = title.width*Px;
                int left = x+(box.width-w)/2;
                Panel(parent,left-8,y-28,w+16,24,Ink);
                Raw(parent,"Station name",left,y-25,w,title.height*Px).texture = title;
                CampHotspot(parent, (home?"figure-":"map-")+StationKey(station), x, y-28, box.width, box.height+28, () => {
                    if (home) RememberCampEntry(true);
                    OpenStation(station);
                });
            }
        }

        void DrawCampMap(Transform parent)
        {
            var screen=Raw(parent,"Camp",32,66,1376,768);
            screen.texture=StationArt("camp");
            var video=screen.gameObject.AddComponent<VideoPlayer>();
            video.playOnAwake=false;
            video.source=VideoSource.Url;
            video.url=Path.Combine(Application.streamingAssetsPath,"CampStations","camp.mp4");
            video.renderMode=VideoRenderMode.APIOnly;
            video.audioOutputMode=VideoAudioOutputMode.None;
            video.isLooping=true;
            video.Prepare();
            StartCoroutine(CampMapPlayback(screen,video,parent));
        }

        IEnumerator CampMapPlayback(RawImage screen,VideoPlayer video,Transform owner)
        {
            while(screen!=null && screen.isActiveAndEnabled)
            {
                if(video.isPrepared)
                {
                    bool visible=_modal==null || _modal==owner;
                    if(visible && !video.isPlaying)video.Play();
                    if(!visible && video.isPlaying)video.Pause();
                    if(video.frame>=0 && video.texture!=null)screen.texture=video.texture;
                }
                yield return null;
            }
        }

        void RememberCampEntry(bool home)
        {
            _stationEntry = EventSystem.current.currentSelectedGameObject;
            _stationFromHome = home;
            _stationRosterPage = 0;
        }

        void StationOverlay(string name)
        {
            CloseModal();
            LoadPixelKit();
            _modalPreviousSelection = _stationEntry;
            _stationView = _modal = Rect(_root, name, 0, 0, W, H);
            Panel(_modal, 0, 0, W, H, Ink).raycastTarget = true;
            _stationDetail = false;
        }

        void OpenCampMap()
        {
            _station = null;
            StationOverlay("Camp map");
            DrawCampMap(_modal);
            SetPx(PxLabel(_modal,18,12),"CAMP",PxGold);
            CampFiguresOn(_modal,false);
            PxButton("camp-close","RETURN",602,420,100,24,DismissModal,_modal);
            SelectControl("map-leader");
        }

        void OpenStation(Station station)
        {
            _station = station;
            StationOverlay(StationTitles[(int)station]);
            Raw(_modal, "Station art", 0, 0, W, H).texture = StationArt(StationKey(station));
            var column = StationColumns[(int)station];
            for (int i=0; i<column.Length; i++)
            {
                var other = column[i];
                bool leader = station == Station.Leader;
                CampHotspot(_modal,"portrait-"+StationKey(other),1288,leader?182+126*i:185+140*i,
                    116,leader?124:120,() => OpenStation(other));
            }
            PxButton("station-back","CAMP",22,84,78,21,DismissModal,_modal);
            DrawStation(station);
            SelectControl("station-back");
        }

        void StationDetails(Action open)
        {
            CloseModal();
            open();
            _stationDetail = _modal != null;
        }

        void DismissModal()
        {
            if (_stationDetail && _station.HasValue)
            {
                OpenStation(_station.Value);
                return;
            }
            if (_stationView != null && _modal == _stationView)
            {
                var previous = _station;
                _station = null;
                if (previous.HasValue && !_stationFromHome)
                {
                    OpenCampMap();
                    SelectControl("map-"+StationKey(previous.Value));
                }
                else
                {
                    CloseModal();
                    if (previous.HasValue) SelectControl("figure-"+StationKey(previous.Value));
                    else RestoreSelection(_stationEntry);
                    _stationEntry = null;
                }
                return;
            }
            CloseModal();
        }
    }
}

