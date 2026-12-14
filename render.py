#!/usr/bin/env python3
import sys,math,os,subprocess,time,importlib,random
from bisect import bisect_right
from ctypes import *
from array import array
import numpy as np
from mesh import Mesh,unit,cross,sub,scale,add
import gl as g
import shaders as s
fov=math.tan(math.radians(19.45))
envs=[
 ((-.67,-.55,.53),(.66,.70,.72),(.27,.46,.64),(1.,.85,.65),0),
 ((-.57,-.54,.61),(.68,.73,.75),(.25,.47,.67),(1.0,.88,.66),1),
 ((-.32,-.87,.39),(.53,.51,.43),(.34,.43,.51),(1.0,.79,.46),2),
 ((-.78,-.25,.50),(.75,.77,.70),(.36,.59,.70),(1.,.84,.60),3)]
def basis(eye,aim):
 d=unit(sub(aim,eye)); r=unit(cross(d,(0,0,1))); u=cross(r,d)
 return d,r,u
def view(eye,aim):
 d,r,u=basis(eye,aim);m=np.eye(4,dtype='f')
 for j,v in enumerate((r,u,scale(d,-1))):
  m[j,:3]=v;m[j,3]=-sum(a*b for a,b in zip(v,eye))
 return m
def persp(aspect):
 z,f=.075,1400.
 return np.array([[1/(fov*aspect),0,0,0],[0,1/fov,0,0],[0,0,(f+z)/(z-f),2*f*z/(z-f)],[0,0,-1,0]],'f')
def ortho(v,near,far):
 return np.diag([1/v,1/v,-2/(far-near),1]).astype('f')+np.array([[0,0,0,0],[0,0,0,0],[0,0,0,-(far+near)/(far-near)],[0,0,0,0]],'f')
def sm(a,b,x):
 u=max(0,min(1,(x-a)/(b-a)));return u*u*(3-2*u)
def cam(keys,t):
 j=max(0,min(len(keys)-2,bisect_right([k[0] for k in keys],t)-1));a,b=keys[j:j+2]
 a0=keys[max(0,j-1)];b1=keys[min(len(keys)-1,j+2)]
 h=b[0]-a[0];x=max(0,min(1,(t-a[0])/h))
 def inter(q):
  p0,p1,p2,p3=[np.asarray(k[q]) for k in (a0,a,b,b1)]
  # Nonuniform Hermite spline, endpoint tension smooths editorial cuts.
  m1=(p2-p0)*h/(b[0]-a0[0])*.73; m2=(p3-p1)*h/(b1[0]-a[0])*.73
  return tuple((2*x**3-3*x*x+1)*p1+(x**3-2*x*x+x)*m1+(-2*x**3+3*x*x)*p2+(x**3-x*x)*m2)
 return inter(1),inter(2)
def west(m,mode):
 r=random.Random(1960+mode);m.box(0,5,-.23,850,850,.2,(.235,.254,.152))
 for i in range(76 if mode==0 else 56):
  if i<27:x,y=r.uniform(-73,73),r.uniform(17,46)
  else:
   x,y=r.choice([-1,1])*r.uniform(24,74),r.uniform(-35,44)
  ht=r.uniform(4,11);m.plant(x,y,-.12,ht*r.uniform(.28,.46),ht,i+471)
 # Grass and loose leaf clusters in close foreground, not over the historic pool.
 for i in range(350 if mode==0 else 120):
  y=r.uniform(-48,10);x=r.uniform(-38,38)
  if (mode==1 and abs(x)<18) or (mode==0 and abs(x)<11 and y>-17):continue
  c=r.choice(((.21,.25,.08),(.28,.31,.11),(.35,.37,.14),(.18,.23,.11)))
  for j in range(4):
   a=r.random()*6.28;h=r.uniform(.09,.27);dx=math.cos(a)*h*.5;dy=math.sin(a)*h*.5
   m.tri((x-.045,y,-.13),(x+.04,y,-.13),(x+dx,y+dy,h-.13),c)

def scene(idx):
 m=Mesh()
 if idx==0:
  west(m,idx);from dashuifa import build,keys;build(m)
 elif idx==1:
  west(m,idx);from haiyantang import build,keys;build(m)
 elif idx==2:
  from landscape import study,studykeys as keys;study(m)
 else:
  from landscape import lake,lakekeys as keys;lake(m)
 if idx==3 and keys[-1][0]<92.49: keys=[*keys[:-1],(92.5,*keys[-1][1:])];
 return m,keys
JET_CACHE={}

