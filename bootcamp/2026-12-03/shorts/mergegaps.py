# Вырезанные паузы внутри запланированного куска, где по огибающей есть речь (> −36 дБ суммарно > 0,3 с), возвращаем:
# Whisper не распознал там слова — без прослушки не режем (риск выкинуть настоящее слово). Куски склеиваются обратно.
import sys,json; sys.path.insert(0,'/home/claude/work/b1203s/shorts')
from env import db
import numpy as np
P={p['id']:p for p in json.load(open('planf.json'))}
for sid in (sys.argv[1:] or P):
    f=sid+'.edl.json'; D=json.load(open(f)); E=D['edl']; segs=P[sid]['segs']; out=[E[0]]; n=0
    for b in E[1:]:
        a=out[-1]; g0,g1=a['src_out'],b['src_in']
        same=any(s-0.15<=g0 and g1<=e+0.15 for s,e in segs) and a.get('tag')==b.get('tag')
        if same and 0<g1-g0<3:
            v=[db(t,0.04) for t in np.arange(g0+0.02,g1-0.02,0.02)]
            if sum(1 for x in v if x>-36)*0.02>0.3:
                a['src_out']=b['src_out']; n+=1; continue
        out.append(b)
    r=0
    for e in out: e['rec']=round(r,2); r+=e['src_out']-e['src_in']
    D['edl']=out; D['total']=round(r,2); json.dump(D,open(f,'w'),indent=1); print(sid,'merged',n,'total',D['total'])
