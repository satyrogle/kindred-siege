Shader "KindredSiege/Old Grace"
{
    Properties { _MainTex ("Distance",2D)="white" {} }
    SubShader
    {
        Tags {"Queue"="Transparent" "RenderType"="Transparent"}
        Blend SrcAlpha OneMinusSrcAlpha Cull Off ZWrite Off ZTest Always
        Pass
        {
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            struct V { float4 pos:SV_POSITION; float2 uv:TEXCOORD0; };
            V vert(appdata_base v){V o;o.pos=UnityObjectToClipPos(v.vertex);o.uv=v.texcoord.xy;return o;}
            sampler2D _MainTex;
            float4 _Dims,_Beat;
            float hash(float2 p){return frac(sin(dot(p,float2(127.1,311.7)))*43758.5453);}
            float noise(float2 p){
                float2 i=floor(p),f=frac(p);f=f*f*(3-2*f);
                return lerp(lerp(hash(i),hash(i+float2(1,0)),f.x),lerp(hash(i+float2(0,1)),hash(i+1),f.x),f.y);
            }
            float4 ink(float3 rgb,float a){
                #ifndef UNITY_COLORSPACE_GAMMA
                rgb=GammaToLinearSpace(rgb);
                #endif
                return float4(rgb,a);
            }
            float flame(float2 pixel,float time,float amplitude,out float d,out float n,out float up){
                d=tex2Dlod(_MainTex,float4(pixel/_Dims.xy,0,0)).r*255;
                up=clamp((pixel.y-76)/max(1,_Dims.y-152),0,1.2);
                pixel.y-=floor(time/3)*4;
                n=.65*noise(pixel/float2(5,14))+.35*noise(pixel/float2(3,6));
                return 1-d/max(.01,14*amplitude*(.3+1.4*n)*(.5+1.5*up));
            }
            // Emit from the edge of this silhouette. Work only in the narrow columns containing a live ember.
            float ember(float2 p,float born,float seed){
                float t=_Beat.x-born;
                if(born<0 || t>=18)return 0;
                float h=hash(float2(born+seed,17));
                float x=floor(76+(.2+.6*h)*(_Dims.x-152));
                float width=3-floor(t/6);
                float dx=p.x-floor(x+(h-.5)*t*.6);
                if(dx<0||dx>=width)return 0;
                float rise=floor(t*(1.4+1.4*hash(float2(born+seed,23))));
                float2 tip=float2(x,p.y-rise);
                float d,n,up;
                if(tip.y<_Dims.y*.5 || flame(tip,born,1,d,n,up)<=0 || d<1)return 0;
                if(flame(tip+float2(0,width),born,1,d,n,up)>0)return 0;
                return flame(tip+float2(0,1),born,1,d,n,up)<=0?2:1;
            }
            float4 frag(V i):SV_Target
            {
                float2 p=floor(i.uv*_Dims.xy)+.5;
                float d,n,up;
                float v=flame(p,_Beat.x,_Beat.y,d,n,up);
                if(d<.5 || (_Beat.w>0 && up<1.3*_Beat.w+.12*(n-.5)))discard;
                if(v<=0){
                    float edge=0;
                    for(int j=0;j<6;j++)edge=max(edge,ember(p,3*floor(_Beat.x/3)-3*j,0));
                    if(_Beat.x<18)edge=max(edge,max(ember(p,0,11),ember(p,0,22)));
                    if(edge<=0)discard;
                    return ink(edge>1?float3(.235,.251,.306):float3(.031,.031,.047),1);
                }
                if(v>.7 && d<=6.5)return ink(float3(.031,.031,.047),.95);
                if(v>.38 && d<=18.5)return ink(float3(.110,.110,.149),.90);
                return ink(lerp(float3(.235,.251,.306),float3(.376,.392,.463),_Beat.z),.85);
            }
            ENDCG
        }
    }
}
