using System;
using System.Collections.Generic;
using KindredSiege.Sim.Battle;
using UnityEngine;
using UnityEngine.UI;

namespace KindredSiege.Slice
{
    public sealed partial class CampaignArtLoop
    {
        sealed class GraceBody
        {
            public RawImage image;
            public Material flame;
            public RenderTexture distance;
            public Texture source;
            public Rect region;
        }
        readonly Dictionary<Figure,GraceBody> _graceBodies=new Dictionary<Figure,GraceBody>();
        Material _distancePass;
        static readonly Color[] SwingColours={Hex("281A1F"),Hex("C9A19F"),Hex("E8885A"),Hex("C25A2A"),Hex("2E1A36")};

        void ClearGrace()
        {
            foreach(var body in _graceBodies.Values)
            {
                if(body.distance!=null)RenderTexture.ReleaseTemporary(body.distance);
                Destroy(body.flame);
            }
            _graceBodies.Clear();
            if(_distancePass!=null)Destroy(_distancePass);
            _distancePass=null;
            if(_portalTintMaterial!=null)Destroy(_portalTintMaterial);
            _portalTintMaterial=null;
        }

        void PortalDisc(Vector2 centre,Vector2 size,Color colour,string key="disc")
        {
            if(!_portalPages.TryGetValue(key,out var tex))
                _portalPages.Add(key,tex=Resources.Load<Texture2D>("PortalSmack/"+key));
            var im=PortalImage(_stage);
            im.texture=tex; im.uvRect=new Rect(0,0,1,1); im.color=colour;
            var rect=im.rectTransform;
            rect.sizeDelta=size;rect.pivot=new Vector2(.5f,.5f);rect.anchoredPosition=new Vector2(centre.x,-centre.y);
            rect.localScale=Vector3.one;rect.localRotation=Quaternion.identity;
            PlacePortalLayer(rect,key=="disc");
        }

        void PortalRing(Vector2 point,int age,int length)
        {
            if(age<0||age>=length)return;
            float u=age/(float)length;
            PortalDisc(point,Vector2.one*Mathf.Lerp(12,64,u),new Color(.82f,.75f,.85f,(1-u)*.8f),"warp");
        }

        void DrawPortalTargets(BattleSimulation sim)
        {
            foreach(var f in _figures)
            {
                int graceAge=999,graceLength=0,pulse=999,drone=999,swing=999,swingIndex=0;
                foreach(var e in _portalRecent)
                {
                    if(e.TargetId!=f.unit.Id)continue;
                    int age=(int)(sim.CurrentTick-e.Tick);
                    if(e.Kind==BattleEventKind.Mark&&e.Detail=="Old Grace"){graceAge=age;graceLength=e.Amount;}
                    if(e.Kind==BattleEventKind.Hit&&e.Detail=="Old Grace")pulse=age;
                    if(e.Kind==BattleEventKind.Rift&&e.Detail=="Pest Control")drone=age;
                    if(e.Kind==BattleEventKind.Rift&&e.Amount>=1&&e.Amount<=5&&e.Detail==PortalRules.SwingNames[e.Amount-1])
                        swingIndex=e.Amount-1;
                    if(e.Kind==BattleEventKind.Hit&&e.Detail=="Old Flame")swing=age;
                }
                if(f.body==null||f.body.texture==null)continue;
                bool grace=graceAge<graceLength+10;
                if(grace)
                {
                    DrawGrace(f,graceAge,graceLength,pulse);
                    PortalRing(PortalHead(f)+Vector2.up*30,graceAge,6);
                    if(pulse<5)PortalRing(PortalHead(f),pulse,5);
                    PortalTint(f,graceAge==0?Hex("08080C"):Hex("14121C"),graceAge==0?1:pulse<3?.55f:.22f*(1-Mathf.Clamp01((graceAge-graceLength)/10f)));
                }
                else if(_graceBodies.TryGetValue(f,out var old))old.image.enabled=false;
                if(swing<5&&swing!=2)PortalTint(f,SwingColours[swingIndex],swing<2?.7f:.45f);
                if(drone==0||drone==1||drone==2||drone==5||drone==6)
                    PortalTint(f,drone==0?Hex("F4F0EA"):Hex("EB2832"),drone==0?1:.5f);
                if(!f.staticFront&&(drone<5||pulse<4))
                {
                    int age=Math.Min(drone,pulse);
                    f.body.rectTransform.anchoredPosition+=new Vector2(age%2==0?1:-1,drone<3?-2:drone<5?-1:0);
                }
            }
        }

