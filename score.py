import numpy as np
from scipy.io.wavfile import write
from scipy import signal as ss
F=48000;N=int(92.5*F); rng=np.random.default_rng(24)
buf=np.zeros((N,2),np.float32)
def mix(t,v,amp=1,p=0,space=True):
 i=int(F*t);n=min(len(v),N-i)
 if n<1:return
 v=v[:n]*amp;a,b=(np.sqrt(.5+.46*p),np.sqrt(.5-.46*p))
 buf[i:i+n,0]+=v*a;buf[i:i+n,1]+=v*b
 if space:
  for d,g,q in ((.082,.16,.62),(.147,.12,-.71),(.223,.078,.47),(.311,.051,-.62),(.46,.028,.71)):
   j=i+int(F*d);m=min(n,N-j)
   if m>0:
    buf[j:j+m,0]+=v[:m]*g*(.7+q*.5);buf[j:j+m,1]+=v[:m]*g*(.7-q*.5)
def note(t,k,D,A,kind,p=0):
 x=np.arange(int(F*D))/F;f=440*2**((k-69)/12)
 if kind=='qin':
  v=np.zeros_like(x)
  for j,a in enumerate((1,.43,.25,.125,.081,.043,.028,.017),1):
   v+=a*np.sin(2*np.pi*f*j*(1+.00013*j*j)*x+.13*j)*np.exp(-x*(1.0+j*.58))
  v*=np.minimum(1.,x*230)*(np.minimum(1.,(D-x)*7.0))
 elif kind=='bell':
  v=sum(a*np.sin(2*np.pi*f*j*x+.22*j)*np.exp(-x*d) for j,a,d in ((1,1,1.8),(2.01,.28,3),(2.736,.16,3.9),(4.07,.062,5.1),(5.65,.028,7)))
  v*=np.minimum(1,x*130)*np.minimum(1,(D-x)*9)
 elif kind=='flute':
  q=2*np.pi*f*x+.28*np.sin(2*np.pi*4.9*x)*np.minimum(1,x*2)
  v=(np.sin(q)+.19*np.sin(2*q+.28)+.064*np.sin(3*q))*np.minimum(1,x*5.4)*np.minimum(1,(D-x)*2.4)
  v*=(.88+.12*np.sin(2*np.pi*.77*x))
 else:
  q=2*np.pi*f*x
  v=(.59*np.sin(q)+.26*np.sin(q*1.002)+.11*np.sin(q*1.996)+.09*np.sin(q*3.008))
  v*=np.minimum(1,x*.59)**1.5*np.minimum(1,(D-x)*.55)**1.5
 mix(t,v,A,p)
def noiseband(lo,hi):
 return ss.sosfilt(ss.butter(2,(lo,hi),fs=F,btype='bandpass',output='sos'),rng.standard_normal(N)).astype(np.float32)
x=np.arange(N,dtype=np.float32)/F
def shape(a,b,c,d):
 y=np.clip((x-a)/(b-a),0,1);z=np.clip((d-x)/(d-c),0,1)
 return (y*y*(3-2*y))*(z*z*(3-2*z))
wind=noiseband(65,530);spl=noiseband(490,4100);leaf=noiseband(820,2400)
mix(0,wind*(.051+.026*np.sin(x*.49))*shape(0,2,89,92.5),p=-.59,space=False)
mix(0,leaf*.015*(shape(0,3,7,12)+shape(72,82,88,92.5)),p=.55,space=False)
w=shape(18,27,48,52)+.34*shape(69,74,87,92.5)
mix(0,(spl*.024+wind*.037)*w,p=.25,space=False)
mix(0,(noiseband(170,2600)*.016+wind*.019)*w,p=-.52,space=False)
for t,k in [(2.1,50),(4.8,57),(6.1,60),(8.6,62),(12.0,55),(13.1,60),(14.9,62),(16.6,67),(18.2,69),(20.0,72),(22.3,67),(23.0,64),(24.75,62),(27.1,69),(30.4,74),(35.1,62),(37.7,65),(40.3,69),(42.6,70),(44.1,72),(46.7,74),(50.2,67),(53.5,50),(54.8,57),(55.6,60),(57.45,62),(59.65,65),(61.1,60),(64.5,57),(65.4,60),(67.1,62),(70.3,55),(71.8,62),(73.,64),(75.1,67),(77.9,69),(79.36,72),(81.3,74),(83.9,76),(85.5,79),(88.1,74),(89.2,67)]:
 note(t,k,3.4,.103 if t<31 else .079,'qin',.24*np.sin(t))
for i in range(12):
 t=34+i*1.14;note(t,([74,76,77,81,79,84])[i%6],2.7,.056,'bell',(-1)**i*.43)
for t,ks,D,A in [(6,[38,45,50],13,.026),(15,[43,50,57,62],13,.029),(24,[41,48,57,60],9,.035),(31,[38,45,55,62],15,.029),(44,[46,53,57,62],9,.03),(52,[38,50,57],16,.024),(67,[43,50,55,62],13,.04),(76,[45,52,55,62,67],13,.051),(83,[43,50,57,62,67],9,.044)]:
 for j,k in enumerate(ks): note(t+.14*j,k,D,A,'pad',(.5-(j%3)*.5))
for t,k,d in [(18.5,74,2.7),(22.0,72,2.5),(24.2,69,3.6),(28.2,72,3.4),(48.8,74,2.3),(61.6,69,3.5),(65.7,67,2.9),(72.7,74,3.15),(76.4,76,3.),(79.2,79,3.3),(82.0,81,2.6),(84.35,79,2.1),(86.0,76,2.75),(88.1,74,3.7)]:note(t,k,d,.041,'flute',-.39)
buf*=shape(0,.8,90.2,92.5)[:,None]
buf=np.tanh(buf*2.25)*.86
write('yuanmingyuan-original-score.wav',F,(buf*32767).astype(np.int16))
