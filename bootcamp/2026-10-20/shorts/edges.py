# Ручные правки краёв кусков по огибающей 40 мс (после cut.py + fixedl.py): (ролик, старое src_in/out ±0.05, новое, причина)
import json
FIX = [('s11_mcp', 'in', 4658.36, 4658.56, 'хвост «то есть» перед хуком «вы можете…» (−24 дБ на 4658.44)')]
for sid, k, old, new, why in FIX:
    f = sid + '.edl.json'; D = json.load(open(f)); E = D['edl']
    for e in E:
        key = 'src_in' if k == 'in' else 'src_out'
        if abs(e[key] - old) < 0.05: e[key] = new; print(sid, k, old, '→', new, why)
    r = 0
    for e in E: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    D['total'] = round(r, 2); json.dump(D, open(f, 'w'), indent=1)
