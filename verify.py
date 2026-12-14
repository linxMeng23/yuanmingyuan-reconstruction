#!/usr/bin/env python3
import json,subprocess,sys
from fractions import Fraction
p=sys.argv[1]
def probe(*args):
 return json.loads(subprocess.check_output(['ffprobe','-v','error',*args,'-of','json',p]))
d=probe('-show_streams','-show_format')
v=next(x for x in d['streams'] if x['codec_type']=='video')
a=next(x for x in d['streams'] if x['codec_type']=='audio')
assert (v['width'],v['height'])==(3840,2160),v
assert v['avg_frame_rate']=='24/1',v['avg_frame_rate']
assert Fraction(v['duration'])==Fraction(185,2),v['duration']
assert int(v['nb_frames'])==2220
assert a['sample_rate']=='48000' and a['channels']==2
assert int(a['duration_ts'])==4440000,(a['duration_ts'],a['duration'])
k=probe('-select_streams','v:0','-show_packets','-show_entries','packet=pts,duration')['packets']
assert len(k)==2220 and all(int(i['duration'])==1000 for i in k)
assert sorted(int(i['pts']) for i in k)==list(range(0,2220000,1000))
print('Verified: 3840×2160, 24 fps, 2220 evenly spaced frames, 92.500 s, 48kHz stereo; all packet timestamps continuous.')
