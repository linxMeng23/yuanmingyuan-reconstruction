"""海晏堂西面（水力钟）。摄影性复原意象，并非实测模型。
参照伊兰泰西洋楼铜版画海晏堂西面（LACMA 文章中的 Getty 馆藏图）：
https://unframed.lacma.org/2021/09/27/exploring-chinese-history-ai-weiweis-circle-animalszodiac-heads
兽像分列与报时参考故宫、遗址公园、北京市政府：
https://www.dpm.org.cn/lemmas/244051.html
https://www.yuanmingyuanpark.cn/cgll/zyjd/ccy/201101/t20110105_231507.html
https://www.beijing.gov.cn/renwen/zt/zdzb/splb/202307/t20230705_3155410.html
比例、配色、雕塑及庭院细节为视觉推演。西向立面，对画面左为北。
"""
from math import pi, cos, sin, atan2, hypot, sqrt, radians
import random

keys=[
 (32,(6.12,-10.50,2.24),(8.84,-8.35,2.28)),
 (34,(5.8,-12.55,2.48),(8.45,-8.43,2.23)),
 (36.5,(4.55,-15.7,2.95),(6.92,-7.52,2.31)),
 (39,(2.49,-19.65,3.58),(3.1,-6.95,2.88)),
 (42,(0.35,-24.3,4.6),(0.35,-5.5,3.86)),
 (45,(-0.9,-29.85,6.1),(0,-4.7,4.72)),
 (48.2,(-3.7,-34.95,8.55),(0,-4.7,5.24)),
 (52,(-8.8,-37.6,11.4),(0,-5.23,5.31))
]
ivory=(.93,.846,.683); sun=(1,.936,.806); body=(.739,.591,.433)
dark=(.429,.334,.253); shade=(.60,.48,.36); clay=(.60,.29,.157)
blue=(.10,.245,.225); glass=(.124,.185,.18); eaves=(.135,.379,.351)
inlay=(.183,.447,.414); gild=(.92,.637,.261); gilt2=(.604,.36,.133)
wood=(.338,.177,.106); bronze=(.36,.22,.133); verd=(.147,.252,.214)
bronze2=(.495,.324,.178); sw=(.09,.083,.069)
Y=-13.5; RX=10.67; RY=7.52

def tint(c,l):return tuple(min(1,x*l) for x in c)

def urn(m,x,y,z,q=1,col=ivory):
    for lo,hi,r,s,c in [(0,.12,.38,.38,col),(.12,.32,.31,.16,col),
        (.32,.63,.17,.39,col),(.63,.84,.39,.32,col),(.84,.9,.35,.34,gild),
        (.9,1.05,.32,.17,col),(1.05,1.16,.17,.3,col),(1.16,1.24,.31,.31,col)]:
        m.cyl(x,y,z+q*(lo+hi)*.5,q*r,q*(hi-lo),c,10,q*s)
    m.ell(x,y,z+1.25*q,.16*q,.16*q,.24*q,gild,7)

def window(m,x,y,z,r,h,door):
    base=wood if door else glass
    m.box(x,y-.043,z+h*.5,r*2,.097,h,base)
    for i in range(14):
        a,b=i*pi/14,(i+1)*pi/14
        m.tri((x,y-.09,z+h),(x+r*cos(a),y-.09,z+h+r*sin(a)),
              (x+r*cos(b),y-.09,z+h+r*sin(b)),base)
    m.arch(x,y-.095,z+h,r,.19,.25,ivory)
    m.arch(x,y-.176,z+h,r-.06,.065,.177,gild if door else dark)
    for s in [-1,1]:
        m.box(x+s*(r+.095),y-.107,z+h*.5,.19,.273,h,ivory)
        m.box(x+s*(r-.032),y-.156,z+h*.5,.065,.185,h,dark)
    for i in range(1,8):
        a=i*pi/8
        m.beam((x,y-.125,z+h),(x+r*cos(a),y-.125,z+h+r*sin(a)),.021,gild if door else body,5)
    for i in [-1,0,1]:
        m.box(x+i*r*.5,y-.125,z+h*.5,.041,.064,h,gild if door else body)
    for i in range(5):
        m.box(x,y-.129,z+h*i/4,2*r,.075,.043+(i==4)*.048,gild if door else body)
    if door:
        for s in [-1,1]:
            m.box(x+s*r*.5,y-.16,z+.47,.82*r,.12,.90,clay)
            m.box(x+s*r*.5,y-.239,z+.47,.64*r,.052,.71,wood)
            m.ell(x+s*.13,y-.211,z+1.32,.067,.065,.089,gild,8)
    m.box(x,y-.139,z+h+r+.052,.24,.341,.37,sun)
    m.box(x,y-.148,z-.063,r*2+.67,.423,.15,ivory)
    m.box(x,y-.077,z-.193,r*2+.47,.29,.11,shade)

