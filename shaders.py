SV='''#version 330 core
layout(location=0) in vec3 P; layout(location=1) in vec3 N; layout(location=2) in vec3 C;
layout(location=3) in float Phase; layout(location=4) in float Mat;
uniform mat4 VP; out vec3 p,n,c; flat out float ph,mat;
void main(){p=P;n=N;c=C;ph=Phase;mat=Mat;gl_Position=VP*vec4(P,1.);}
'''
CUT='''
uniform float T,R; float edge(vec3 p){return p.x*.52+p.z*.48+(sin(p.y*.84+p.x*.25)*.70+sin(p.z*2.31+p.y*1.44)*.28);}
bool clipped(vec3 p,float ph){float d=edge(p)-R; return (ph==1. && d<0.) || (ph==2. && d>0.);}
'''
SD='''#version 330 core
in vec3 p; flat in float ph,mat;
'''+CUT+'''
void main(){if(clipped(p,ph)||mat>0.)discard;}
'''
LIGHT='''
uniform vec3 Sun,Fog,SkyTop,SunColor,Eye;
uniform float Fade,Mode;

// Four gradient-free lattice samples at once. All texturing is evaluated in
// object/world coordinates; camera travel does not cause screen-space crawling.
float noise2(vec2 q){
 vec2 u=fract(q); u=u*u*(3.-2.*u);
 vec2 b=floor(q);
 vec4 x=fract((b.x+vec4(0.,1.,0.,1.))*.1031);
 vec4 y=fract((b.y+vec4(0.,0.,1.,1.))*.11369);
 vec4 n=x*(y+19.19)+y*(x+17.53);
 vec4 h=fract((x+y+2.*n)*(x+n));
 return mix(mix(h.x,h.y,u.x),mix(h.z,h.w,u.x),u.y);
}
vec3 skyBase(vec3 d){
 float u=max(d.z,0.);
 float sun=max(0.,dot(d,Sun));
 vec3 horizon=mix(Fog,vec3(1.10,.90,.708),.48+.39*sun);
 vec3 top=SkyTop*vec3(.58,.89,1.01);
 vec3 s=mix(horizon,top,smoothstep(-.01,.51,u));
 return s+SunColor*(.18*pow(sun,10.)+.38*pow(sun,75.)+1.5*smoothstep(.9995,.9998,sun));
}
vec3 sky(vec3 d){
 vec3 s=skyBase(d);
 vec2 q=d.xy*vec2(1.23,1.74)/max(.09,d.z+.07);
 float w=noise2(q);
 q=mat2(1.64,-1.06,1.06,1.64)*q+vec2(3.,w);
 float layer=noise2(q);
 float cloud=w*.50+layer*.28+noise2(q*2.43)*.15+noise2(q*5.1)*.07;
 float sun=max(dot(Sun,d),0.);
 vec3 light=mix(vec3(.97,.956,.94),vec3(1.35,1.07,.835),sun*sun);
 return mix(s,light,smoothstep(.45,.72,cloud)*smoothstep(.045,.17,d.z)*.78);
}
// An optical shoulder brings back detail on sunlit rails, ivory and gilt.
vec3 grade(vec3 c){
 vec3 x=max(c,vec3(0.));
 x+=vec3(.001,.010,.021)*max(0.,1.-x.g*2.2);
 vec3 high=max(x-.68,vec3(0.));
 return min(x,vec3(.68))+high/(1.+high*2.93);
}
'''
SF='''#version 330 core
in vec3 p,n,c; flat in float ph,mat;out vec4 outC;
uniform mat4 Light; uniform sampler2D shadowMap,reflectionMap;
uniform float Pass,WZ,Reflect;uniform vec2 Res;
'''+CUT+LIGHT+'''

// Reconstruct a smoothly weighted penumbra from the existing nearest-depth
// texture. The normal offset scales with each shot's shadow texel footprint.
float shade(vec3 N,float sun){
 float texel=Mode==3.?.15625:(Mode==2.?.01953:.04395);
 vec3 v=(Light*vec4(p+N*texel*(1.5-.8*sun),1.)).xyz*.5+.5;
 if(v.x<.002||v.x>.998||v.y<.002||v.y>.998||v.z<0.||v.z>1.)return 1.;
 vec2 uv=v.xy*vec2(textureSize(shadowMap,0))-.5;
 ivec2 pixel=ivec2(floor(uv+.5));
 vec2 offset=uv-vec2(pixel);
 vec2 a=.5*(.5-offset)*(.5-offset);
 vec2 b=.75-offset*offset;
 vec2 h=vec2(1.)-a-b;
 vec3 wx=vec3(a.x,b.x,h.x),wy=vec3(a.y,b.y,h.y);
 float depth=v.z-texel*(1.35-.7*sun)/425.;
 float lit=0.;
 for(int y=0;y<3;++y)for(int x=0;x<3;++x)
   lit+=wx[x]*wy[y]*step(depth,texelFetch(shadowMap,pixel+ivec2(x-1,y-1),0).r);
 return lit;
}

vec3 water(vec3 V,float dist,float sh){
 bool lake=Mode==3.;
 vec2 q=p.xy*(lake?.61:1.);
 float t=T;
 float wind=noise2(q*.076+vec2(-t*.026,t*.016));
 float current=noise2(q*vec2(.45,.96)+vec2(.07*t,.24*t));
 float wave=(wind-.5)*5.2+(current-.5)*3.85;
 vec2 a=vec2(q.x*2.+q.y*1.36-t*1.92,q.x*.85-q.y*3.21+t*1.60)+wave;
 float detail=1.-smoothstep(38.,136.,dist);
 vec2 g=sin(a)+detail*.47*cos(vec2(q.x*7.4-q.y*5.6+t*2.64,q.y*11.3+q.x*2.8+t*3.52)+wave*3.6);
 float strength=(lake?mix(.017,.055,detail):.073)*(.56+.82*wind);
 vec3 W=normalize(vec3(g*strength,1.));
 vec3 ray=reflect(-V,W);
 float f=1.-clamp(dot(V,W),0.,1.);
 float fresnel=.21+.66*f*f*f;
 vec3 tint=mix(vec3(.037,.153,.184),vec3(.154,.446,.359),wind*.76+current*.24);
 vec3 refl=skyBase(ray);
 if(Reflect>0. && abs(p.z-WZ)<.055){
   vec2 uv=gl_FragCoord.xy/Res+g*vec2(.0019,.0042)*min(1.,dist*.094)*(.30+strength*11.);
   vec3 mirror=texture(reflectionMap,clamp(uv,.001,.999)).rgb;
   refl=mix(refl,mirror,.93);
 }
 float glint=max(0.,dot(ray,Sun));
 vec3 col=mix(tint,refl,fresnel)*(.74+.26*sh);
 col+=SunColor*sh*(.38*pow(glint,35.)+1.35*pow(glint,360.));
 // Bright, sparse broken tips catch the sky at shallow angles.
 col+=vec3(.98,.94,.85)*(.21*detail*sh)*smoothstep(1.23,1.49,g.y)*current*(.35+.65*f);
 return col;
}

vec3 solid(vec3 N,vec3 V,float dist,float lambert,float direct){
 // A skew projection preserves continuity around cornices and along columns.
 vec2 uv=vec2(.866*(p.x+p.y),.5*(p.x-p.y)+p.z);
 float mass=noise2(uv*.67);
 float grit=noise2(uv*6.7);
 float age=Mode==0.?1.-smoothstep(9.,22.,T):0.;
 float variation=(mass-.5)*.105+(grit-.5)*.098;
 vec3 base=c;
 float lime=smoothstep(.36,.68,c.b)*smoothstep(.51,.75,c.g);
 float foliage=smoothstep(.012,.078,c.g-max(c.r,c.b));
 float nearDetail=1.-smoothstep(17.,52.,dist);
 if(lime>.03){
  float pores=noise2(uv*28.);
  float lichen=noise2(vec2(uv.x*.89,uv.y*.38+p.z*2.)+grit*.52);
  float old=age*(.5+.5*(1.-max(N.z,0.)));
  float worn=smoothstep(.54,.86,.59*lichen+.27*grit+.14*pores);
  base*=mix(vec3(1.),vec3(.745,.842,.965),old);
  base=mix(base,vec3(.26,.264,.209),worn*(.135+.52*old)*lime);
  variation+=lime*(.23*nearDetail*(pores-.5)+(.125+.23*old)*(lichen-.5));
 }else if(Mode==2. && c.r>c.g*1.25){
  // Follow the plane of a panel instead of painting horizontal marks on posts.
  vec2 wood=vec2(p.z*1.5,(p.x+p.y)*38.);
  if(abs(N.z)>.5)wood=vec2(p.x*1.2,p.y*63.);
  float grain=noise2(wood+mass*2.);
  variation+=.185*(grain-.5)*nearDetail;
 }else if(foliage>.05){
  base*=mix(vec3(1.),vec3(.76,1.04,1.11),foliage);
  variation+=foliage*.26*(grit-.5);
 }
 base*=1.+variation;
 float up=.5+.5*N.z;
 vec3 ambient=mix(vec3(.297,.291,.278),vec3(.519,.591,.665),up);
 float contact=1.-.26*exp(-max(0.,p.z)*1.5)*(1.-max(N.z,0.));
 float shadowAO=mix(.86,1.,direct);
 vec3 sun=SunColor*vec3(1.09,1.08,1.10);
 vec3 diffuse=ambient*(contact*shadowAO)+sun*(lambert*direct*.965);
 if(Mode==2.){
  // Diffuse daylight from the round north window, with amber bounce indoors.
  float spill=1./(1.+.13*dot(p-vec3(.18,3.9,1.95),p-vec3(.18,3.9,1.95)));
  diffuse=vec3(.666,.57,.481)*(.945+.14*N.z)*(.91+.09*direct)
          +vec3(.52,.624,.711)*spill*(.6+.4*N.y)
          +sun*(lambert*direct*.71);
 }
 float silk=clamp((c.r-c.b)*2.,0.,1.)*(1.-lime);
 float gloss=max(0.,dot(reflect(-V,N),Sun));
 float spec=gloss*gloss;spec*=spec;spec*=spec;spec*=spec;
 vec3 result=base*diffuse+sun*(.023+.24*silk)*spec*spec*direct;
 // Cool, uneven reflected daylight in Haiyantang's dark glazed panes.
 if(Mode==1. && abs(c.r-.124)+abs(c.g-.185)+abs(c.b-.18)<.006){
  vec3 pane=reflect(-V,N);
  float horizon=smoothstep(-.16,.23,pane.z+.085*(mass-.5));
  vec3 daylight=mix(vec3(.095,.141,.121),vec3(.63,.817,.913),horizon);
  result=mix(result,daylight,.23+.20*mass);
 }
 // A cool edge on shadowed vegetation separates individual crowns.
 result+=vec3(.19,.24,.113)*foliage*(.22+.78*direct)*max(0.,.62-dot(N,V));
 return result;
}
void main(){
 if(clipped(p,ph)||(Pass==1.&&(mat>0.||p.z<WZ+.006)))discard;
 vec3 viewOrigin=Eye;
 if(Pass==1.)viewOrigin.z=2.*WZ-Eye.z;
 float dist=length(viewOrigin-p);
 vec3 V=(viewOrigin-p)/max(dist,.00001),N=normalize(n);
 if(dot(N,V)<0.)N=-N;
 float z=max(0.,dot(N,Sun));
 vec3 col;
 if(mat==2.){
  float rim=1.-abs(dot(V,N));
  float shimmer=noise2(vec2(p.x+p.y,p.z-T*2.8)*vec2(12.,7.5));
  col=mix(vec3(.31,.61,.68),vec3(1.35,1.44,1.43),.10+rim*rim*.59+shimmer*.55);
 }else{
  float sh=shade(N,z);
  if(mat==1.)col=water(V,dist,sh);
  else col=solid(N,V,dist,z,sh);
 }
 // Keep the foreground clear. A warmer, denser stratum lies on the horizon.
 float depth=max(0.,dist-(Mode==3.?12.:4.));
 float haze=1.-exp(-depth*(Mode==2.?.0075:Mode==3.?.00175:.0055));
 float low=exp(-abs(p.z)*.065);
 vec3 air=mix(Fog,vec3(.955,.784,.562),max(0.,dot(-V,Sun))*.47);
 col=mix(col,air,min(.95,haze*(.94+.17*low)));
 if(ph>0. && ph<3.){
  float seam=abs(edge(p)-R);
  col+=vec3(1.28,.68,.21)*exp(-seam*5.);
 }
 outC=vec4(grade(col)*Fade,1.);
}
'''
KV='''#version 330 core
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}
'''
KF='''#version 330 core
in vec2 uv; out vec4 outC; uniform vec3 Forward,Right,Up; uniform vec2 fov;
'''+LIGHT+'''
void main(){vec3 d=normalize(Forward+Right*(uv.x-.5)*2.*fov.x+Up*(uv.y-.5)*2.*fov.y);
outC=vec4(grade(sky(d))*Fade,1.);}
'''
PV='''#version 330 core
layout(location=0) in vec3 p;layout(location=1) in float sz;uniform mat4 VP;uniform float Pixel;
void main(){gl_Position=VP*vec4(p,1.);gl_PointSize=clamp(sz*Pixel/max(1.,gl_Position.w),1.,12.);}
'''
PF='''#version 330 core
out vec4 c;uniform float Fade;
void main(){float d=length(gl_PointCoord-.5);if(d>.5)discard;c=vec4(vec3(.82,.90,.89)*Fade,.76*pow(max(0.,1.-d*2.),.6));}
'''
