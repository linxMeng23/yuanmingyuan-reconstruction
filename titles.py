from pathlib import Path
head="""[Script Info]
Title: 万园之园｜一场时间逆行
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Noto Serif CJK SC,91,&H00F1F4ED,&H00F1F4ED,&H880F1510,&H80131812,-1,0,0,0,100,100,12,0,1,0.9,1.65,2,110,110,95,1
Style: Chapter,Noto Serif CJK SC,42,&H00F0F4EA,&H00F0F4EA,&H5F191D16,&H80171710,-1,0,0,0,100,100,5,0,1,0.8,1.6,1,103,100,95,1
Style: Caption,Noto Sans CJK SC,24,&H00CCE1E2,&H00CCE1E2,&H60302614,&H90191715,0,0,0,0,100,100,2,0,1,0.7,1.1,1,103,100,95,1
Style: Credit,Noto Sans CJK SC,20,&H00CCDCD8,&H00CCDCD8,&H6B171E15,&H80151413,0,0,0,0,100,100,1,0,1,0.9,1.25,2,100,100,90,1
Style: Label,Noto Sans CJK SC,19,&H00FFFFFF,&H00FFFFFF,&H90151818,&H80171916,0,0,0,0,100,100,4,0,1,0.7,1.2,3,90,100,95,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def ts(t):
 cent=round(t*100); return f'{cent//360000}:{cent//6000%60:02d}:{cent//100%60:02d}.{cent%100:02d}'
def write(start,end,name):
 out=[]
 def line(a,b,style,tag,v):
  if a>=end or b<=start:return
  out.append(f'Dialogue: 0,{ts(a)},{ts(b)},{style},,0,0,0,,{{{tag}}}{v}')
 def title(a,b,cn,en):
  line(a,b,'Title',r'\pos(960,868)\fad(540,650)',cn)
  line(a+.08,b,'Credit',r'\pos(960,920)\fad(630,620)',en)
 def chapter(t,n,label,desc):
  line(t,t+4.7,'Chapter',r'\pos(103,941)\fad(820,750)',label)
  line(t+.13,t+4.7,'Caption',r'\pos(105,987)\fad(820,760)',n+'  ·  '+desc)
 title(1.1,6.2,'万园之园','圆明园  /  一场时间逆行')
 chapter(8.8,'01','大水法','从遗址回到水声')
 chapter(32.55,'02','海晏堂','十二生肖水钟  ·  报时顺序为时间压缩演绎')
 chapter(52.6,'03','一室书香','陈设为意象复原')
 chapter(69.48,'04','福海','从蓬岛瑶台望向万园之园')
 line(87.4,92.5,'Chapter',r'\an2\pos(960,912)\fad(720,720)','圆明园')
 line(87.55,92.5,'Credit',r'\pos(960,961)\fad(770,720)','据馆藏图像与研究资料创作  /  程序化三维艺术复原')
 Path(name).write_text(head+'\n'.join(out)+'\n',encoding='utf8')
if __name__=='__main__':write(0,92.5,'titles.ass')
