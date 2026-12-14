"""Imperial study and Fuhai, two composed views, not measured floorplans.

Sources: Palace Museum, The Forty Scenes (dpm.org.cn/ancient/hall/158709.html).
Scholars' rooms: yuanmingyuanpark.cn/xs/ktsb/202204/t20220427_4521806.html
and yuanmingyuanpark.cn/xs/ktsb/202412/t20241205_4743030.html.
Three islands, two bridges, eastern hexagonal pavilion:
yuanmingyuanpark.cn/cgll/zyjd/ymy/fhjq/201101/t20110105_231469.html
yuanmingyuanpark.cn/xs/ktsb/202005/t20200506_4402576.html.
The specific desk, circular window, props, buildings and compressed
shoreline are artistic conjecture. Positive Y is into the image.
"""
from math import pi, sin, cos, atan2, hypot, sqrt
from random import Random

studykeys = [
    (52, (-.58,-6.6,2.14), (.03,1.25,1.84)),
    (55, (-.60,-3.88,1.84), (.18,1.35,1.55)),
    (58, (-.78,-1.66,1.58), (.30,.99,1.28)),
    (61, (-.50,-.64,1.54), (.22,.63,1.064)),
    (63.5, (.12,-.26,1.59), (.07,.56,1.033)),
    (65.5, (.62,.35,1.91), (.34,2.25,1.88)),
    (67.5, (.45,2.05,2.20), (.4,8.60,2.23)),
    (69, (.09,4.65,2.06), (1.0,13.6,2.46)),
]
lakekeys = [
    (69, (38,-41,2.5), (21,-11,3.86)),
    (72.5, (28.3,-28.5,5.46), (20,-11,4.35)),
    (76.5, (15,-25.8,13.6), (4.9,-2.6,5.38)),
    (80.5, (1.5,-34,28.2), (-.5,2.2,4.1)),
    (84.5, (-20,-53,55), (-.4,5.7,3.2)),
    (88, (-49,-78,88), (-1.7,10,2)),
    (90, (-69,-94,111), (-3,13,1.5)),
    (92.5, (-93,-115,138), (-4,16,1.1)),
]
PAPER=(.95,.84,.63)
GOLD=(.935,.679,.286)
JADE=(.143,.406,.344)
CARMINE=(.63,.177,.092)
WARM=(.45,.218,.113)
WOOD=(.317,.126,.077)
INK=(.095,.083,.075)
STONE=(.816,.757,.627)
DARK=(.134,.111,.096)
TILE=(.167,.311,.298)
SLATE=(.202,.233,.232)
BRASS=(.685,.437,.145)
SILK=(.80,.304,.104)
def tone(c,s):
    return tuple(min(.999,s*p) for p in c)

