# Ручные правки краёв кусков по огибающей 20 мс (после cut.py + mergesmall.py + edgefix.py): (ролик, in/out, старое src ±0.05, новое, причина)
import json
FIX = [('s05_code','out',3443.76,3444.24,'хвост «ещё»'),('s08_meta','in',4500.04,4499.64,'«И» перед «перефразируем»'),
       ('s12_collective','in',7050.56,7050.46,'провал'),('s09_recruiter','in',5135.60,5136.62,'«…в голову» не берём, провал −53 дБ'),
       ('s12_collective','in',7050.46,7048.32,'cut.py потерял «Сейчас началось»')]
for sid, k, old, new, why in FIX:
    f = sid + '.edl.json'; D = json.load(open(f)); E = D['edl']
    for e in E:
        key = 'src_in' if k == 'in' else 'src_out'
        if abs(e[key] - old) < 0.05: e[key] = new; print(sid, k, old, '→', new, why)
    r = 0
    for e in E: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    D['total'] = round(r, 2); json.dump(D, open(f, 'w'), indent=1)
