# Субтитры, слайды и база спек рилсов урока «AI Product Discovery» (Андрей Кузьминых): reels.py → слова только из запланированных фраз.
# В окне «камеры» — страница PDF слайда (по C.npy: секунда записи → страница), подпись — фото лектора. Концовка — отдельным слоем (noEnd).
import json, re, sys, subprocess, base64, numpy as np
sys.path.insert(0, '/home/claude/work/pdr'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 'r01_ideya': 'Сколько сегодня стоит <b>идея продукта</b>?',
 'r02_odin_prompt': 'Один большой промпт или <b>цепочка модулей</b>?',
 'r03_signal': 'С какого вопроса <b>начинать продукт</b>?',
 'r04_tysyacha': 'Откуда в Discovery <b>1000 направлений</b>?',
 'r05_segment': 'Сегмент — это <b>возраст и пол</b>?',
 'r06_bol': 'Как сформулировать <b>боль клиента</b>?',
 'r07_sim_interview': 'Можно ли заменить интервью <b>симуляцией</b>?',
 'r08_jtbd': 'Зачем клиент <b>«нанимает» продукт</b>?',
 'r09_rice': 'Может ли RICE <b>решить за вас</b>?',
 'r10_million': 'Нужен ли продукту <b>миллион долларов</b>?',
 'r11_risk': 'Где на самом деле <b>главный риск</b>?',
 'r12_zamenitel': 'Кто ваш <b>главный конкурент</b>?'}
REP = [['RISE', 'RICE'], ['RISE.', 'RICE.'], ['RISE?', 'RICE?'], ['райсом', 'RICE'], ['PayMap', 'Pain Map'], ['PayNap,', 'Pain Map,'],
       ['синаграмма', 'стенограмма'], ['job-stoby-dana,', 'jobs to be done,'], ['сгаллюционированы', 'сгаллюцинированы'], ['Kangoo,', 'Canvas,'],
       ['Умирать', 'умирать'], ['сформулирую', 'сформулируй'], ['взят', 'взяты'], ['устоять.', 'устареть.']]
SEQ = {'r01_ideya': [('pay map,', 'Pain Map,')],
       'r02_odin_prompt': [('большая раз задача', 'большая задача')],
       'r07_sim_interview': [('нет, я может', 'нет, ИИ может'), ('входные решения.', 'обходные решения.')],
       'r09_rice': [('Раз не устраняет', 'RICE не устраняет')],
       'r04_tysyacha': [('критику,', 'критику.')]}
TAIL = {'r02_odin_prompt': 1.7}  # 58,3 с речи: ролик ≤ 60 с
C = np.load('/home/claude/work/pd/C.npy'); BEST = C.argmax(1) + 1
def page(a, b):  # страница PDF большинства секунд куска; 7517+ — финальный слайд (QR закрыт, p-62q)
    ts = list(range(int(a), int(b) + 1)); ps = [62 if t >= 7517 else int(BEST[t]) for t in ts]
    p = max(set(ps), key=ps.count); return f'sl/p-{p:02d}{"q" if p == 62 else ""}.png'
PHOTO = 'data:image/jpeg;base64,' + base64.b64encode(open('/home/claude/work/pd/photo.jpg', 'rb').read()).decode()
CF = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': TAIL.get(i, 1.8), 'tail': TAIL.get(i, 1.8), 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(CF, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '../words.json'], check=True, capture_output=True)
for sid, p in PL.items():
    D = json.load(open(sid + '.edl.json')); E = D['edl']; s = json.load(open(sid + '.spec.json')); ws = []
    h = sum(1 for e in E if e.get('tag') == 'hook')  # хук по факту edl (cut.py мог разбить фразу)
    for e in E: e['img'] = page(e['src_in'], e['src_out'])
    json.dump(D, open(sid + '.edl.json', 'w'), indent=1)
    # слова: каждое запланированное слово — ровно в один кусок (ближайший по времени), Whisper ошибается с границами на 0,2–0,4 с
    groups = [(p['idx'][:1], E[:h]), (p['idx'][1:], E[h:])]
    for spans, pcs in groups:
        for i, j in spans:
            for k in range(i, j + 1):
                t = W[k]['start']
                dist = lambda e: 0 if e['src_in'] <= t < e['src_out'] else min(abs(t - e['src_in']), abs(t - e['src_out']))
                cand = [e for e in pcs if e['src_in'] - 0.45 <= t < e['src_out'] + 0.1]
                if not cand: continue
                e = min(cand, key=dist)
                ws.append({'t': W[k]['word'], 's': round(e['rec'] + min(max(0, t - e['src_in']), e['src_out'] - e['src_in'] - 0.1), 2),
                           'e': round(e['rec'] + min(W[k]['end'], e['src_out']) - e['src_in'], 2), 'k': k, 'h': pcs is E[:h] or e.get('tag') == 'hook'})
    # слова, чей кусок не попал в монтаж (кусок < 0,5 с выброшен cut.py), — предупредить
    miss = [W[k]['word'] for spans, _ in groups for i, j in spans for k in range(i, j + 1) if not any(w['k'] == k for w in ws)]
    if miss: print('!!', sid, 'нет в монтаже:', miss)
    rep = dict(map(tuple, REP))
    for w in ws: w['t'] = rep.get(w['t'], w['t'])
    for a, b in SEQ.get(sid, []):
        a = a.split(); i = 0
        while i <= len(ws) - len(a):
            if [w['t'] for w in ws[i:i + len(a)]] == a:
                bb = b.split() if b else []
                new = [dict(ws[i + min(k, len(a) - 1)], t=t) for k, t in enumerate(bb)]
                ws[i:i + len(a)] = new; i += max(1, len(new))
            else: i += 1
    ws[0]['t'] = ws[0]['t'][:1].upper() + ws[0]['t'][1:]
    for a_, b_ in zip(ws, ws[1:]):  # после точки — с заглавной (куски склеены из разных мест)
        if re.search(r'[.?!»]$', a_['t']): b_['t'] = b_['t'][:1].upper() + b_['t'][1:]
    hk = [w for w in ws if w['s'] < (E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'])]
    nxt = ws[len(hk)] if len(ws) > len(hk) else None
    if nxt: nxt['t'] = nxt['t'][:1].upper() + nxt['t'][1:]   # тело после хука — с заглавной
    ch, cur = [], []
    for w in ws:
        if cur and (len(cur) >= 3 or w['s'] - cur[-1]['e'] > 0.4 or re.search(r'[.?!,]$', cur[-1]['t']) or sum(len(x['t']) for x in cur) + len(w['t']) > 16 or (nxt is not None and w is nxt)): ch.append(cur); cur = []
        cur.append(w)
    if cur: ch.append(cur)
    dur, endDur = s['dur'], s['endDur']; s['chunks'] = []
    for n, c in enumerate(ch):
        en = min(ch[n + 1][0]['s'] if n + 1 < len(ch) else dur, c[-1]['e'] + 0.5)
        if c[0]['s'] < dur - endDur: s['chunks'].append({'s': c[0]['s'], 'e': round(min(en, dur - endDur), 2), 'words': [{'t': x['t'], 's': x['s']} for x in c]})
    s.update(dir='Продукт', dirCls='pm', tag='Discovery', lector='Андрей Кузьминых', org='Andre AI Technologies', photo=PHOTO, noEnd=True)
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd'], sorted(set(e['img'] for e in E))); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