def roof(m,x,y,z,w,d,rise,tile=TILE,detail=1):
    """Sweep four hipped surfaces, easing the slope around raised eaves."""
    a,b=w/2,d/2
    ridge=max(.001,a-b*.83)
    def pt(t,u,s):
        return (x+u*(ridge*t+a*(1-t)),y+s*b*(1-t),
                z+rise*(t**1.66+.24*abs(u)**4*(1-t)**2.6))
    nu,nt=(16,6) if detail==2 else ((8,4) if detail else (4,2))
    for s in [-1,1]:
        for i in range(nu):
            u,v=2*i/nu-1,2*(i+1)/nu-1
            for j in range(nt):
                t,T=j/nt,(j+1)/nt
                p=(pt(t,u,s),pt(t,v,s),pt(T,v,s),pt(T,u,s))
                m.quad(*(p if s<0 else p[::-1]),tone(tile,.974 if (i+j)%2==0 else 1.005))
            m.beam(pt(0,u,s),pt(0,v,s),d*.019,BRASS if detail else STONE,5)
            if detail==2:
                for k in range(2):
                    u1=u+(v-u)*k*.5
                    for j in range(nt):
                        p,q=pt(j/nt,u1,s),pt((j+1)/nt,u1,s)
                        m.beam(p,q,.0092*d,tone(tile,1.38),4)
        def side(t,u):
            return (x+s*(a*(1-t)+ridge*t),y+b*u*(1-t),
                    z+rise*(t**1.66+.24*abs(u)**4*(1-t)**2.6))
        for i in range(nu//2):
            u,v=4*i/nu-1,4*(i+1)/nu-1
            for j in range(nt):
                t,T=j/nt,(j+1)/nt
                p=(side(t,u),side(t,v),side(T,v),side(T,u))
                m.quad(*(p if s>0 else p[::-1]),tile)
            m.beam(side(0,u),side(0,v),d*.018,BRASS if detail else STONE,5)
        for u in [-1,1]:
            for j in range(nt):
                m.beam(pt(j/nt,u,s),pt((j+1)/nt,u,s),d*.021,tone(tile,1.42),5)
    m.box(x,y,z+rise+.028*d,2*ridge+.24*d,.058*d,.056*d,tone(tile,1.32))
    for s in [-1,1]:
        m.beam((x+s*(ridge+.06*d),y,z+rise),(x+s*(ridge+.15*d),y,z+rise+.16*d),d*.033,tone(tile,1.42),6)
        if detail:
            m.ell(x+s*(ridge+.14*d),y,z+rise+.14*d,.046*d,.036*d,.056*d,BRASS,6)

def hall(m,x,y,z,w,d,h,tile=TILE,detail=1,openair=False):
    m.box(x,y,z+h*.054,w*1.09,d*1.09,h*.108,STONE)
    for u,v in [(1,.77),(.93,.82),(1.08,.873)]:
        m.box(x,y,z+h*v,w*u,d*u,.058*h,CARMINE if u==1 else (JADE if u<1 else WOOD))
    if not openair:
        m.box(x,y,z+h*.42,w*.812,d*.77,h*.69,tone(PAPER,.95))
    N=(5 if w>1.65*d else 3)
    for s in [-1,1]:
        for j in range(N+1):
            X=x+w*.46*(2*j/N-1)
            m.cyl(X,y+s*d*.431,z+h*.45,h*.036,h*.74,CARMINE,8 if detail else 5)
            if detail:
                m.box(X,y+s*d*.438,z+h*.763,.132*h,.17*h,.1*h,GOLD)
                m.box(X,y+s*d*.436,z+h*.711,.075*h,.108*h,.06*h,JADE)
            if not openair and j<N:
                X+=w*.46/N
                m.box(X,y+s*d*.394,z+.419*h,w*.70/N,.035*d,.47*h,WOOD)
                if detail:
                    m.box(X,y+s*d*.414,z+.485*h,w*.58/N,.015*d,.265*h,(.185,.197,.162))
                    for v in [-.21,0,.21]:
                        m.box(X+v*w/N,y+s*d*.428,z+.485*h,.012*w/N,.023*d,.272*h,BRASS)
    roof(m,x,y,z+h*.889,w*1.20,d*1.34,h*.598,tile,detail)

def hexpavilion(m,x,y,z,r):
    """Six-sided roof floating above six posts; paired ribs climbing to a pearl."""
    m.cyl(x,y,z+.12*r,r*1.04,.24*r,STONE,6)
    m.cyl(x,y,z+.235*r,r*1.11,.055*r,GOLD,6)
    def pt(i,q,h):
        return (x+r*q*cos(i*pi/3),y+r*q*sin(i*pi/3),z+h*r)
    for i in range(6):
        m.beam(pt(i,.796,.23),pt(i,.796,1.37),.044*r,CARMINE)
        m.beam(pt(i,.796,1.17),pt(i,.796,1.29),.063*r,BRASS)
        m.beam(pt(i,.805,1.29),pt(i+1,.805,1.29),.066*r,WOOD)
        m.beam(pt(i,.80,1.368),pt(i+1,.80,1.368),.06*r,JADE)
        m.beam(pt(i,.83,1.10),pt(i,1.05,1.42),.028*r,GOLD)
        m.beam(pt(i,.8,.274),pt(i,.8,.358),.07*r,STONE)
        if i not in [2,5]:
            for h in [.34,.58]:
                m.beam(pt(i,.8,h),pt(i+1,.8,h),.022*r,WOOD)
            for k in range(1,7):
                d=k/7
                a=pt(i,.8,.48);b=pt(i+1,.8,.48)
                m.cyl(a[0]*(1-d)+b[0]*d,a[1]*(1-d)+b[1]*d,a[2],.011*r,.22*r,CARMINE,5)
        def shell(t,u):
            q=(1-t)*1.267
            H=1.4+.743*t**2+.224*abs(u*2-1)**3*(1-t)**3
            a=pt(i,q,H);b=pt(i+1,q,H)
            return tuple(k*(1-u)+l*u for k,l in zip(a,b))
        for j in range(12):
            u,v=j/12,(j+1)/12
            for k in range(6):
                t,T=k/6,(k+1)/6
                m.quad(shell(t,u),shell(t,v),shell(T,v),shell(T,u),tone(TILE,1.21 if j%2 else 1.05))
                if j==0: m.beam(shell(t,u),shell(T,u),.027*r,GOLD,6)
            m.beam(shell(0,u),shell(0,v),.022*r,BRASS,5)
        m.beam(shell(0,0),pt(i,1.344,1.79),.018*r,GOLD,6)
    m.cyl(x,y,z+2.16*r,.14*r,.17*r,BRASS,10,.072*r)
    m.ell(x,y,z+2.284*r,.084*r,.084*r,.1*r,GOLD)
    m.cyl(x,y,z+2.427*r,.041*r,.19*r,GOLD,8,.004*r)

def study(m):
    r=Random(1745)
    B,C,E,L=m.box,m.cyl,m.ell,m.beam
    # Cypress thresholds, flooring and distant roof beams.
    B(0,-.62,-.107,11.4,11.23,.167,WOOD)
    for j in range(-14,11):
        B(.0,j*.46,-.028,10.7,.453,.056,tone(WARM,r.uniform(.66,1.02)))
    for x in (-4.45,4.45):
        B(x,.35,2.264,.16,9.5,4.54,WOOD)
    B(0,.14,4.37,10,10,.18,tone(WARM,.7))
    for y in (-4.28,-3.20,-1.83,-.52,.8,2.12,3.45,4.77):
        B(0,y,4.098,9.43,.232,.31,WOOD)
        B(0,y,3.991,9.46,.272,.057,BRASS)
        B(0,y,3.873,9.45,.206,.154,JADE)
        for j in range(-9,10):
            B(j*.475,y-.111,3.876,.158,.012,.082,BRASS)
    # Woven rug with doubled border and alternating silk insets.
    for i,(w,h,co) in enumerate([(5.43,4.15,(.173,.101,.088)),(5.39,4.11,BRASS),
            (5.31,4.03,(.228,.32,.277)),(4.92,3.65,BRASS),(4.86,3.59,(.473,.125,.075))]):
        B(0,.73,.007+.002*i,w,h,.005,co)
    for j in range(-11,12):
        for k in [-1,1]:
            B(j*.218,.73+k*1.908,.013,.091,.091,.003,PAPER,pi*.25)
    for j in range(-8,9):
        for k in [-1,1]:
            B(k*2.559,.73+j*.21,.013,.088,.088,.003,PAPER,pi*.25)
    # Latticed double doors; square-on-square muntins framing open center.
    def grille(x,y,w,height,bottom,paper=True):
        z=bottom+height/2
        if paper: B(x,y+.025,z,w,.047,height,tone(PAPER,.78))
        for s in [-1,1]:
            B(x+s*w/2,y-.046,z,.063,.14,height+.073,WOOD)
            B(x,y-.043,z+s*height/2,w+.07,.14,.063,WOOD)
            B(x+s*(w/2-.049),y-.116,z,.013,.015,height-.082,BRASS)
        cols=max(1,round(w/.39));rows=max(1,round(height/.395))
        a,b=w/cols,height/rows
        for i in range(cols+1):
            B(x-w/2+a*i,y-.026,z,.032,.044,height,WOOD)
        for j in range(rows+1):
            B(x,y-.029,bottom+j*b,w,.045,.032,WOOD)
        for i in range(cols):
            for j in range(rows):
                X=x-w/2+a*(i+.5);Z=bottom+b*(j+.5)
                for k in [-1,1]:
                    p=[(X+k*a*.46,y-.034,Z),(X,y-.034,Z+k*b*.46),(X-k*a*.46,y-.034,Z)]
                    L(p[0],p[1],.0143,WARM,4);L(p[1],p[2],.0143,WARM,4)
                if (i+j)%2==0:B(X,y-.056,Z,.048,.031,.048,GOLD,pi*.25)
    for s in [-1,1]:
        for X in [1.48,2.91,4.22]:
            for y in [-3.81,4.28]:
                x=s*X
                C(x,y,1.972,.122,3.93,CARMINE,16)
                for z,r0,d,c in [(.113,.166,.226,STONE),(.227,.144,.045,BRASS),(3.51,.15,.105,BRASS),(3.627,.2,.16,JADE)]:
                    C(x,y,z,r0,d,c)
        for x in (s*2.2,s*3.56):
            grille(x,-3.74,1.28,2.49,.91)
            B(x,-3.74,.46,1.35,.12,.915,WOOD)
            B(x,-3.81,.46,1.125,.025,.736,BRASS)
            B(x,-3.826,.46,1.074,.023,.701,WARM)
        B(s*3.086,4.565,1.988,3.68,.16,4.01,WOOD)
        grille(s*2.087,4.34,1.10,2.539,.864)
        grille(s*3.48,4.34,1.135,2.539,.864)
    grille(0,-3.69,2.94,.526,3.25,False)
    B(0,-3.7,.063,3.18,.28,.108,WOOD)
    # Continuous moon window with turned mouldings. Glance through it at a second pavilion.
    Y0=4.456; Z0=2.15; R=1.296
    for s in [-1,1]:
        B(0,Y0,Z0+s*1.769,2.794,.148,.972,WOOD)
    for i in range(84):
        a,b=2*pi*i/84,2*pi*(i+1)/84
        def win(theta,radius,dy=0):
            return (radius*cos(theta),Y0+dy,Z0+radius*sin(theta))
        def outer(theta):
            return win(theta,R/max(abs(cos(theta)),abs(sin(theta))))
        m.quad(win(a,R),outer(a),outer(b),win(b,R),WOOD)
        for ra,h,co,d in [(1.29,.0654,CARMINE,-.147),(1.23,.02,GOLD,-.165),(1.395,.034,BRASS,-.113)]:
            L(win(a,ra,d),win(b,ra,d),h,co,8)
        if i%3==0:E(*win(a,1.29,-.212),.024,.013,.024,GOLD,6)
    m.pool(.5,18,-.363,39,25)
    hexpavilion(m,.8,17.7,-.36,2.32)
    for j in range(21):
        a=(j-10)*.226
        E(13*sin(a),9+13*cos(a),-.47,3.74,2.86,.83,(.294,.343,.166),10)
        m.plant(13*sin(a),9+13*cos(a),.20,r.uniform(1,3),r.uniform(4,9),j+61)
    for s in [-1,1]:
        for j in range(4):
            E(s*4.49,5.7+j*2,-.45,2.209,2.28,.644,(.35,.369,.194),10)
            m.plant(s*(3+r.random()),5.7+j*2,.025,r.uniform(1.1,2),r.uniform(2.8,5),j+s*35)
        for j in range(9):
            x=s*(1.565+j*.65)
            B(x,6.3,.186,.109,.12,1.03,CARMINE)
            B(x,6.32,.625,.66,.114,.149,BRASS)
    # Stepped inkstone bookcases with concertina volumes and silk labels.
    for s in [-1,1]:
        bx=s*3.137
        B(bx,2.761,1.676,1.841,.151,3.216,DARK)
        for j in range(7):
            z=.263+j*.493
            B(bx,2.531,z,1.913,.623,.071,WARM)
            B(bx,2.206,z,1.89,.028,.021,BRASS)
            if j==6: break
            for k in [-1,1]:
                X=bx+k*.448
                top=z+.032
                for k2 in range(r.choice([3,4,5])):
                    w=r.uniform(.465,.666); xx=X+r.uniform(-.047,.045); h=r.uniform(.046,.081)
                    cloth=r.choice([( .115,.196,.27),(.163,.27,.23),(.35,.14,.088),(.55,.361,.145)])
                    B(xx,2.493,top+h/2,w,.43,h,cloth)
                    B(xx,2.27,top+h/2,w*.889,.025,h*.59,tone(PAPER,.89))
                    B(xx+w*.206,2.254,top+h/2,.11,.012,h*.76,BRASS)
                    top+=h+.009
        for k in [-1,0,1]:
            B(bx+k*.92,2.514,1.746,.067,.684,3.22,WOOD)
            B(bx+k*.92,2.159,1.746,.015,.033,3.17,BRASS)
        B(bx,2.514,3.303,2.053,.669,.095,WOOD)
        # Suspended carved silk lanterns and tassels.
        x=s*1.91
        L((x,.97,3.92),(x,.97,3.065),.016,BRASS)
        E(x,.97,2.797,.251,.251,.372,(.973,.438,.168),18)
        for k in [-1,1]:
            C(x,.97,2.797+k*.328,.136,.097,BRASS)
            C(x,.97,2.797+k*.373,.101,.034,WOOD)
        for j in range(10):
            a=j*pi*.2
            for i in range(6):
                def rib(k):
                    t=(k-3)*.347
                    return (x+.255*cos(a)*cos(t),.97+.255*sin(a)*cos(t),2.797+.372*sin(t))
                L(rib(i),rib(i+1),.0099,BRASS,4)
        C(x,.97,2.324,.024,.211,CARMINE,6,.011)
    # Table and seat.
    B(0,.61,.903,3.35,1.568,.143,WOOD)
    B(0,.61,.966,3.39,1.61,.026,BRASS)
    B(0,.61,.989,3.445,1.648,.034,WARM)
    B(0,.61,1.006,3.221,1.44,.006,(.361,.167,.099))
    B(0,.61,1.01,3.065,1.342,.005,(.42,.218,.128))
    for s in [-1,1]:
        for t in [-1,1]:
            x,y=s*1.41,.61+t*.614
            B(x,y,.464,.165,.155,.887,WOOD)
            B(x,y,.132,.2,.19,.09,BRASS)
            B(x*.912,y,.75,.367,.129,.22,WARM)
            B(x*.923,y,.75,.207,.141,.076,BRASS)
            B(s*.376,2.207+t*.306,.349,.084,.087,.648,WOOD)
        B(0,.61+s*.635,.812,2.97,.13,.158,WARM)
        B(0,.61+s*.635,.816,3.022,.149,.023,BRASS)
        C(.403*s,2.443,.909,.039,1.671,WOOD)
        B(.416*s,2.15,.886,.072,.782,.075,WOOD)
    B(0,2.155,.695,.984,.845,.132,WOOD)
    B(0,2.155,.78,.917,.79,.05,(.774,.437,.153))
    B(0,2.475,1.21,.452,.055,.84,WARM)
    E(0,2.441,1.36,.153,.026,.176,BRASS)
    B(0,2.44,1.704,1.07,.116,.11,WOOD)
    # Silk handscroll, twin jade roller ends, hand drawn blue-green mountain bands.
    B(0,.493,1.022,1.533,.826,.017,(.525,.386,.192))
    B(0,.493,1.034,1.294,.734,.013,PAPER)
    for s in [-1,1]:
        L((s*.729,.052,1.067),(s*.729,.936,1.067),.055,(.815,.662,.371),14)
        for t in [-1,1]:
            L((s*.729,.49+t*.437,1.067),(s*.729,.49+t*.49,1.067),.033,JADE)
            L((s*.729,.49+t*.473,1.067),(s*.729,.49+t*.488,1.067),.038,GOLD)
    for k,co in enumerate([(.711,.693,.508),(.484,.539,.433),(.302,.387,.353)]):
        def edge(u):
            return .511-.055*k+.19*sin(4.7*u+.69*k)**4+.055*cos(14*u+k)+.034*sin(39*u)
        for i in range(100):
            x=-.614+.0122*i;q=x+.0122
            z=1.0414+.00056*k
            m.quad((x,.26,z),(q,.26,z),(q,edge(q),z),(x,edge(x),z),tone(co,r.uniform(.95,1.035)))
    for i in range(20):
        x=r.uniform(-.49,.51)
        B(x,r.uniform(.195,.251),1.043,.128*r.random(),.002,.0005,tone(JADE,1.24))
    for x,y in [(-.553,.785),(-.49,.74),(.55,.751)]:
        B(x,y,1.042,.039,.049,.001,CARMINE)
        B(x,y,1.043,.031,.037,.001,PAPER)
        B(x,y,1.044,.018,.025,.001,CARMINE)
    # Brush pot, bamboo brush handles, porcelain and malachite inkstone.
    C(.919,.857,1.166,.110,.304,(.208,.452,.39),24,.121)
    for z in [1.031,1.261,1.304]: C(.919,.857,z,.121,.021,BRASS,24)
    C(.919,.857,1.322,.104,.011,DARK,24)
    for j in range(9):
        a=j*2.4;t=r.uniform(.087,.192)
        x=.919+t*cos(a);y=.857+t*sin(a);z=r.uniform(1.511,1.765)
        L((.919+.036*cos(a),.857+.036*sin(a),1.236),(x,y,z),.0145,r.choice([BRASS,WARM,INK]))
        E(x,y,z,.016,.016,.024,INK,8)
        L((x,y,z),(x+.016*cos(a),y+.016*sin(a),z+.055),.005,BRASS,5)
    E(1.049,.309,1.044,.215,.145,.047,(.153,.202,.179),20)
    E(1.125,.31,1.079,.1,.073,.012,INK,14)
    L((.646,.268,1.065),(.928,.73,1.141),.011,BRASS)
    L((.646,.268,1.065),(.602,.19,1.047),.0143,INK)
    # Celadon vase and branch of plum blossom.
    x=-1.167;y=1.036
    for z,a,b,h,col in [(1.038,.082,.098,.04,JADE),(1.136,.097,.152,.163,JADE),(1.269,.15,.061,.109,JADE),(1.357,.061,.059,.068,JADE),(1.416,.059,.092,.053,JADE),(1.448,.093,.092,.016,GOLD)]:
        C(x,y,z,a,h,col,21,b)
    for j in range(4):
        a=j*2.46; p=(x,y,1.443)
        for k in range(5):
            q=(p[0]+.062*cos(a)+r.uniform(-.025,.025),p[1]+.066*sin(a),p[2]+r.uniform(.034,.135))
            L(p,q,.0119-.00148*k,WOOD,5)
            if k>0:
                t=(p[0]+.105*cos(a+1.138),p[1]+.058*sin(a+1.138),p[2]+.057)
                L(p,t,.0048,WOOD,4)
                for ang in range(5):
                    E(t[0]+.016*cos(ang*1.26),t[1],t[2]+.016*sin(ang*1.26),.015,.009,.015,(1,.666,.56),6)
                E(*t,.013,.011,.013,GOLD,6)
            p=q
    for j in range(3):
        x=-1.128-.034*j
        B(x,.385,1.06+j*.082,.536,.35,.079,(.135,.213,.302),j*.054)
        B(x,.382,1.06+j*.082,.504,.367,.053,PAPER,j*.054)
        B(x,.386,1.099+j*.082,.538,.365,.009,(.135,.213,.302),j*.054)
    B(-1.07,.435,1.272,.089,.221,.008,PAPER,.108)
    B(-.853,.578,1.066,.104,.107,.106,BRASS)
    E(-.853,.58,1.144,.049,.061,.038,JADE)

def lake(m):
    """Compressed garden vista. The three islands echo Pengdao Yaotai."""
    r=Random(1786)
    b,c,e,l=m.box,m.cyl,m.ell,m.beam
    m.pool(0,0,0,284,264)
    # Shoreline at the edge of the inner lake, then meadow, ridge and misty
    # hills. Move the terrain itself, not a painterly backdrop or a skybox.
    def bank(a):
        return 1+.102*cos(5*a+.4)-.079*sin(7*a)+.035*cos(12*a)+.033*cos(16*a+1)+.024*sin(23*a-.6)
    def shore(a,q=1):
        return (89*bank(a)*q*cos(a),73*bank(a)*q*sin(a))
    n=214
    rings=[]
    for j,(d,H,amp) in enumerate([(-3,-1.23,0),(0,.31,.265),(3,.96,.25),(6,1.21,.08),
                                   (12,1.27,.14),(21,1.75,.7),(29,1.61,.91),(38,.2,2),
                                   (42,-.54,1.5),(51,2.4,2.35),(64,3.3,2.4),(87,7,6),
                                   (107,4,3),(146,9,7),(178,22,14),(232,11,8),(279,48,32),
                                   (355,23,9),(432,76,51),(579,18,7)]):
        pts=[]
        for i in range(n):
            a=2*pi*i/n
            x,y=shore(a)
            Z=H+amp*(.499*sin(a*7+j*3.6)+.52*cos(a*11+1.27*j)+.32*sin(a*21-2*j)+(.38 if j<11 else .084)*r.uniform(-1,1))
            pts.append((x+d*cos(a),y+d*sin(a),Z))
        rings.append(pts)
        if j:
            for i in range(n):
                co=(.446,.457,.316) if j==1 else ((.546,.506,.323) if j==3 else
                   ((.28,.382,.204) if j<=7 else ((.183,.331,.201) if j<=12 else (.167,.258,.228))))
                m.quad(rings[j-1][i-1],pts[i-1],pts[i],rings[j-1][i],
                       tone(co,.99+.067*cos(i*.55)+r.uniform(-.061,.072)))
    def isle(x,y,w,d,z,N,offset):
        rings=[]
        for rad,h in [(1.15,-.5),(1,.46*z),(.91,.935*z),(.875,z)]:
            pts=[]
            for i in range(N):
                a=i*2*pi/N
                k=rad*(1+.062*cos(5*a+offset)+.034*sin(9*a)+.035*cos(14*a))
                pts.append((x+w*k*cos(a),y+d*k*sin(a),h))
            rings.append(pts)
            if len(rings)>1:
                for i in range(N):
                    m.quad(rings[-2][i-1],rings[-2][i],pts[i],pts[i-1],
                           tone((.372,.423,.219) if rad<.93 else (.426,.384,.287),r.uniform(.83,1.04)))
        for i in range(N):
            a=i*2*pi/N
            m.tri((x,y,z),pts[i-1],pts[i],(.407,.452,.243))
            u,v,_=rings[1][i]
            e(u,v,.412,r.uniform(.35,.99),r.uniform(.35,1.05),r.uniform(.43,.92),
              tone((.479,.461,.378),r.uniform(.65,1.1)),6)
            if i%2 and r.random()<.63:
                e(.94*u+.06*x,.94*v+.06*y,1.08,r.uniform(.37,1.01),.72,.59,
                  tone((.262,.365,.154),r.uniform(.86,1.15)),6)
    isle(.1,-.46,17.4,12.56,1.42,79,1.52)
    isle(24.0,-14.52,5.67,4.78,1.20,47,0.5)
    isle(-24.41,12.84,8.26,6.57,1.24,51,3.6)
    # Curved timber bridges with raised central spans, bronze caps and skirts.
    def bridge(nodes):
        for (x,y,z),(u,v,w) in zip(nodes,nodes[1:]):
            a=atan2(v-y,u-x);dx,dy=-sin(a),cos(a)
            for s in [-1,1]:
                x1=x+dx*s*.78;y1=y+dy*s*.78
                x2=u+dx*s*.78;y2=v+dy*s*.78
                for h,rad,col in [(0,.098,WOOD),(.32,.031,CARMINE),(.81,.042,BRASS)]:
                    l((x1,y1,z+h),(x2,y2,w+h),rad,col,5)
            k=max(2,round(hypot(v-y,u-x)*.77))
            for j in range(k+1):
                p=j/k
                for s in [-1,1]:
                    au=x+(u-x)*p+.78*s*dx;av=y+(v-y)*p+.78*s*dy;ah=z+(w-z)*p
                    c(au,av,ah+.427,.053,.92,CARMINE,5)
                    c(au,av,ah+.904,.064,.092,BRASS,5)
                    if j==0 or j==k:c(au,av,.5*ah-.218,.082,ah+.45,WOOD,5)
            k=max(2,round(hypot(v-y,u-x)*4))
            for j in range(k):
                p=(j+.5)/k
                b(x+(u-x)*p,y+(v-y)*p,z+(w-z)*p-.012,hypot(v-y,u-x)/k+.01,1.58,.13,tone(WARM,.89+.13*(j%2)),a)
    bridge([(12.1,-6.36,1.52),(17.34,-6.36,1.93),(17.34,-11.44,2.04),
            (20.87,-11.44,1.44),(22.02,-13.18,1.25)])
    bridge([(-13.16,4.28,1.52),(-18.5,4.28,1.99),(-18.5,9.52,1.77),(-21.85,9.52,1.30)])
    # Eastern hexagonal pavilion and courtyard on the northwestern islet.
    hexpavilion(m,24,-14.52,1.21,2.665)
    for x,y,z,q in [(20.965,-15.85,1.16,4.3),(25.59,-12.01,1,4.96),(27.56,-14.01,1,3.43),
                     (-28.73,11.28,1.24,4.1),(-29.61,14.73,1.13,6.7),(-19.18,12.44,1.09,4.91),
                     (-22,16.29,1.13,5.8),(-24.73,16.44,1.09,5.5)]:
        m.plant(x,y,z,q*.33,q,r.randrange(9912))
    b(-24,12.68,1.34,9.23,6.22,.25,STONE)
    hall(m,-24,14.11,1.48,6.905,3.19,2.95,SLATE,1)
    for s in [-1,1]:
        b(-24+s*4.04,12.28,1.973,.166,5.3,1.6,PAPER)
        b(-24+s*4.04,12.28,2.802,.406,5.521,.188,SLATE)
    # Raised forecourt of the main island; two storeys and flanking galleries.
    b(0,-.67,1.526,21.2,13.46,.286,(.642,.602,.475))
    b(0,-1.32,1.764,13.55,7.27,.369,STONE)
    for j in range(4):
        b(.02,-5.43-.34*j,1.62-.077*j,5.33,.62,.54,STONE)
    hall(m,0,-.47,1.928,13.3,6.72,3.82,JADE,2)
    hall(m,0,.17,6.39,9.49,5.03,3.68,(.659,.44,.147),2)
    for s in [-1,1]:
        hall(m,s*9.92,-1.445,1.62,5.5,4.36,3.43,TILE,1)
        hall(m,s*7.83,4.58,1.61,6.3,2.2,2.16,SLATE,1,True)
        hall(m,s*7.78,-5.99,1.61,6.12,1.95,2.07,SLATE,1,True)
        for j in range(12):
            x=s*(2.88+j*.686)
            c(x,-7.29,2.022,.072,.847,STONE,5)
            if j<11:
                b(x+.343*s,-7.29,2.32,.739,.102,.114,STONE)
                b(x+.343*s,-7.29,1.91,.732,.087,.084,STONE)
    hall(m,0,5.81,1.44,9.64,4.45,3.15,(.24,.326,.276),1)
    for i in range(43):
        a=i*2*pi/43
        if (sin(a)<-.5 and abs(cos(a))<.56) or abs(sin(a)+.42)<.12:continue
        x=14.39*cos(a);y=9.66*sin(a)-.52
        h=r.uniform(2.51,6.36)
        m.plant(x,y,1.27,h*r.uniform(.21,.39),h,r.randint(0,34562))
    # A low stepped water landing aligned with the central run of stairs.
    for j in range(11):
        b(0,-7.664-.421*j,1.444,4.127,.406,.045,tone(STONE,.89+j%2*.039))
    for j in range(8):
        b(0,-12.331-.312*j,.65-.07*j,5.186,.33,1.56-.14*j,STONE)
    for s in [-1,1]:
        for j in range(10):
            y=-7.51-j*.747; z=1.61-max(0,j-6)*.194
            c(s*2.312,y,z,.081,.85,STONE,6)
            e(s*2.312,y,z+.464,.109,.103,.117,STONE,6)
            if j<9:
                l((s*2.312,y,z+.247),(s*2.312,y-.747,z+.247-(.194 if j>=6 else 0)),.048,STONE,5)
            if j<6:
                for k in [-1,1]:
                    e(s*(4.03+.69*k+.31*cos(j)),y+.11*k,1.559,.768,.585,.356+.148*sin(2.11*j),(.289,.362,.143),7)
        for j in (0,1):
            x=3.182*s
            y=-7.944-j*2.64
            c(x,y,1.671,.118,.514,STONE,6)
            c(x,y,1.893,.26,.141,BRASS,6,.211)
            c(x,y,2.088,.136,.314,(.987,.633,.282),6)
            c(x,y,2.323,.303,.178,JADE,6,.055)
            e(x,y,2.475,.069,.071,.094,GOLD,7)
    # The lake is broad; a few roofed barges and reeds set the scale.
    def barge(x,y,ang,s):
        def box(X,Y,Z,W,D,H,co):
            b(x+s*(X*cos(ang)-Y*sin(ang)),y+s*(X*sin(ang)+Y*cos(ang)),s*Z,s*W,s*D,s*H,co,ang)
        box(0,0,.19,5.6,1.36,.52,WOOD)
        box(0,0,.478,5.91,1.50,.08,BRASS)
        for k in [-1,1]:
            box(2.94*k,0,.393,.66,1.04,.42,WOOD)
            box(3.34*k,0,.512,.447,.721,.369,CARMINE)
            box(3.59*k,0,.68,.29,.45,.226,BRASS)
            for X in [-1.49,0,1.49]: box(X,.588*k,1.118,.064,.07,1.285,CARMINE)
            box(0,k*.329,1.772,3.62,.771,.139,TILE)
            box(0,k*.632,1.709,3.91,.304,.108,BRASS)
        box(0,0,1.88,3.94,.184,.19,WOOD)
    for x,y,rot,s in [(8,-26,.04,.76),(32,-35,1.15,.49),(-30,-10,-.79,.78),
                       (14,28,.87,.94),(41,3,.09,.54),(-25,26,1.31,.61)]:
        barge(x,y,rot,s)
    # Garden districts around the water. Skip the ground-level woodland in
    # courtyard footprints. Low-detail groves preserve the aerial silhouette.
    built=[]
    for i,a in enumerate([-.28,.285,.69,.965,1.13,1.46,1.97,2.37,2.71,3.041,3.67,4.63,5.67]):
        x,y=shore(a,1.124); tile=r.choice([SLATE,JADE,SLATE,TILE])
        w=r.uniform(8,14.5); d=w*r.uniform(.38,.54);h=r.uniform(3.12,5.95)
        b(x,y,1.014,w*1.412,d*1.88,1.058,STONE)
        hall(m,x,y,1.54,w,d,h,tile,0)
        built.append((x,y,w*.72,d*.96))
        if i in (0,3,5,7,10):
            for s in [-1,1]:
                xx,yy=x+w*.937*s,y+r.uniform(3,7)
                b(xx,yy,1.09,w*.859,d*1.46,1.336,STONE)
                hall(m,xx,yy,1.75,w*.69,d*.882,h*.71,tile,0)
                built.append((xx,yy,w*.49,d*.83))
        if i in (2,6,9):
            hall(m,x,y,1.56+h*1.143,w*.671,d*.813,h*.769,JADE,0)
    for i in range(1450):
        a=r.uniform(0,2*pi)
        q=r.uniform(1.015,1.401) if i<1065 else r.uniform(1.66,2.37)
        x,y=shore(a,q)
        if any(abs(x-X)<W and abs(y-Y)<D for X,Y,W,D in built):continue
        h=r.uniform(2.78,7.61)
        if q>1.66:h*=1.77
        R=h*r.uniform(.246,.547)
        co=r.choice([(.182,.324,.19),(.231,.37,.205),(.352,.398,.154),
                     (.157,.253,.152),(.325,.375,.152),(.148,.305,.216)])
        if i%19==0: co=r.choice([(.55,.307,.09),(.701,.473,.191),(.491,.198,.092)])
        if i%9==0 and q<1.19:
            m.plant(x,y,.38,R,h,i)
        else:
            # Single rough muted tuft; occasional part of its trunk shows.
            e(x,y,.932+h*.461,R,R*.871,h*.422,co,5)
            if i%7==0 and q<1.159:c(x,y,1.551,.174,2.994,WOOD,4)
