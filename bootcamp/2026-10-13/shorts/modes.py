# Урок 13.10: одна запись Zoom 2782×1322 («активный спикер»). Режим каждой секунды — по прокси (modes.npy):
# L — лектор на весь кадр (до демонстрации, < 4815 с) → окно камеры = кроп лектора (CAMCROP);
# S — демонстрация слайдов с миниатюрой камеры лектора справа сверху → окно камеры = кроп слайда с миниатюрой (SCRCROP, флаг scr=1).
# Запуск после buildf.py (buildf сбрасывает scr).
import json, sys, numpy as np
M = np.load('/home/claude/work/b1013/modes.npy')
for f in sys.argv[1:]:
    D = json.load(open(f))
    for e in D['edl']:
        secs = M[int(e['src_in']):int(e['src_out']) + 1]
        e.pop('scr', None)
        if (secs == 'S').sum() > len(secs) / 2 or e['src_in'] >= 4815: e['scr'] = 1
        bad = [int(e['src_in']) + i for i, m in enumerate(secs) if m == 'O']
        if bad: print(f, e['src_in'], 'НЕ ЛЕКТОР?', bad)
    json.dump(D, open(f, 'w'), indent=1)
    print(f, ''.join('S' if e.get('scr') else 'L' for e in D['edl']))
