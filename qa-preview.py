import sys,subprocess as s,numpy as np,hashlib
p=sys.argv[1]
b=s.check_output(['ffmpeg','-hide_banner','-loglevel','error','-i',p,'-map','0:v:0','-vf','scale=64:36:flags=area,format=gray','-vsync','0','-f','rawvideo','pipe:1'])
a=np.frombuffer(b,dtype=np.uint8).reshape((-1,36,64))
assert len(a)==2220
means=a.mean(axis=(1,2));dark=np.where(means<10)[0].tolist()
assert all(i<24 or i==1248 or i>2195 for i in dark),dark
errs=np.abs(a[1:].astype('int16')-a[:-1]).mean(axis=(1,2))
for a0,a1 in [(28,766),(772,1244),(1252,1652),(1660,2188)]:
 print(a0,a1,'mean min/max',round(min(means[a0:a1]),2),round(max(means[a0:a1]),2),'adjacent mean / max',round(errs[a0:a1].mean(),3),round(errs[a0:a1].max(),3))
 assert errs[a0:a1].max()<30
print('Complete frame decode; only expected title fades and the dip into the study.')
