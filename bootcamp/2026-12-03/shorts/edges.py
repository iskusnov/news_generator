# Ручные правки краёв кусков по огибающей 40 мс (после cut.py + fixedl.py): (ролик, in/out, старое src ±0.05, новое, причина)
import json
FIX = [('s04_kod', 'out', 2886.72, 2885.64, 'Whisper склеил «человек. То есть, если» — провал −60 дБ на 2885.6'),
       ('s12_antimetriki', 'out', 4519.0, 4518.48, '«процесса.» кончается в провале 4518.3–4518.55, дальше «Ну и отсутствие»'),
       ('s03_otec', 'in', 3895.48, 3895.26, 'начало «Президент» — в провале −64 дБ (иначе срезан первый звук)'),
       ('s05_akos', 'in', 3155.52, 3155.24, 'начало «И самое» — в провале −66 дБ'),
       ('s07_graf', 'in', 1604.44, 1604.12, 'протяжное «я…» начинается на 1604.16 — край в тишине перед ним')]
for sid, k, old, new, why in FIX:
    f = sid + '.edl.json'; D = json.load(open(f)); E = D['edl']
    for e in E:
        key = 'src_in' if k == 'in' else 'src_out'
        if abs(e[key] - old) < 0.05: e[key] = new; print(sid, k, old, '→', new, why)
    r = 0
    for e in E: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    D['total'] = round(r, 2); json.dump(D, open(f, 'w'), indent=1)
