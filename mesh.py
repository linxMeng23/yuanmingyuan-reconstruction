import math as M
import random
from array import array
sin,cos,pi=M.sin,M.cos,M.pi
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,n):return tuple(x*n for x in a)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(v):
 n=M.sqrt(sum(x*x for x in v)) or 1
 return scale(v,1/n)
class Mesh:
 def __init__(self):
  self.phase=0;self.rows=array('f');self.jets=[];self.pools=[];self.material=0
 def tri(self,a,b,c,color):
  n=unit(cross(sub(b,a),sub(c,a)))
  for p in (a,b,c):self.rows.extend((*p,*n,*color[:3],self.phase,self.material))
 def smooth(self,positions,normals,color):
  for p,n in zip(positions,normals):self.rows.extend((*p,*n,*color[:3],self.phase,self.material))
 def quad(self,a,b,c,d,color):
  self.tri(a,b,c,color);self.tri(a,c,d,color)
 def box(self,x,y,z,sx,sy,sz,color,rot=0):
  cs=cos(rot);ss=sin(rot)
  p=[]
  for k in [-1,1]:
   for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]:
    xx=i*sx*.5;yy=j*sy*.5
    p.append((x+xx*cs-yy*ss,y+xx*ss+yy*cs,z+k*sz*.5))
  self.quad(*(p[i] for i in (4,5,6,7)),color)
  self.quad(*(p[i] for i in (3,2,1,0)),color)
  for i in range(4):
   j=(i+1)%4;self.quad(p[i],p[j],p[j+4],p[i+4],color)
 def tube(self,a,b,r,s,color,n):
  t=unit(sub(b,a));u=unit(cross((0,1,0) if abs(t[2])>.7 else (0,0,1),t));v=cross(t,u)
  pts=[add(scale(u,cos(2*pi*i/n)),scale(v,sin(2*pi*i/n))) for i in range(n)]
  for i in range(n):
   q,p=pts[i],pts[(i+1)%n]
   x=add(a,scale(q,r));y=add(a,scale(p,r));z=add(b,scale(p,s));w=add(b,scale(q,s))
   if n>=10:
    nir=(r-s)/(M.sqrt(sum(k*k for k in sub(a,b))) or 1)
    nq=unit(add(q,scale(t,nir)));np=unit(add(p,scale(t,nir)))
    self.smooth((x,y,z,x,z,w),(nq,np,np,nq,np,nq),color)
   else:self.quad(x,y,z,w,color)
   self.tri(a,y,x,color); self.tri(b,w,z,color)
 def cyl(self,x,y,z,r,h,color,n=16,r2=None):
  self.tube((x,y,z-h/2),(x,y,z+h/2),r,r if r2 is None else r2,color,n)
 def beam(self,a,b,r,color,n=8):self.tube(a,b,r,r,color,n)
 def ell(self,x,y,z,rx,ry,rz,color,n=12):
  n=max(5,int(n));k=max(3,n//2)
  P=[];N=[]
  for j in range(k+1):
   lat=pi*(j/k-.5); pc=[];nc=[]
   for i in range(n):
    a=2*pi*i/n;u=cos(lat)*cos(a);v=cos(lat)*sin(a);w=sin(lat)
    pc.append((x+rx*u,y+ry*v,z+rz*w));nc.append(unit((u/max(.0001,rx),v/max(.0001,ry),w/max(.0001,rz))))
   P.append(pc);N.append(nc)
  for j in range(k):
   for i in range(n):
    h=(i+1)%n
    self.smooth((P[j][i],P[j][h],P[j+1][h],P[j][i],P[j+1][h],P[j+1][i]),
       (N[j][i],N[j][h],N[j+1][h],N[j][i],N[j+1][h],N[j+1][i]),color)
 def tuft(self,p,r,h,q,base):
  # Irregular leaf volumes with a smooth silhouette, then sparse angled leaf clusters.
  n=8;k=4;rows=[];nr=[]
  for j in range(k+1):
   lat=pi*(j/k-.5);ps=[];ns=[]
   for i in range(n):
    f=2*pi*i/n;ca,sa=cos(f),sin(f)
    detail=1+q.uniform(-.16,.14)*cos(lat)
    a,b,c=r*cos(lat)*ca,r*cos(lat)*sa,h*sin(lat)
    ps.append(add(p,(a*detail,b*detail,c*detail)));ns.append(unit((a/(r*r),b/(r*r),c/(h*h))))
   rows.append(ps);nr.append(ns)
  for j in range(k):
   for i in range(n):
    k1=(i+1)%n;shade=q.uniform(.86,1.10);col=tuple(c*shade for c in base)
    p0,p1,p2,p3=rows[j][i],rows[j][k1],rows[j+1][k1],rows[j+1][i]
    n0,n1,n2,n3=nr[j][i],nr[j][k1],nr[j+1][k1],nr[j+1][i]
    self.smooth((p0,p1,p2,p0,p2,p3),(n0,n1,n2,n0,n2,n3),col)
  for j in range(15 if r>1 else 9):
   a=q.uniform(0,2*pi);b=q.uniform(-.79,1.22);s=q.uniform(.75,1.13)
   pos=add(p,(r*cos(a)*cos(b)*s,r*sin(a)*cos(b)*s,h*sin(b)*s))
   ex,ey=unit((-sin(a),cos(a),q.uniform(-.47,.47))),unit((cos(a),sin(a),1.0))
   u=r*q.uniform(.06,.18);v=h*q.uniform(.07,.21); tint=q.uniform(.78,1.30)
   col=tuple(c*tint for c in base)
   pt0=add(pos,scale(ex,-u));pt1=add(pos,scale(ey,v));pt2=add(pos,scale(ex,u));pt3=add(pos,scale(ey,-v))
   n=unit(cross(sub(pt1,pt0),sub(pt2,pt0)))
   if n[2]<0:n=scale(n,-1)
   self.smooth((pt0,pt1,pt2,pt0,pt2,pt3),(n,)*6,col)
 def plant(self,x,y,z,r,h,seed):
  if r<=0 or h<=0:return
  q=random.Random(seed);pine=q.random()<.41
  tx,ty=q.uniform(-.18,.18)*r,q.uniform(-.16,.16)*r
  bark=q.choice(((.15,.105,.066),(.22,.157,.092),(.19,.148,.103)))
  trunk=[(x,y,z),(x+tx*.26,y+ty*.34,z+h*.34),(x+tx*.74,y+ty*.70,z+h*.64),(x+tx,y+ty,z+h*.96)]
  for i in range(3):self.tube(trunk[i],trunk[i+1],max(.025,r*(.082-i*.021)),max(.016,r*(.061-i*.022)),bark,7)
  tone=q.choice(((.128,.239,.125),(.186,.272,.117),(.122,.215,.143),(.19,.293,.145),(.267,.288,.139)))
  for i in range(10 if pine else 12):
   a=i*2.399963+q.uniform(-.30,.30);g=i/(9 if pine else 11)
   f=q.uniform(.36,.88)*(1-g*.54);sz=h*(.44+.45*g)
   px=x+tx*g+r*f*cos(a);py=y+ty*g+r*f*sin(a)
   start=(x+tx*g*.7,y+ty*g*.7,z+sz-h*q.uniform(.09,.17));end=(px,py,z+sz)
   bent=add(scale(start,.50),scale(end,.50));bent=add(bent,(0,0,-h*.03))
   self.tube(start,bent,max(.008,r*.031*(1-.56*g)),max(.006,r*.018),bark,5)
   self.tube(bent,end,max(.006,r*.018),max(.004,r*.006),bark,5)
   k=q.uniform(.74,1.15)*(1-g*.37)
   col=tuple(v*k*1.16 for v in tone)
   lr=r*q.uniform(.32,.56)*(1-g*.22);lh=h*q.uniform(.064,.086) if pine else h*q.uniform(.083,.133)
   self.tuft(end,lr,lh,q,col)
   if i%2==0:self.tuft(add(end,(cos(a+.78)*lr*.64,sin(a+.78)*lr*.64,lh*.28)),lr*.67,lh*.74,q,scale(col,1.07))
 def arch(self,x,y,z,r,thick,depth,color):
  for i in range(20):
   a,b=pi*i/20,pi*(i+1)/20
   def p(t,R,side):return (x+R*cos(t),y+side*depth/2,z+R*sin(t))
   k=[p(a,r,-1),p(b,r,-1),p(b,r+thick,-1),p(a,r+thick,-1)]
   l=[p(a,r,1),p(b,r,1),p(b,r+thick,1),p(a,r+thick,1)]
   self.quad(k[3],k[2],k[1],k[0],color);self.quad(*l,color)
   for j in (0,2):self.quad(k[j],k[(j+1)%4],l[(j+1)%4],l[j],color)
 def pool(self,x,y,z,rx,ry):
  self.pools.append((z,rx*ry));self.material=1
  for i in range(128):
   a,b=2*pi*i/128,2*pi*(i+1)/128
   self.tri((x,y,z),(x+rx*cos(a),y+ry*sin(a),z),(x+rx*cos(b),y+ry*sin(b),z),(.12,.29,.255))
  self.material=0
 def jet(self,origin,target,apex,phase=0):self.jets.append((origin,target,apex,phase))
