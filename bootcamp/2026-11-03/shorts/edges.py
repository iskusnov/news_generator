# Ручные правки краёв кусков по огибающей 20 мс (после cut.py + mergesmall.py + edgefix.py): (ролик, in/out, старое src ±0.05, новое, причина)
import json
FIX = [('s06_stateless','in',8605.44,8605.02,'провал'),('s06_stateless','out',8705.68,8705.7,'провал'),
       ('s07_harness','in',7715.36,7715.34,'провал'),('s12_json','out',11069.96,11070.22,'хвост слова'),
       ('s11_mike','in',2000.16,2000.12,'провал −31 дБ'),('s11_mike','in',1966.72,1966.70,'провал −40 дБ'),
       ('s01_rocket','out',2543.24,2543.70,'хук обрезал science'),
       ('s06_stateless','in',8674.96,8675.12,'«Ты его...» не берём')]
for sid, k, old, new, why in FIX:
    f = sid + '.edl.json'; D = json.load(open(f)); E = D['edl']
    for e in E:
        key = 'src_in' if k == 'in' else 'src_out'
        if abs(e[key] - old) < 0.05: e[key] = new; print(sid, k, old, '→', new, why)
    r = 0
    for e in E: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    D['total'] = round(r, 2); json.dump(D, open(f, 'w'), indent=1)