def facade(m):
    # Three projecting central bays; recessed galleries and returning end pavilions.
    w=3.65
    for j,count,y,h in [(-4.5,2,.7,10.15),(-2.5,2,1.84,9.64),(0,3,0,10.35),
                        (2.5,2,1.84,9.64),(4.5,2,.7,10.15)]:
        cx=j*w; span=w*count; depth=10-y
        m.box(cx,y+depth*.5,h*.5-.06,span,depth,h+.12,body)
        for level,th,extra,c in [
            (.43,.9,.31,shade),(.88,.15,.43,ivory),(4.27,.29,.16,shade),
            (4.49,.167,.32,ivory),(4.69,.26,.16,clay),(4.89,.16,.45,ivory),
            (h-.38,.52,.18,ivory),(h-.31,.11,.23,gild),(h-.06,.18,.45,sun),
            (h+.141,.215,.61,ivory),(h+.32,.12,.44,blue),(h+.58,.43,.12,eaves)]:
            m.box(cx,y+depth*.5,level,span+extra,depth+extra,th,c)
        for i in range(count):
            x=cx+(i-.5*(count-1))*w
            window(m,x,y,1.04,.807,1.95,False)
            window(m,x,y,5.06 if abs(x)<.1 else 5.56,.988 if j==0 else .816,
                   3.21 if abs(x)<.1 else 2.58,abs(x)<.1)
            m.box(x,y-.133,h+.63,3.22,.15,.12,gild)
            for dx in [-1.21,-.61,0,.61,1.21]:
                m.box(x+dx,y-.13,h+.894,.106,.15,.56,ivory)
            m.box(x,y-.165,h+1.17,w,.243,.127,sun)
        # Engaged classical columns with carved capitals and fluted ribs.
        for i in range(count+1):
            x=cx+(i-count*.5)*w
            if i==0 or i==count:x+=.24*(1 if i==0 else -1)
            for lo,hi,rr in [(.94,4.21,.225),(4.96,h-.59,.28)]:
                cy=y-.167
                m.cyl(x,cy,(lo+hi)*.5,rr,hi-lo,ivory,12,rr*.83)
                for t in [-1,-.5,0,.5,1]:
                    m.beam((x+sin(t)*rr,cy-cos(t)*rr,lo+.29),
                           (x+.85*sin(t)*rr,cy-.85*cos(t)*rr,hi-.37),.027,sun,5)
                for z,r,t,c in [(lo+.11,.36,.22,ivory),(lo+.286,.30,.09,gild),
                                 (hi-.35,.266,.11,shade),(hi-.231,.325,.16,gild)]:
                    m.cyl(x,cy,z,r,t,c,10)
                m.box(x,cy,hi-.047,.81,.74,.173,sun)
                for s in [-1,1]:m.ell(x+.213*s,cy-.263,hi-.247,.115,.103,.115,sun,7)
            m.box(x,y-.092,h+.76,.44,.48,1.10,ivory)
            m.box(x,y-.105,h+1.32,.54,.57,.14,sun)
            urn(m,x,y-.1,h+1.397,.66 if j else .87)
        # Glazed pitched roof, gold ridge, little curled ridge ornaments.
        e=span*.5+.24; f=y+.555; top=h+(3.05 if j==0 else 2.35)
        for q in [-1,1]:
            yy=f if q==-1 else 10.28
            m.quad((cx-q*e,yy,h+.63),(cx+q*e,yy,h+.63),
                   (cx+q*(e-.82),5.63,top),(cx-q*(e-.82),5.63,top),eaves)
            m.tri((cx+q*e,f,h+.63),(cx+q*e,10.28,h+.63),(cx+q*(e-.82),5.63,top),inlay)
            m.beam((cx+q*e,f,h+.64),(cx+q*(e-.82),5.63,top),.116,gild,7)
            m.beam((cx+q*(e-.82),5.63,top),(cx+q*(e-.28),5.63,top+.36),.124,gild,7)
        m.beam((cx-e+.85,5.63,top),(cx+e-.85,5.63,top),.147,gild,8)
        for i in range(28):
            u=(i+.5)/14-1
            m.beam((cx+u*e,f,h+.64),(cx+u*(e-.82),5.63,top+.015),.042,inlay,5)
        # Stepped broken pediments and gold-framed oval medallions.
        if j in [0,-4.5,4.5]:
            r=2.89 if j==0 else 2.03
            fy=y-.41
            for i in range(20):
                a,b=[pi*(i+k)/20 for k in [0,1]]
                p,q=[(cx+r*cos(t),fy,h+.24+.77*r*sin(t)) for t in [a,b]]
                m.tri((cx,fy,h+.23),p,q,body)
                m.beam(p,q,.148,ivory,7)
                m.beam((p[0],fy-.07,p[2]-.19),(q[0],fy-.07,q[2]-.19),.059,gild,6)
            m.ell(cx,fy-.05,h+1.11,.61,.21,.70,gild,14)
            m.ell(cx,fy-.138,h+1.11,.485,.212,.572,blue,14)
            for k in range(8):
                t=k*pi*.25
                m.ell(cx+.221*cos(t),fy-.348,h+1.11+.245*sin(t),.078,.06,.092,gild,6)
            for s in [-1,1]:
                a=(cx+s*.41,fy-.145,h+.56)
                for i in range(1,17):
                    t=1.75*pi*i/16; p=.49*(1-.79*i/16)
                    b=(cx+s*(1.27-p*cos(t)),fy-.141,h+.79+p*sin(t))
                    m.beam(a,b,.067,sun,6);a=b
            urn(m,cx,fy,h+.29+.77*r,.944)

