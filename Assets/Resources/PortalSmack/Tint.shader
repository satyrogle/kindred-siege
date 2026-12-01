Shader "KindredSiege/Portal tint" {
 Properties { _MainTex("Sprite",2D)="white"{} }
 SubShader { Tags {"Queue"="Transparent"} Blend SrcAlpha OneMinusSrcAlpha Cull Off ZWrite Off ZTest Always
 Pass {
 CGPROGRAM
 #pragma vertex vert
 #pragma fragment frag
 #include "UnityCG.cginc"
 struct V {float4 pos:SV_POSITION;float2 uv:TEXCOORD0;fixed4 col:COLOR;};
 V vert(appdata_full i){V o;o.pos=UnityObjectToClipPos(i.vertex);o.uv=i.texcoord.xy;o.col=i.color;return o;}
 sampler2D _MainTex;
 fixed4 frag(V i):SV_Target {return fixed4(i.col.rgb,i.col.a*tex2D(_MainTex,i.uv).a);}
 ENDCG
 } }
}
