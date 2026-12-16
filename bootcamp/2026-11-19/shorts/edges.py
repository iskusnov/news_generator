# Ручные правки краёв кусков по огибающей 20 мс (после cut.py + mergesmall.py + edgefix.py): (ролик, in/out, старое src ±0.05, новое, причина)
import json
FIX = [('s05_goal','in',2207.44,2207.24,'«создана.|Я» — провал −42 дБ')]
for sid, k, old, new, why in FIX:
    f = sid + '.edl.json'; D = json.load(open(f)); E = D['edl']
    for e in E:
        key = 'src_in' if k == 'in' else 'src_out'
        if abs(e[key] - old) < 0.05: e[key] = new; print(sid, k, old, '→', new, why)
    r = 0
    for e in E: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    D['total'] = round(r, 2); json.dump(D, open(f, 'w'), indent=1)
