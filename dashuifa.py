"""Grand Fountain · condensing three centuries, not a measured survey.
Visual sources: Qianlong plate 15 «大水法正面», Palace Museum, Beijing,
https://www.dpm.org.cn/Uploads/File/pdf/32/4e/35/324e35d2f4fb81c795bd2c3c0f48bf67.pdf
https://www.dpm.org.cn/collection/paint/228650.html
https://www.yuanmingyuanpark.cn/cgll/zyjd/ccy/201101/t20110105_231505.html
https://www.yuanmingyuanpark.cn/ymyyj/yj040/201612/t20161230_1330939.html
The surviving scroll arch and broken columns are modelled after the supplied
photographs. Geometry, statuary, greenery, materials and sight lines interpreted.
"""
from math import pi,sin,cos,atan2,hypot
from random import Random
keys=[
 (0,(5.85,-10.55,1.52),(.35,.05,3.03)),
 (4,(4.85,-12.2,2.15),(.26,.10,3.47)),
 (8,(2.7,-15.15,2.90),(.04,-.54,3.27)),
 (11.5,(.64,-19.35,4.02),(0,-1.35,3.04)),
 (16,(-.75,-26.6,6.33),(0,-2.9,2.94)),
 (20.5,(0,-35.65,8.03),(0,-5.5,2.96)),
 (23,(.73,-34.90,7.65),(0,-5.40,2.90)),
 (26.5,(2.68,-27.5,5.4),(-.37,-5.,2.96)),
 (29.5,(4.14,-20.94,3.84),(-.68,-5.84,2.89)),
 (32,(5.65,-16.46,3.14),(-.14,-6.3,2.56))]
