# Края кусков, попавшие на речь (> −40 дБ), — в ближайший провал < −45 дБ в пределах 0,5 с наружу (in — раньше, out — позже), не залезая на соседний кусок того же исходника.
import sys,json; sys.path.insert(0,'/home/claude/work/b1210s/shorts')
from env import db
import numpy as np
q=lambda x: round(round(x/0.02)*0.02,2)
for sid in sys.argv[1:]:
    f=sid+'.edl.json'; D=json.load(open(f)); E=D['edl']; ch=[]
    for k,e in enumerate(E):
        if db(e['src_in']+0.01,0.02)>-40:
            c=[t for t in np.arange(e['src_in'],e['src_in']-0.5,-0.01) if db(t,0.02)<-45]
            pv=max([x['src_out'] for x in E if x['src_out']<=e['src_in']+0.01 and x is not e]+[-1])
            if c and c[0]>pv+0.02: ch.append(('in',e['src_in'],q(c[0]))); e['src_in']=q(c[0])
        if db(e['src_out']-0.01,0.02)>-40:
            c=[t for t in np.arange(e['src_out'],e['src_out']+0.5,0.01) if db(t,0.02)<-45]
            nx=min([x['src_in'] for x in E if x['src_in']>=e['src_out']-0.01 and x is not e]+[1e9])
            if c and c[0]<nx-0.02: ch.append(('out',e['src_out'],q(c[0]))); e['src_out']=q(c[0])
    r=0
    for e in E: e['rec']=round(r,2); r+=e['src_out']-e['src_in']
    D['total']=round(r,2); json.dump(D,open(f,'w'),indent=1); print(sid,D['total'],ch)
