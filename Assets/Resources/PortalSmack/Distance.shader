Shader "KindredSiege/Portal distance"
{
    Properties { _MainTex ("Source",2D)="white" {} }
    SubShader
    {
        Cull Off ZWrite Off ZTest Always
        CGINCLUDE
        #include "UnityCG.cginc"
        sampler2D _MainTex;
        float4 _Region, _Dims, _Stride;
        float4 seed(v2f_img i):SV_Target
        {
            float2 q=(i.uv*_Dims.xy-76)/(_Dims.xy-152);
            float inside=all(q>=0)&&all(q<1);
            return (inside && tex2D(_MainTex,_Region.xy+q*_Region.zw).a>.25)?0:1;
        }
        float4 stepDist(v2f_img i):SV_Target
        {
            float2 d=_Stride.xy/_Dims.xy;
            float nearby=min(tex2D(_MainTex,i.uv-d).r,tex2D(_MainTex,i.uv+d).r);
            return min(tex2D(_MainTex,i.uv).r,nearby+_Stride.z/255);
        }
        ENDCG
        Pass {
            CGPROGRAM
            #pragma vertex vert_img
            #pragma fragment seed
            ENDCG
        }
        Pass {
            CGPROGRAM
            #pragma vertex vert_img
            #pragma fragment stepDist
            ENDCG
        }
    }
}