S=(-1,1)
W=(.875,.811,.700);HI=(.97,.91,.784);D=(.645,.599,.516)
B=(.31,.24,.131);B2=(.45,.325,.173);G=(.89,.623,.212);T=(.174,.335,.302)
def dim(c,f):return tuple(max(0.,min(1.,u*f)) for u in c)
def build(m):
 q=Random(1846)
 box,beam,ell,cyl,tri,quad=m.box,m.beam,m.ell,m.cyl,m.tri,m.quad
 # relief along the XZ plane. y is the front face. Auto orient toward camera.
 def face(pts,y,c):
  pts=list(pts)
  if sum(u[0]*v[1]-u[1]*v[0] for u,v in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
  if len(pts)==4:quad(*[(x,y,z) for x,z in pts],c)
  else:tri(*[(x,y,z) for x,z in pts],c)
 def strip(P,Q,y,depth,c):
  for i in range(1,len(P)):
   a,b,d,e=P[i-1],P[i],Q[i],Q[i-1]
   face((a,b,d,e),y,c)
   for j,k in ((a,b),(d,e)):
    quad((j[0],y,j[1]),(k[0],y,k[1]),(k[0],y+depth,k[1]),(j[0],y+depth,j[1]),dim(c,.93))
   if depth>.4:face((a,b,d,e),y+depth,dim(c,.77))
 def cord(P,y,r,c,n=5):
  for (x,z),(u,w) in zip(P,P[1:]):beam((x,y,z),(u,y,w),r,c,n)
 def whorl(x,y,z,r,s,c,turns=1.34,a0=.0):
  P=[(x+s*r*(1-.81*i/19)*cos(a0+turns*2*pi*i/19),z+r*(1-.81*i/19)*sin(a0+turns*2*pi*i/19)) for i in range(20)]
  cord(P,y,.122*r,c)
  ell(x,y,z,.154*r,.12*r,.154*r,c,7)
 def flower(x,y,z,r,c,count=8):
  for i in range(count):
   a=i*pi*2/count
   def l(t,k):return (x+t*r*cos(a)-k*r*sin(a),y,z+t*r*sin(a)+k*r*cos(a))
   A,Bb,C,E=l(.12,0),l(.62,-.24),l(1.,0),l(.62,.24)
   H=(x+r*.52*cos(a),y-.30*r,z+r*.52*sin(a))
   for j,k in ((A,Bb),(Bb,C),(C,E),(E,A)):tri(j,k,H,c)
  ell(x,y-.075*r,z,.24*r,.23*r,.24*r,HI,6)
 def column(x,y,z,h,r,c):
  box(x,y,z+.31*r,2.8*r,2.8*r,.62*r,c)
  cyl(x,y,z+.84*r,1.41*r,.56*r,c,12,r)
  cyl(x,y,z+h*.5,r,h-1.87*r,c,12,r*.84)
  cyl(x,y,z+h-1.12*r,r*.91,.51*r,HI,12,1.17*r)
  box(x,y,z+h-.46*r,2.97*r,2.97*r,.88*r,c)
  box(x,y,z+h-.12*r,3.42*r,3.42*r,.23*r,HI)
 # Central gate: two scrolls fold over a rectangular keystone gap.
 m.phase=0
 for s in S:
  x=1.59*s
  for typ in (1,2):
   X=x if typ==1 else 5.13*s
   # On the viewer's left the outer pier is missing above its plinth.
   m.phase=0
   box(X,0,.275,1.47,1.51,.65,D)
   widths=[1.81,1.56,1.25,.94,.75,.66,.633]
   heights=[.49,.72,.90,1.22,1.53,1.88,2.35]
   for j,(w,Z) in enumerate(zip(widths,heights)):
    if j==0:continue
    u=widths[j-1]; z=heights[j-1]
    box(X,0,z+.085,u*1.94,1.28,.17,D)
    for side in S:
     face([(X+side*.012,z),(X+side*u,z),(X+side*w,Z),(X+side*.012,Z)],-.667,W)
     for f,r,c in ((.97,.071,HI),(.81,.034,D),(.74,.046,W)):
      beam((X+side*u*f,-.695,z),(X+side*w*f,-.695,Z),r,c,6)
   flower(X,-.726,1.14,.507,HI)
   for j in range(3):ell(X,-.733,1.59+.20*j,.074,.096,.125,HI,6)
   for Y,H,K in ((.54,.11,3.81),(.65,.075,3.65),(2.29,.09,1.35),(2.395,.118,1.32)):
    box(X,0,Y,K,1.48,H,W)
   if typ==2 and s<0:m.phase=2
   zmax=4.82 if typ==1 else 5.18
   box(X,.0,(zmax+2.46)*.5,1.20,1.092,zmax-2.445,W)
   box(X,-.55,(zmax+2.44)*.5,.81,.058,zmax-2.56,dim(W,.945))
   for dx in S:
    for a,b,d,c in ((.55,.14,.14,HI),(.435,.079,.079,D),(.39,.067,.115,HI)):
     box(X+dx*a,-.501,(zmax+2.46)*.5,b,d+.067,zmax-2.46,c)
   if typ==2:
    for z,sx,sz,c in ((5.18,1.45,.185,D),(5.29,1.57,.1,HI),(5.406,1.72,.126,W)):box(X,0,z,sx,sx*.87,sz,c)
   flower(X,-.61,zmax-.35,.27,HI)
   for w in range(6):
    sx=.12*(-1 if w%2 else 1)*(1.-w*.11);z=zmax-.635-.139*w
    beam((X,-.607,z),(X+sx,-.631,z-.141),.054-w*.004,HI,6)
   box(X,-.601,zmax-1.06,.047,.046,1.04,HI)
  m.phase=0
  # Curved carven jamb, scroll and divided keystone.
  a=[];b=[]
  for j in range(15):
   t=j/14*pi*.5
   a.append((s*(.503+.493*(1-sin(t))),4.76+.743*(1-cos(t))))
   b.append((s*(2.19+.044*sin(t)),4.76+t*.55))
  strip(a,b,-.548,1.13,W)
  cord(a,-.557,.056,HI)
  a=[(s*.50,5.485),(s*.018,5.485)]
  b=[(s*2.221,5.61),(s*.038,6.67)]
  strip(a,b,-.551,1.155,W)
  for i in range(2):
   a=[];b=[]
   for j in range(22):
    u=j*pi/42
    a.append((s*(.36+(1.877-.125*i)*cos(u)),5.576+(1.55-.148*i)*sin(u)))
    b.append((s*(.04+(.46-.034*i)*cos(u)),5.501+(.457-.123*i)*sin(u)))
   if i==0:strip(a,b,-.58,1.23,W)
   cord(a,-.635,.086-.038*i,(HI,D)[i],6)
   cord(b,-.59,.041,(HI,D)[i])
  whorl(1.69*s,-.692,5.747,.57,s,HI,1.36,-.15)
  flower(1.10*s,-.626,5.553,.238,HI)
  flower(1.42*s,-.625,5.109,.222,HI,6)
  flower(.729*s,-.671,6.351,.261,HI,9)
  face([(.028*s,5.79),(.409*s,5.79),(.499*s,6.905),(.046*s,6.905)],-.617,W)
  box(.212*s,-.17,6.398,.365,.919,1.126,W)
  box(.207*s,-.653,5.967,.398,.107,.137,HI)
  # The missing middle and filigree crest are present only after the sweep.
  m.phase=2
  box(3.406*s,.385,3.612,2.898,.514,6.49,dim(W,.93))
  box(3.30*s,.086,3.777,1.765,.128,4.404,D)
  box(3.30*s,.021,3.770,1.549,.069,4.21,W)
  for x0 in (2.5,4.115):column(x0*s,-.204,1.923,4.456,.183,W)
  flower(3.316*s,-.038,4.332,.48,HI,10)
  for j in range(3):flower(3.325*s,-.051,3.559-.41*j,.191,HI)
  for z,h,dx,c in [(6.01,.25,.0,D),(6.31,.35,.12,W),(6.57,.12,.35,D),(6.695,.14,.42,HI)]:
   box(3.96*s,.01,z,3.79+dx,1.612+dx,h,c)
  # Scroll drops at the sides, lit finials.
  for v in S:
   whorl(4.94*s+v*.619,-.791,6.039,.377,v,HI,1.22,.62)
  for z,h,r,t,c in [(6.959,.452,.495,.293,W),(7.23,.14,.431,.396,HI),(7.695,.81,.255,.555,W),(8.188,.19,.654,.579,HI),(8.445,.37,.539,.213,W)]:cyl(5.043*s,0,z,r,h,c,12,t)
  ell(5.043*s,0,8.79,.165,.165,.25,G,8)
  a=[];b=[]
  for i in range(25):
   t=i/24
   X=s*(2.901-2.831*t)
   a.append((X,5.829+.77*t));b.append((X,6.578+2.46*(.5-.5*cos(pi*t))))
  strip(a,b,-.23,1.21,W);cord(b,-.267,.18,HI)
  whorl(1.53*s,-.696,7.468,.705,s,W,1.19,2.09)
  for j in range(3):flower((.653+.34*j)*s,-.746,8.202-.357*j,.213,HI,6)
  # curved buttress wings with raised trim
  lo=[];hi=[]
  for j in range(24):
   t=j/23; lo.append((s*(5.23+t*6.3),.2));hi.append((s*(5.23+t*6.3),1.41+4.05*(.5+.5*cos(pi*t))))
  strip(lo,hi,-.411,1.523,W);cord(hi,-.452,.167,HI)
  cord([(x,z-.30) for x,z in hi],-.481,.073,D)
  whorl(s*6.892,-.536,3.007,1.12,s,HI,1.30,.13)
  whorl(s*8.365,-.563,1.913,.627,-s,D,1.31,1.12)
  for j in range(4):flower(s*(6.7+j*1.19),-.593,1.059,.271,HI)
 m.phase=2
 # Shell-crowned stone canopy with lion spout and seven progressively larger dishes.
 for i in range(15):
  a=(i/14-.5)*pi*.9
  beam((0,-.808,8.786),(.888*sin(a),-.798,8.705+1.06*cos(a)),.092,HI,7)
  ell(.888*sin(a),-.798,8.705+1.062*cos(a),.103,.074,.155,(W,G)[i%2],6)
 flower(0,-.928,8.565,.648,G,13)
 box(0,.641,3.036,2.398,.32,6.25,T)
 for i in range(17):
  a=(i/16-.50)*pi*1.245
  beam((0,-.036,4.517),(.935*sin(a),-.248,4.476+.878*cos(a)),.113,HI,6)
 for i in range(12):
  a=2*pi*i/12
  ell(.437*cos(a),-.427,4.445+.429*sin(a),.162,.243,.205,B,7)
 ell(0,-.61,4.472,.45,.34,.44,B2,12)
 for s in S:
  ell(s*.181,-.899,4.521,.077,.051,.068,G,7)
  ell(s*.156,-.938,4.381,.167,.107,.127,B2,8)
 ell(0,-1.017,4.458,.131,.089,.069,B,7)
 m.jet((0,-1.06,4.263),(0,-1.28,3.81),4.265,-1)
 for j in range(7):
  z=3.8-j*.48;R=.338+j*.174;Y=-1.12-j*.26
  cyl(0,Y,z*.5,.21,z,D,8)
  cyl(0,Y,z-.157,R*.43,.258,W,22,R)
  cyl(0,Y,z,R,.079,HI,22)
  cyl(0,Y,z+.045,R*.961,.015,(.328,.571,.546),22)
  for i in range(9):
   a=.18+2.79*i/8
   m.jet((.978*R*cos(a),Y-R*sin(a),z+.044),((R+.059)*cos(a),Y-(R+.167)*sin(a),max(.314,z-.48)),z+.053,-1)
 # Lapidary base, apron and waterworks.
 m.phase=0
 for j in range(4):box(0,.38+j*.13,.047+j*.116,25.-.42*j,2.89-j*.19,.156,(D,W)[j%2])
 # Elliptic/botanical forebasin, hand built fluted stone coping. 
 def coping(x,y,rx,ry,z,flute=0,seg=100):
  for i in range(seg):
   a,b=[t*2*pi/seg for t in (i,i+1)]
   def P(t,d,h):
    v=flute*cos(10*t)
    return (x+(rx+v+d)*cos(t),y+(ry+v+d)*sin(t),z+h)
   for u,w,k,l,c in [(.37,0,.37,-z-.09,D),(.42,0,.42,.098,W),(.42,.098,-.034,.098,HI),(-.034,.098,-.034,-z,D)]:
    quad(P(a,u,w),P(b,u,w),P(b,k,l),P(a,k,l),dim(c,.973+.025*cos(i*3.4)))
 coping(0,-6.89,8.782,5.797,.376,.19)
 m.phase=2
 m.pool(0,-6.89,.317,9.024,6.054)
 # Tapering fountain towers partly screen far garden at the edges of the print.
 for s in S:
  x=11.70*s;y=-11.79
  coping(x,y,2.80,2.8,.426,0,52)
  m.pool(x,y,.406,2.84,2.84)
  for j in range(13):
   R=1.385-j*.0885; z=.407+j*.569
   box(x,y,z+.232,2*R,2*R,.482,(D,W)[j%2])
   box(x,y,z+.505,2*R+.162,2*R+.162,.115,HI)
   if j<5:box(x,y-R-.007,z+.219,R*1.43,.046,.291,T)
  for j in range(22):
   a=j*2*pi/22;X=x+2.19*cos(a);Y=y+2.19*sin(a); h=1.314 if j%2 else 2.608
   cyl(X,Y,.391+h*.5,.069,h,B,6)
   cyl(X,Y,.37+h,.173,.162,G,6,.088)
   m.jet((X,Y,.42+h),(x+2.48*cos(a),y+2.48*sin(a),.41),h+2.25,-1)
  for j in range(6):
   a=j*pi/3
   m.jet((x,y,7.80),(x+1.58*cos(a),y+1.58*sin(a),.455),8.72,-1)
 _bronzes(m)
 _grounds(m,q)
 m.phase=0

def _bronzes(m):
 # Court statuary, not live animals. One stag, eight tines, two fans of five hounds.
 cyl,beam,ell=m.cyl,m.beam,m.ell
 y=-7.15
 for r,z,h,c in [(1.45,.36,.22,D),(1.33,.518,.161,W),(.96,.651,.127,HI),(.854,.788,.138,B)]:
  cyl(0,y,z,r,h,c,16)
 ell(-.082,y,1.806,.852,.281,.357,B2,14)
 ell(.484,y,1.87,.289,.291,.407,B2,10)
 m.tube((.417,y,1.881),(.742,y,2.597),.246,.156,B2,10)
 ell(.826,y,2.577,.334,.195,.179,B2,11)
 ell(1.088,y,2.539,.173,.131,.091,B,8)
 beam((-.781,y,1.997),(-1.006,y,2.082),.087,B,6)
 for s in S:
  beam((.699,y+s*.086,2.629),(.54,y+s*.282,2.799),.06,B,6)
  ell(.91,y+s*.17,2.648,.042,.054,.052,G,6)
  for k in S:
   u=(k*.531-.029,y+s*.162,1.79)
   v=(k*.533-.076*s-.072,y+s*.177,1.325+.094*k)
   w=(k*.491-.152*s+.027*k,y+s*.201,.816)
   m.tube(u,v,.125,.052,B2,8);beam(v,w,.045,B,6)
   ell(*w,.098,.067,.08,B,6)
  a=(.731,y+s*.125,2.691)
  for j in range(4):
   b=(.699-.285*j,y+s*(.19+j*.151),2.937+j*.16)
   c=(b[0]+.156,b[1]+s*.049,b[2]+.279)
   m.tube(a,b,.061-j*.007,.047-j*.008,G,7)
   m.tube(b,c,.047-j*.006,.022,G,6);a=b
   m.jet(c,(1.88-j*1.42,y+s*(1.96+.62*j),.315),4.13+j*.42,-1)
  for j in range(5):
   a=(j-2)*.467;ux=-s*cos(a);uy=-sin(a)
   x=6.521*s*cos(a);Y=y+4.874*sin(a)
   def P(u,v,z):return (x+ux*u-uy*v,Y+uy*u+ux*v,z)
   cyl(x,Y,.415,.792,.247,W,12,.676)
   cyl(x,Y,.59,.623,.169,B,12)
   beam(P(-.389,0,1.07),P(.379,0,1.196),.169,B,8)
   ell(*P(.273,0,1.176),.21,.21,.234,B2,8)
   beam(P(.295,0,1.193),P(.529,0,1.432),.117,B,6)
   ell(*P(.582,0,1.449),.16,.166,.154,B2,8)
   beam(P(.631,0,1.461),P(.864,0,1.5),.078,B2,6)
   for k in S:
    beam(P(.553,.087*k,1.502),P(.405,.153*k,1.614),.068,B,5)
    for d in S:
     v=P(.438*d+.061*k,.112*k,.939)
     beam(P(.288*d,.082*k,1.177),v,.072,B2,6)
     beam(v,P(.414*d+.061*k,.101*k,.658),.046,B,5)
   beam(P(-.361,0,1.136),P(-.689,0,1.317),.059,B,6)
   beam(P(-.689,0,1.317),P(-.857,0,1.285),.044,B,6)
   m.jet(P(.859,0,1.483),(.37*s,y+.451*sin(a),1.67),2.348+.658*abs(a),-1)

def _grounds(m,q):
 from math import ceil
 box,beam,cyl,tri,quad=m.box,m.beam,m.cyl,m.tri,m.quad
 # Distant plantings and enclosing wall.
 m.phase=0
 box(0,13.78,1.607,64,1,3.28,(.453,.417,.294))
 box(0,13.78,3.36,64,1.31,.3,dim(T,.761))
 for s in S:
  for j in range(25):
   x=s*(q.uniform(6.03,25.0) if j>=4 else q.uniform(.03,5.3))
   h=q.uniform(5.3,12.33) if j>=4 else q.uniform(4.1,6.37)
   m.plant(x,q.uniform(13.97,17.55),0,q.uniform(2.8,4.8),h,381+j+85*s)
  for j in range(9):
   m.plant(s*q.uniform(15.8,20.),q.uniform(-11.,9.),0,q.uniform(1.84,3.43),q.uniform(4.2,10.4),251+j+43*s)
  for i in range(10):
   box(14.6*s,2.813+i*.33,.16*i,8.65,.40,.30,dim(W,.887))
  box(16.0*s,9.0,.646,14.30,7.36,1.572,D)
  box(16.0*s,9.0,1.49,14.66,7.56,.234,W)
 m.phase=2
 for s in S:
  for k in range(14):
   x=s*(8.826+.702*k)
   box(x,5.296,2.204,.166,.183,1.254,W)
   cyl(x,5.296,2.741,.146,.193,HI,6,.08)
  box(13.545*s,5.296,2.652,9.57,.243,.136,W)
  for i in range(3):m.plant(s*(10.48+2.79*i),3.649,0,1.31,5.25-i*.262,187+i+38*s)
 box(0,-5,-.033,44.,39.,.1,(.509,.467,.387))
 for j in range(15):
  Y=-20.45+j*1.432
  for i in range(22):
   X=-16.482+i*1.57+.763*(j%2)
   if (X/8.7)**2+((Y+7.)/5.5)**2<.84:continue
   box(X,Y,.041,1.55,1.414,.041,dim((.79,.722,.583),q.uniform(.784,.933)))
 for x in [-15.74,-9.62,9.62,15.74]:
  for y in [-17.125,-10.33,-3.54]:box(x,y,.079,.167,6.815,.036,T)
 for j in range(51):
  x=(j-25)*.608
  box(x,-14.82,.09,.414,.414,.055,(D,T)[j%2],pi/4)
 # Two cypress pairs frame the view of the fountain niche.
 for s in S:
  for j in range(3):
   x=s*(8.85+j*.56);y=-4.312+j*.932
   cyl(x,y,.383,.491,.745,D,10,.616);cyl(x,y,.76,.674,.123,HI,10)
   cyl(x,y,1.1,.105,1.003,B,7)
   for k in range(4):
    c=dim((.185,.336,.207),.657+k*.113)
    cyl(x,y,1.905+.623*k,.882-.153*k,1.715,c,11,.308-.09*k)
 # Present-day ruins: broken ashlar stone, uneven land, blades of grass.
 m.phase=1
 box(0,-4.,-.074,50,47,.144,(.311,.338,.155))
 for s in S:
  for j in range(7):
   x=s*(2.36+j*1.856);y=q.uniform(4.66,10.57)
   height=q.uniform(.79,1.81) if j not in (1,3,6) else q.uniform(5.47,7.16)
   box(x,y,.632,2.293,4.17,1.282,D)
   if height<2:continue
   box(x,y,1.459,1.496,1.449,.37,W)
   box(x,y,height*.5+.7,.826,.823,height-1.4,dim(W,.948))
   for k in (-1,1):box(x+k*.356,y-.396,height*.5+.701,.128,.157,height-1.51,W)
   box(x,y,height-.12,1.016,1.036,.268,D)
   box(x,y,height+.128,1.362,1.244,.287,W)
  for j in range(6):
   m.plant(s*q.uniform(8.4,14.04),q.uniform(-3.798,6.69),0,q.uniform(1.4,2.147),q.uniform(3.39,8.8),68+j+17*s)
 def block(x,y,z,u,v,h,c,A):
  cs,sn=cos(A),sin(A)
  def p(a,b,H):return (x+a*u*cs-b*v*sn,y+a*u*sn+b*v*cs,z+H)
  base=[(-.49,-.363),(-.37,-.49),(.39,-.49),(.49,-.37),(.49,.42),(.38,.49),(-.394,.49),(-.49,.38)]
  u0,v0=q.uniform(-.13,.13),q.uniform(-.13,.13)
  rings=[[p(a*f,b*f,(level+a*u0+b*v0)*h) for a,b in base] for f,level in ((1.,0.),(.971,.842),(.847,1.))]
  for lo,hi in zip(rings,rings[1:]):
   for j in range(8):quad(lo[j-1],lo[j],hi[j],hi[j-1],c)
  for j in range(2,8):tri(rings[-1][0],rings[-1][j-1],rings[-1][j],c)
 for i in range(197):
  A=q.uniform(-pi,pi);x=q.uniform(-13.,13.);y=q.uniform(-13.5,3.1)
  if abs(x-5.65)<1.2 and y<-9.55:continue
  if abs(x)<.84 and y<0 and i%3:continue
  R=q.uniform(.38,1.737) if i%3==1 else q.uniform(.153,.794)
  u,v,h=R*1.36,R*.799,R*q.uniform(.384,.669)
  c=dim((.788,.718,.605),q.uniform(.666,1.079))
  block(x,y,-.099,u,v,h,c,A)
  if R>1.31:
   block(x,y,h*.71,u*.887,v*.847,h*.354,dim(c,1.1),A-.11)
   block(x,y,h*.942,u*.926,v*.898,h*.149,c,A-.14)
 for i in range(560):
  x=q.uniform(-12.,12.);y=q.uniform(-14.7,.145)
  a=q.random()*pi*2;h=q.uniform(.057,.306)
  for j in range(4):
   a+=1.74;X=x+cos(a)*h;Y=y+sin(a)*h
   tri((x,y,.001),(x+.053,y,.001),(X,Y,h*q.uniform(.76,1.34)),dim((.413,.473,.154),q.uniform(.67,1.23)))
