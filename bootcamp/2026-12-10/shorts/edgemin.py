# края, оставшиеся на речи (> −38 дБ), — в минимум огибающей 10 мс рядом (in: −0,15…+0,06; out: −0,06…+0,15)
import json,sys
from env import db, snap
ids=sys.argv[1:]
for sid in ids:
    f=sid+'.edl.json'; D=json.load(open(f)); E=D['edl']; ch=[]
    for e in E:
        if db(e['src_in'])>-38:
            t,d=snap(e['src_in'],-0.15,0.06); ch.append(('in',e['src_in'],t,d)); e['src_in']=round(float(t),2)
        if db(e['src_out'])>-38:
            t,d=snap(e['src_out'],-0.06,0.15); ch.append(('out',e['src_out'],t,d)); e['src_out']=round(float(t),2)
    r=0
    for e in E: e['rec']=round(r,2); r+=e['src_out']-e['src_in']
    D['total']=round(r,2); json.dump(D,open(f,'w'),indent=1)
    if ch: print(sid,[(k,a,round(float(b),2),c) for k,a,b,c in ch])
