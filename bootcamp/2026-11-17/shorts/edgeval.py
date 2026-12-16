# края кусков: минимум огибающей (20 мс) в ±0,08 с от края; > −38 дБ — край на речи, нужен ручной разбор
import json,sys; sys.path.insert(0,'.')
from env import prof
ids=sys.argv[1:] or [p['id'] for p in json.load(open('planf.json'))]
for sid in ids:
    for k,e in enumerate(json.load(open(sid+'.edl.json'))['edl']):
        for key,lo,hi in (('src_in',-0.08,0.03),('src_out',-0.03,0.08)):
            t=e[key]; p=prof(t,lo,hi,0.01); m=min(p,key=lambda x:x[1])
            if m[1]>-38: print(sid,k,key,t,'min',round(m[1]),'@',m[0], ' wide:',min(prof(t,-0.3,0.3,0.01),key=lambda x:x[1]))
