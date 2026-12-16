import json,sys; sys.path.insert(0,'.')
from env import db
from wtools import W
ids=sys.argv[1:] or [p['id'] for p in json.load(open('planf.json'))]
for sid in ids:
    E=json.load(open(sid+'.edl.json'))['edl']
    for k,e in enumerate(E):
        a,b=e['src_in'],e['src_out']
        dI=db(a+0.02,0.04); dO=db(b-0.02,0.04)
        wa=[w['word'] for w in W if a-0.6<w['start']<a+0.5]; wb=[w['word'] for w in W if b-0.7<w['end']<b+0.5]
        flag=('IN!' if dI>-38 else '')+(' OUT!' if dO>-38 else '')
        print(f"{sid} #{k} {a:.2f}-{b:.2f} rec{e['rec']:.2f} in{dI:.0f} out{dO:.0f} {flag} | {' '.join(wa)} … {' '.join(wb)}")