def bal(m,x,y,z):
    m.cyl(x,y,z+.39,.079,.74,ivory,7)
    m.cyl(x,y,z+.18,.14,.245,ivory,7,.085)
    m.cyl(x,y,z+.57,.091,.268,ivory,7,.129)
    m.cyl(x,y,z+.35,.108,.086,gild,7)

def terrace(m):
    m.box(0,-2.18,2.39,8.98,5.60,5.025,body)
    for z,t,c in [(.23,.44,shade),(1.11,.24,ivory),(3.88,.22,ivory),(4.61,.11,gild),(4.84,.25,sun)]:
        m.box(0,-2.18,z,9.17,5.85,t,c)
    for i in range(-10,11):
        x=i*.376
        if i%5:bal(m,x,-4.87,4.96)
        else:
            m.box(x,-4.87,5.44,.346,.38,.933,ivory)
            m.box(x,-4.87,5.94,.44,.49,.136,sun)
            if abs(i)==10:urn(m,x,-4.87,6.01,.74)
    m.box(0,-4.87,5.79,7.86,.259,.151,sun)
    for s in [-1,1]:
        def pos(a,d,z):
            return (s*(13.96+d)*sin(a),Y+(10.32+d)*cos(a),z)
        # Sweep down each side of the pool.
        for i in range(30):
            t,u=[radians(15+84*(i+k)/30) for k in (0,1)]
            z=4.965*(1-i/30);e=4.965*(1-(i+1)/30)
            c=ivory if i%2 else (.889,.806,.659)
            m.quad(pos(t,-1.57,z),pos(t,1.57,z),pos(u,1.57,z),pos(u,-1.57,z),c)
            m.quad(pos(u,-1.57,z),pos(u,1.57,z),pos(u,1.57,e),pos(u,-1.57,e),shade)
            for d in [-1.57,1.57]:
                m.quad(pos(t,d,-.1),pos(u,d,-.1),pos(u,d,z),pos(t,d,z),body)
                m.beam(pos(t,d,z+.122),pos(u,d,e+.122),.199,ivory,6)
                m.beam(pos(t,d,z+.928),pos(u,d,e+.928),.117,sun,7)
                m.beam(pos(t,d,z+.814),pos(u,d,e+.814),.068,gild,6)
                if i%6:
                    bal(m,*pos(t,d,z+.107))
                else:
                    x,y,_=pos(t,d,z)
                    m.box(x,y,z+.545,.456,.456,.995,ivory)
                    m.box(x,y,z+1.072,.556,.556,.153,sun)
                    urn(m,x,y,z+1.15,.65)
                bal(m,*pos((t+u)/2,d,(e+z)/2+.122))
        for d in [-1.57,1.57]:
            x,y,_=pos(radians(99),d,0)
            m.box(x,y,.5,.768,.768,1.08,ivory)
            m.box(x,y,1.06,.87,.87,.145,sun)
            urn(m,x,y,1.133,1.14)
    # Rocaille fan / scalloped shell hiding the front of the raised terrace.
    m.cyl(0,-5.133,.55,1.83,1.041,shade,18,1.59)
    m.cyl(0,-5.133,1.14,1.72,.205,ivory,18,1.81)
    def fan(t,u):
        r=3.32-.67*(t**2)+.12*cos(35*t)
        return sin(t)*r*u,-5.69-.66*u*u+.079*cos(35*t)*u,1.32+r*u*cos(t)
    for i in range(105):
        a,b=[1.167*(2*(i+k)/105-1) for k in (0,1)]
        for v in range(5):
            m.quad(fan(a,v/5),fan(b,v/5),fan(b,(v+1)/5),fan(a,(v+1)/5),
                   tint(ivory,.865+.135*cos(35*a)))
        m.beam(fan(a,1),fan(b,1),.076,sun,6)
    for i in range(-6,7):
        a=i*2*pi/35
        for j in range(5):
            m.beam(fan(a,j/5),fan(a,(j+1)/5),.04,sun,6)
    m.ell(0,-5.892,1.467,.544,.467,.453,sun,14)