        // Render the fighter's actual alpha in the flat impact colour.
        Material _portalTintMaterial;
        void PortalTint(Figure f,Color colour,float alpha)
        {
            if(alpha<=0)return;
            if(_portalTintMaterial==null)_portalTintMaterial=new Material(Resources.Load<Shader>("PortalSmack/Tint"));
            var im=PortalImage(f.body.transform);
            im.material=_portalTintMaterial;im.texture=f.body.texture;im.uvRect=f.body.uvRect;
            colour.a=alpha;im.color=colour;
            var r=im.rectTransform;r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;
            r.pivot=f.body.rectTransform.pivot;r.offsetMin=r.offsetMax=Vector2.zero;
        }

        void DrawGrace(Figure f,int age,int length,int pulse)
        {
            if(!_graceBodies.TryGetValue(f,out var g))
            {
                g=new GraceBody{image=Raw(_stage,"Old Grace",0,0,1,1),flame=new Material(Resources.Load<Shader>("PortalSmack/Grace"))};
                g.image.material=g.flame;_graceBodies.Add(f,g);
            }
            var uv=f.body.uvRect;
            var size=f.body.rectTransform.sizeDelta;
            int w=Math.Max(1,Mathf.RoundToInt(size.x))+152,h=Math.Max(1,Mathf.RoundToInt(size.y))+152;
            if(g.distance==null||g.distance.width!=w||g.distance.height!=h)
            {
                if(g.distance!=null)RenderTexture.ReleaseTemporary(g.distance);
                g.distance=RenderTexture.GetTemporary(w,h,0,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Linear);
                g.distance.filterMode=FilterMode.Point;g.distance.wrapMode=TextureWrapMode.Clamp;g.source=null;
            }
            if(g.source!=f.body.texture||g.region!=uv)
            {
                if(_distancePass==null)_distancePass=new Material(Resources.Load<Shader>("PortalSmack/Distance"));
                var prior=RenderTexture.active;
                var temp=RenderTexture.GetTemporary(g.distance.descriptor);
                temp.filterMode=FilterMode.Point;temp.wrapMode=TextureWrapMode.Clamp;
                _distancePass.SetVector("_Region",new Vector4(uv.x,uv.y,uv.width,uv.height));
                _distancePass.SetVector("_Dims",new Vector4(w,h,0,0));
                Graphics.Blit(f.body.texture,g.distance,_distancePass,0);
                for(int step=1;step<=64;step*=2)
                {
                    _distancePass.SetVector("_Stride",new Vector4(step,0,step,0));Graphics.Blit(g.distance,temp,_distancePass,1);
                    _distancePass.SetVector("_Stride",new Vector4(0,step,step,0));Graphics.Blit(temp,g.distance,_distancePass,1);
                }
                RenderTexture.active=prior;RenderTexture.ReleaseTemporary(temp);
                g.source=f.body.texture;g.region=uv;
            }
            g.image.texture=g.distance;g.image.enabled=true;
            g.flame.SetVector("_Dims",new Vector4(w,h,0,0));
            g.flame.SetVector("_Beat",new Vector4(age,1+.9f*Mathf.Clamp01(1-age/8f)+.55f*Mathf.Clamp01(1-pulse/8f),
                Mathf.Clamp01(1-pulse/4f),Mathf.Clamp01((age-length)/10f)));
            var rect=g.image.rectTransform;
            // Both bodies are rendered in the same canvas even when an attack reparents the sprite.
            var topLeft=_stage.InverseTransformPoint(f.body.rectTransform.TransformPoint(f.body.rectTransform.rect.xMin,f.body.rectTransform.rect.yMax,0));
            rect.anchoredPosition=new Vector2(topLeft.x-76,topLeft.y+76);rect.sizeDelta=new Vector2(w,h);
            PlacePortalLayer(rect,true);
        }
    }
}