def drops(m,t,idx,R=0):
 p=array('f'); jmesh=Mesh();jmesh.material=2
 for j,(a,b,h,phase) in enumerate(m.jets):
  if idx==0:amt=sm(17.2,25.5,t+j*.012)
  elif 0<=phase<=11:
   local=(t-34.)/1.14
   amt=(1-sm(.37,.91,abs(local-((phase-6)%12))))*sm(33,34,t)
   amt=max(amt,.72*sm(47.2,48.0,t)*(1-sm(51.2,52,t)))
  else:amt=sm(32,35,t)
  if amt<.015:continue
  def q(u):return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u, a[2]+(b[2]-a[2])*u+4*(h-(a[2]+b[2])*.5)*u*(1-u))
  length=min(1.,amt*1.55)
  # Cache the high-count cascade geometry. Animated droplets are generated separately.
  if idx==0:
   steps=min(30,max(1,round(length*30)))
   key=(j,steps)
   if key not in JET_CACHE:
    tube=Mesh();tube.material=2
    how=14 if abs(a[0]-b[0])+abs(a[1]-b[1])>1 else 7
    for i in range(how):
     u=i/how*(steps/30);v=(i+1)/how*(steps/30)
     tube.beam(q(u),q(v),.014+.012*(1-u),(.7,.84,.83),4)
    JET_CACHE[key]=tube.rows
   jmesh.rows.extend(JET_CACHE[key])
  else:
   for i in range(18):
    u=i/18*length;v=(i+1)/18*length
    r=(.016+.013*(1-u))*(1+.20*math.sin(u*43-t*22+j))
    jmesh.beam(q(u),q(v),r,(.7,.84,.83),5)
  for i in range(13 if idx==0 else 30):
   u=((i*.23137+t*.98+j*.335)%1.0)*length
   x,y,z=q(u); v=(.02+u*.075)
   x+=v*math.sin(i*7.178+j*11.14);y+=v*math.cos(i*12.8+j*3.7);z+=v*math.sin(i*22.21+j)
   p.extend((x,y,z,.12+.06*math.sin(i*5.82)))
  if length>.85:
   for i in range(8 if idx==0 else 22):
    u=(t*1.8+i*.381)%1;d=.55*u
    p.extend((b[0]+d*math.sin(i*2.395),b[1]+d*math.cos(i*2.395),b[2]+.62*u*(1-u),.095))
 if idx==0 and 10<t<19:
  q=random.Random(1631)
  for i in range(370):
   u=(t*(.60+.22*q.random())+q.random())%1.
   y=q.uniform(-17,1);z=q.uniform(.0,8.9)+u*.7
   x=(R-z*.48)/.52+q.uniform(-1.4,1.4)
   if abs(x)<16:p.extend((x,y,z,.09+.12*(1-u)))
 return jmesh.rows,p
loc={}
def uni(p,**kw):
 for k,v in kw.items():
  t=(p,k)
  if t not in loc:loc[t]=g.GetUniformLocation(p,k.encode())
  j=loc[t]
  if j<0:continue
  if isinstance(v,np.ndarray):g.UniformMatrix4fv(j,1,1,v.ctypes.data)
  elif isinstance(v,tuple):
   (g.Uniform2f if len(v)==2 else g.Uniform3f)(j,*v)
  else:g.Uniform1f(j,v)
def shotfade(t):
 v=sm(0,1.2,t)*(1-sm(91.20,92.48,t))
 for a in (32,52,69):
  v*=.16+.84*sm(.02,.43,abs(t-a))
 return v