def pool(m):
    m.pool(0,Y,.311,RX+.022,RY+.021)
    def ring(a,r,z):return ((RX+r)*sin(a),Y+(RY+r)*cos(a),z)
    rng=random.Random(138)
    for i in range(92):
        a,b=2*pi*i/92,2*pi*(i+.994)/92
        for u,v,w,t,c in [(0,0,0,.45,shade),(0,.47,.45,.45,sun),(.47,.47,.45,.347,ivory),
                          (.47,.38,.347,.298,shade),(.38,.38,.298,.15,ivory),
                          (.38,.54,.15,.15,ivory),(.54,.54,.15,-.15,shade)]:
            m.quad(ring(a,u,w),ring(b,u,w),ring(b,v,t),ring(a,v,t),tint(c,rng.uniform(.96,1.02)))
    # Central catch bowl with folded flutes and a gold fillet.
    for lo,hi,r,s,c in [(.25,.44,1.0,.97,shade),(.44,.52,.94,.89,ivory),
        (.52,.77,.733,.423,body),(.77,.86,.52,.52,gild),(.86,1.24,.48,.344,verd),
        (1.24,1.38,.43,.58,gild),(1.38,1.76,.61,1.24,bronze2),
        (1.76,1.86,1.24,1.36,gild),(1.86,1.925,1.35,1.336,bronze)]:
        m.cyl(0,Y,.5*(lo+hi),r,hi-lo,c,36,s)
    m.pool(0,Y,1.929,1.252,1.25)
    for i in range(32):
        a=2*pi*i/32
        m.beam((.48*sin(a),Y+.48*cos(a),1.33),(1.23*sin(a),Y+1.23*cos(a),1.75),.045,gilt2,5)
    for s in (-1,1):
        x=s*6.77;y=Y-6.63
        m.box(x,y,.557,1.57,1.57,1.24,body)
        m.box(x,y,1.24,1.76,1.76,.16,ivory)
        urn(m,x,y,1.32,1.77,bronze)

