# Ручные правки краёв кусков по огибающей 20 мс (после cut.py + mergesmall.py + edgefix.py): (ролик, in/out, старое src ±0.05, новое, причина)
import json
FIX = [('s04_dynamo', 'out', 5282.4, 5282.44, '«если что,» — провал −62 дБ на 5282.44'),
       ('s02_decision', 'out', 2998.16, 2997.42, '«запросов.» кончается в провале −58 дБ на 2997.42, дальше «Кстати, очень прикольно»'),
       ('s02_decision', 'out', 2994.08, 2994.06, '«модель,» — провал −53 дБ, дальше «которая, как Jeff» (вырезано)'),
       ('s12_vesa', 'out', 4850.36, 4850.28, '«инфы» — провал −52 дБ на 4850.28, дальше «короче»'),
       ('s06_subagenty', 'out', 6490.84, 6490.4, 'хук «…выполни 30 параллельно.» — конец в провале −40 дБ, дальше «И он тебя» (Whisper растянул)')]
for sid, k, old, new, why in FIX:
    f = sid + '.edl.json'; D = json.load(open(f)); E = D['edl']
    for e in E:
        key = 'src_in' if k == 'in' else 'src_out'
        if abs(e[key] - old) < 0.05: e[key] = new; print(sid, k, old, '→', new, why)
    r = 0
    for e in E: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    D['total'] = round(r, 2); json.dump(D, open(f, 'w'), indent=1)
