# Камера Zoom (avo) на 1–4 с показала плитку другого участника, пока говорит лектор (Zoom переключает «активного спикера» на шум):
# такой отрезок куска выделяется (границы — в провале огибающей) и камера в нём берётся со сдвигом cam_ss на ближайшие чистые секунды
# того же куска/рядом (звук на месте; vertical_render.py, имя куска _c<сдвиг>). Время ролика не меняется. Запуск после cutall.sh.
import json, sys, numpy as np
sys.path.insert(0, '/home/claude/work/b1210s/shorts'); from env import snap
import os; B = np.load(os.environ.get('BADCAM', '/home/claude/work/b1210s/badcam.npy'))
bad = lambda t: B[int(t)] if 0 <= t < len(B) else True
q = lambda x: round(round(x / 0.04) * 0.04, 2)
def clean(a, b): return not any(bad(t) for t in range(int(a) - 1, int(b) + 2))
for f in sys.argv[1:]:
    D = json.load(open(f)); out = []
    for e in D['edl']:
        e.pop('cam_ss', None)
        a, b = e['src_in'], e['src_out']; secs = [t for t in range(int(a - 0.5), int(b + 0.5) + 1) if bad(t)]
        if not secs: out.append(e); continue
        runs = []
        for t in secs:
            if runs and t == runs[-1][1] + 1: runs[-1][1] = t
            else: runs.append([t, t])
        cuts = []
        for r0, r1 in runs:
            s0, s1 = max(a, r0 - 0.6), min(b, r1 + 1.6)
            s0 = a if s0 - a < 0.6 else q(snap(s0, -0.3, 0.0)[0]); s1 = b if b - s1 < 0.6 else q(snap(s1, 0.0, 0.3)[0])
            ln = s1 - s0
            for sh in sorted([d for d in np.arange(-12, 12.1, 0.5) if abs(d) >= ln + 0.5], key=abs):
                if clean(s0 + sh, s1 + sh): break
            else: raise SystemExit(f'{f}: нет чистой камеры для {s0}-{s1}')
            cuts.append((s0, s1, round(float(sh), 2)))
        t = a
        for s0, s1, sh in cuts:
            if s0 > t + 0.01: out.append(dict(e, src_in=t, src_out=s0))
            out.append(dict(e, src_in=s0, src_out=s1, cam_ss=sh)); t = s1
        if t < b - 0.01: out.append(dict(e, src_in=t, src_out=b))
        print(f, a, b, '→ сдвиг камеры', cuts)
    r = 0
    for e in out: e['rec'] = round(r, 2); r += e['src_out'] - e['src_in']
    assert abs(r - D['total']) < 0.02, (f, r, D['total'])
    D['edl'] = out; json.dump(D, open(f, 'w'), indent=1)