def zodiac(m,i):
    # Right: rat, tiger, dragon, horse, monkey, dog. Left: ox ... pig.
    a=radians(15+14*(i//2));s=1 if not i%2 else -1
    x=s*(RX+.83)*sin(a);y=Y+(RY+.83)*cos(a)
    L=hypot(x,y-Y);dx,dy=-x/L,(Y-y)/L
    rot=atan2(dy,dx)-pi*.5
    def p(u,v,z):return (x+dy*u+dx*v,y-dx*u+dy*v,z)
    def stick(a,b,r,c,r2=None,n=7):m.tube(p(*a),p(*b),r,r if r2 is None else r2,c,n)
    def dot(u,v,z,r,c,n=7):m.ell(*p(u,v,z),r,r,r,c,n)
    def o(u,v,z,w,d,h,c,n=10):
        # Oriented ellipsoid in the local coordinates of the effigy.
        def lat(t,k):return p(u+w*cos(t)*cos(k),v+d*cos(t)*sin(k),z+h*sin(t))
        for j in range(n//2):
            t,b=[pi*(.5-(j+l)/(n//2)) for l in (0,1)]
            for k in range(n):
                A=2*pi*k/n;B=A+2*pi/n
                m.quad(lat(t,A),lat(b,A),lat(b,B),lat(t,B),c)
    def slab(z,w,d,h,c):m.box(x,y,z,w,d,h,c,rot)
    slab(.103,1.57,1.58,.376,shade);slab(.335,1.46,1.44,.144,ivory)
    slab(.645,1.27,1.23,.518,body);slab(.935,1.46,1.42,.154,ivory)
    slab(1.042,1.32,1.31,.094,shade)
    # Inset on front face.
    m.box(*p(0,.619,.643),1.067,.057,.362,shade,rot)
    m.box(*p(0,.663,.643),.917,.057,.211,ivory,rot)
    for u in [-.4,-.29,.29,.4]:
        m.box(*p(u,.696,.643),.028,.012,.239,body,rot)
    for u in [-.164,0,.164]:
        stick((u-.066,.704,.644),(u,.708,.727),.014,gilt2)
        stick((u,.708,.727),(u+.066,.704,.644),.014,gilt2)
        stick((u+.066,.704,.644),(u,.708,.562),.014,gilt2)
        stick((u,.708,.562),(u-.066,.704,.644),.014,gilt2)
    # Seated stone robe and copper skull, not modern naturalistic fauna.
    robe=tint((.449,.472,.368),.875+.036*(i%5)); folds=(.30,.334,.259)
    o(0,0,1.21,.529,.451,.173,folds)
    o(0,-.044,1.65,.351,.298,.513,robe,12)
    for h in [-1,1]:
        o(h*.242,.208,1.33,.294,.307,.238,robe)
        stick((h*.262,-.014,1.876),(h*.42,.083,1.549),.147,robe,.173)
        stick((h*.409,.147,1.564),(h*.146,.315,1.58),.178,robe,.107)
        stick((h*.186,.296,1.584),(h*.134,.327,1.582),.118,folds,.119)
        o(h*.078,.329,1.576,.11,.074,.072,bronze2,8)
        stick((h*.152,.133,2.048),(h*-.076,.253,1.768),.037,folds)
        for j in range(3):
            stick((h*(.091+j*.057),.463,1.403),(h*(.128+j*.079),.464,1.214),.018,folds,n=5)
    o(0,-.024,2.031,.222,.188,.134,verd)
    stick((0,-.028,2.042),(0,.053,2.337),.173,bronze,.196,12)
    # Head stylisation; silhouettes vary in eyes, ears, nostrils, fur and horns.
    w=[.186,.253,.247,.203,.241,.218,.217,.213,.224,.172,.204,.252][i]
    snout=[.388,.365,.335,.328,.457,.344,.433,.362,.287,.386,.384,.384][i]
    coat=tint(bronze,.90+.057*(i%4))
    o(0,.061,2.338,w,.211,.239,coat,14)
    if i in [0,8]:
        for h in [-1,1]:
            o(h*w,.014,2.459 if i==0 else 2.377,.105,.067,.121,bronze2)
            o(h*w,.068,2.46 if i==0 else 2.377,.081,.028,.097,bronze)
    if i in [1,7]:
        for h in [-1,1]:
            q=(h*.16,.02,2.481)
            tips=[(h*.32,-.055,2.55),(h*.4,-.026,2.729),(h*.36,.026,2.823)] if i==1 else [
                 (h*.321,-.12,2.548),(h*.393,-.025,2.407),(h*.391,.174,2.4),(h*.286,.191,2.457)]
            for n,t in enumerate(tips):
                stick(q,t,.093-.020*n,bronze2,.014 if n==len(tips)-1 else .075-.020*n,9)
                q=t
            stick((h*.155,.006,2.378),(h*.393,.081,2.288),.083,coat,.014)
        if i==7:stick((0,.243,2.196),(0,.279,2.033),.079,bronze2,.013)
    if i in [2,3,6,10,11]:
        for h in [-1,1]:
            if i==3:
                stick((h*.094,.008,2.456),(h*.158,-.042,2.886),.087,bronze2,.043)
                o(h*.16,-.032,2.834,.058,.048,.119,bronze2)
                stick((h*.11,.08,2.521),(h*.16,.009,2.866),.034,verd,.018)
            elif i==2:
                o(h*.154,.015,2.517,.083,.066,.079,coat)
                for j in range(3):
                    stick((h*.101,.243,2.469-j*.071),(h*.227,.081,2.532-j*.092),.018,sw,.033)
            elif i in [10,11]:
                stick((h*.172,.013,2.471),(h*.251,.084,2.218 if i==10 else 2.586),.103,coat,.052)
            else:
                stick((h*.132,-.011,2.48),(h*.156,.017,2.695),.069,bronze2,.009)
                for j in range(7):
                    o(0,-.099-j*.021,2.545-.069*j,.085,.111,.127,sw,7)
    if i==4:
        for h in [-1,1]:
            stick((h*.126,.025,2.462),(h*.281,-.171,2.764),.067,bronze2,.041)
            stick((h*.281,-.171,2.764),(h*.197,-.139,2.898),.042,gilt2,.005)
            stick((h*.209,-.091,2.612),(h*.323,-.04,2.761),.042,bronze2,.006)
            stick((h*.091,.377,2.333),(h*.493,.315,2.424),.018,bronze2,.007)
            for j in range(4):
                stick((h*.201,.01,2.408-j*.065),(h*.347,-.21,2.459-j*.068),.082,verd,.012)
    if i==5:
        o(0,-.084,2.316,.263,.146,.323,verd)
        for k in range(3):o(0,.086,2.125+.069*k,.211,.143,.038,bronze2,8)
    if i==9:
        for j in range(5):o(0,.182-.073*j,2.545+.028*sin(j*.95),.05,.062,.108,clay,8)
        o(0,.23,2.157,.049,.042,.093,clay,8)
    for h in [-1,1]:
        o(h*w*.581,.228,2.403,.065,.047,.056,verd)
        dot(h*w*.588,.251,2.403,.031,gild)
        dot(h*w*.585,.278,2.404,.015,sw)
        stick((h*w*.288,.239,2.439),(h*w*.83,.192,2.495),.023,bronze2,.037)
    if i==9:
        stick((0,.215,2.338),(0,snout,2.284),.088,gilt2,.017)
    else:
        r=[.058,.144,.123,.079,.119,.104,.105,.105,.115,.066,.096,.137][i]
        stick((0,.159,2.329),(0,snout-.047,2.29),.147,coat,r,10)
        o(0,snout-.063,2.280,r*1.094,.067,.091,bronze2,10)
        for h in [-1,1]:dot(h*r*.493,snout-.009,2.309,r*.18,sw)
        if i in [0,2]:
            for h in [-1,1]:
                for j in range(3):
                    stick((h*.044,.296,2.277),(h*.335,.332,2.221+j*.053),.007,gilt2,.002,n=4)
    stick((0,snout-.042,2.262),(0,snout+.014,2.262),.046,sw,.044)
    m.jet(p(0,snout+.014,2.262),(-dx*.75,Y-dy*.75,1.935),3.82+.19*cos(a),i)

def build(m):
    facade(m);terrace(m);pool(m)
    for i in range(12):zodiac(m,i)
    rng=random.Random(828)
    m.box(0,-2,-.115,96,83,.146,(.67,.604,.48))
    # Light stone pavers with a thin inset band on the western approach.
    for j in range(16):
        for i in range(-13,14):
            m.box(i*1.83,-21.31-j*.97,-.035,1.818,.959,.066,
                  tint((.777,.702,.586),rng.uniform(.948,1.03)))
    for s in [-1,1]:
        m.box(s*17.66,-6.25,.26,.58,31,.55,blue)
        m.box(s*21,-18.08,.36,6.4,.56,.75,blue)
        m.box(s*29,-1,.53,1,47,1.11,shade)
        for i in range(8):
            m.plant(s*(19+.77*(i%2)),-15.43+2.63*i,0,rng.uniform(1.6,2.45),rng.uniform(4,8.25),381+i+42*s)
        for i in range(9):
            m.plant(s*rng.uniform(23.5,28.8),-17.78+3.625*i,0,rng.uniform(2,3.6),rng.uniform(6,13),420+i+66*s)
