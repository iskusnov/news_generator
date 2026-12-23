import re
from tc import *
P='/mnt/project-files/sc-nation/uroki-masterskoy/urok-01-2026-12-22/'
s=open(P+'lekciya-urok-01.md').read()
import os
if not os.path.exists('../lekciya-zoom-tc.md'): open('../lekciya-zoom-tc.md','w').write(s)
s=open('../lekciya-zoom-tc.md').read()
SH=json.load(open('../sh.json'));H={1:2,2:3,3:4,4:5,5:6,6:7,7:8,8:9,9:10}
def head(mm):
    n=int(mm[1]);return f"{mm[0].split('`')[0]}`{f(SH[str(100+H[n])])}`"
s=re.sub(r'## (\d)\. [^\n`]*`\[[^\]]*\]`',head,s)
s=re.sub(r'`\[02:36\]`',f"`{f(SH['111'])}`",s)
bad=[]
def one(mm):
    h,mi=map(int,mm[1].split(':'));v=m(h*3600+mi*60+30)
    if v is None: bad.append(mm[1]);return ''
    return f"`{f(v)}`"
s=re.sub(r'`\[01:05–01:16\]`','`[01:05]`',s)
s=re.sub(r'`\[(\d\d:\d\d)\]`',one,s)
s=s.replace('Таймкоды `[ЧЧ:ММ]` — по полной записи встречи в Zoom.','Таймкоды `ММ:СС` — по видео урока.')
s=s.replace('Приложение Grok Bot и подписка Grok.','Приложение Grok Bot и подписка Premium (так на слайде Саши).')
open(P+'lekciya-urok-01.md','w').write(s);print(bad)
