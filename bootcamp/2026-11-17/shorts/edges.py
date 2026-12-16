# Ручные правки краёв кусков по огибающей 20 мс (после cut.py + mergesmall.py + edgefix.py): (ролик, in/out, старое src ±0.05, новое, причина)
import json
FIX = [('s03_details','out',806.24,806.0,'«высокоуровневого.|Мы» без паузы — провал −36 дБ'),('s03_details','in',806.24,806.0,'то же')]
for sid, k, old, new, why in FIX:
    f = sid + '.edl.json'; D = json.load(open(f)); E = D['edl']
    for e in E:
        key = 'src_in' if k == 'in' else 'src_out'
        if abs(e[key] - old) < 0.05: e[key] = new; print(sid, k, old, '→', new, why)
    r = 0
    for e in E: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    D['total'] = round(r, 2); json.dump(D, open(f, 'w'), indent=1)
