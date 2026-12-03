# Проверка вырезанных пауз внутри кусков: если в вырезанном промежутке есть речь (огибающая > −36 дБ дольше 80 мс) — печатаем
import sys,json; sys.path.insert(0,'/home/claude/work/b1023/shorts2')
from env import db
import numpy as np
P={p['id']:p for p in json.load(open('planf.json'))}
for sid in P:
    E=json.load(open(sid+'.edl.json'))['edl']
    for a,b in zip(E,E[1:]):
        g0,g1=a['src_out'],b['src_in']
        if not (0<g1-g0<3): continue
        ts=np.arange(g0+0.02,g1-0.02,0.02); v=[db(t,0.04) for t in ts]
        loud=sum(1 for x in v if x>-36)*0.02
        if loud>0.08: print(sid, round(g0,2), round(g1,2), 'loud', round(loud,2), 'max', round(max(v),1))