def main():
 w,h,idx,start,stop=map(int,sys.argv[1:6]); target=sys.argv[6]
 g.init(w,h);print(g.GetString(0x1f01),file=sys.stderr)
 lit=g.program(s.SV,s.SF);sha=g.program(s.SV,s.SD);sky=g.program(s.KV,s.KF);pt=g.program(s.PV,s.PF)
 vao,b=g.mesh(array('f'));delta,db=g.mesh(array('f'));points,pb=g.mesh(array('f'),True)
 m,keys=scene(idx)
 print('Triangles',len(m.rows)//33,'jets',len(m.jets),file=sys.stderr)
 g.setrows(b,m.rows,0x88e4);vn=len(m.rows)//11
 shadowres=2048;fb,texture=g.depth(shadowres)
 ref=bool(idx in (0,1,3) and m.pools and not os.getenv('NOREFLECT'))
 if ref:
  wz=max(m.pools,key=lambda x:x[1])[0]; rw,rh=max(256,w//4),max(144,h//4)
  rfb,rtex=g.reflection(rw,rh);mirror=np.eye(4,dtype='f');mirror[2,2]=-1;mirror[2,3]=wz*2
 else:wz=0.
 g.UseProgram(lit);g.Uniform1i(g.GetUniformLocation(lit,b'reflectionMap'),1)
 sun,fog,skyt,sc,mode=envs[idx];sun=unit(sun)
 center=(0,1,2) if idx!=3 else (0,0,3)
 ls=ortho((45,45,20,160)[idx],.1,425)@view(add(center,scale(sun,155)),center)
 raw=create_string_buffer(w*h*4); mv=memoryview(raw).cast('B')
 still=target.endswith('.png')
 if not still:
  vf='vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
  if os.getenv('TITLES'):
   vf+=f",setpts=PTS+{start},ass=titles.ass,setpts=PTS-STARTPTS"
  args=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','bgra','-video_size',f'{w}x{h}','-framerate','24','-i','pipe:0','-an','-vf',vf,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-preset',os.getenv('PRESET','veryfast'),'-crf',os.getenv('CRF','19'),'-threads',os.getenv('ENC_THREADS','2'),'-filter_threads','1',target]
  ff=subprocess.Popen(args,stdin=subprocess.PIPE,bufsize=0)
 last=None
 for i in range(start,stop):
  t=i/24;fade=shotfade(t);eye,aim=cam(keys,t);d,r,u=basis(eye,aim)
  vp=persp(w/h)@view(eye,aim)
  R=-31.+66*sm(8.3,20.6,t) if idx==0 else 40
  k=round(R*1.25)
  if last!=k:
   last=k;g.BindFramebuffer(0x8d40,fb);g.Viewport(0,0,shadowres,shadowres);g.Enable(0xb71);g.Clear(0x100)
   g.UseProgram(sha);uni(sha,VP=ls,R=R,T=t);g.BindVertexArray(vao);g.DrawArrays(4,0,vn)
  cf=fog
  if idx==0:
   f=sm(9,23,t);cf=tuple(a*(1-f)+b*f for a,b in zip((.57,.60,.59),fog))
  common=dict(Sun=sun,Fog=cf,SkyTop=skyt,SunColor=sc,Fade=fade,Mode=mode)
  def pass_scene(fbo,ww,hh,refl):
   dv,rv,uv=([(d[0],d[1],-d[2]),(r[0],r[1],-r[2]),(u[0],u[1],-u[2])]) if refl else (d,r,u)
   g.BindFramebuffer(0x8d40,fbo);g.Viewport(0,0,ww,hh)
   g.Clear(0x100);g.Disable(0xb71);g.UseProgram(sky);uni(sky,Forward=dv,Right=rv,Up=uv,fov=(fov*w/h,fov),**common)
   g.BindVertexArray(vao);g.DrawArrays(4,0,3)
   g.Enable(0xb71);g.UseProgram(lit);g.ActiveTexture(0x84c0);g.BindTexture(0xde1,texture)
   if ref:
    g.ActiveTexture(0x84c1);g.BindTexture(0xde1,0 if refl else rtex);g.ActiveTexture(0x84c0)
   uni(lit,VP=vp@mirror if refl else vp,Light=ls,Eye=eye,T=t,R=R,Pass=float(refl),Reflect=float(ref and not refl),Res=(float(w),float(h)),WZ=wz,**common)
   g.BindVertexArray(vao);g.DrawArrays(4,0,vn)
  if ref:pass_scene(rfb,rw,rh,True)
  pass_scene(0,w,h,False)
  if m.jets:
   wr,dr=drops(m,t,idx,R)
   if wr:g.setrows(db,wr,0x88e0);g.BindVertexArray(delta);g.DrawArrays(4,0,len(wr)//11)
   if dr:
    g.UseProgram(pt);uni(pt,VP=vp,Pixel=h*.49,Fade=fade)
    g.Enable(0x8642);g.Enable(0xbe2);g.BlendFunc(0x302,0x303);g.DepthMask(0)
    g.setrows(pb,dr,0x88e0);g.BindVertexArray(points);g.DrawArrays(0,0,len(dr)//4)
    g.DepthMask(1);g.Disable(0xbe2)
  g.ReadPixels(0,0,w,h,0x80e1,0x1401,addressof(raw))
  if still:
   from PIL import Image
   Image.frombytes('RGBA',(w,h),raw.raw,'raw','BGRA',0,-1).convert('RGB').save(target);break
  while True:
   n=ff.stdin.write(mv)
   if n==len(mv):break
   left=mv[n:]
   while left:left=left[ff.stdin.write(left):]
   break
  if i==start or (i-start+1)%48==0:print(f'{idx} {i+1}/{stop} {time.strftime("%H:%M:%S")}',file=sys.stderr)
 if not still:
  ff.stdin.close()
  if ff.wait()!=0:raise SystemExit('encode failed')
if __name__=='__main__':main()
