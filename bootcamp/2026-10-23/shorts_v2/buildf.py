# Субтитры и база спек шортсов урока 23.10 («Устройство LLM и практики качества»): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1023/shorts2'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_pravila': 'Почему агент <b>забывает правила</b>?',
 's02_tokeny': 'Качество от ИИ: <b>можно ли сэкономить токены</b>?',
 's03_speka': 'Нужна ли спека <b>скрипту на 100 строк</b>?',
 's04_cuj': 'Каждый шаг верный — <b>почему сломался прод</b>?',
 's05_readme': 'Что агенту <b>не видно из кода</b>?',
 's06_slon': 'Слон и золотая рыбка: <b>кто ревьюит код</b>?',
 's07_adr': 'Агент зовёт <b>переехать на Redis</b>. Что делать?',
 's08_exception': 'Зачем ревьюер, <b>который смотрит только ошибки</b>?',
 's09_flash': 'Нужна ли агентам <b>самая дорогая модель</b>?',
 's10_grounding': 'Как поймать агента <b>на выдумке</b>?',
 's11_temperatura': 'Нужно ли разработчику <b>трогать температуру</b>?',
 's12_intellekt': 'Откуда у агента <b>столько интеллекта</b>?'}
REP = [['ЛЛМ', 'LLM'], ['LM,', 'LLM,'], ['E-модель,', 'LLM-модель,'], ['ризоминга,', 'reasoning,'], ['ризоминга', 'reasoning'], ['ризминга.', 'reasoning.'], ['резинга.', 'reasoning.'],
       ['ICD', 'CI'], ['байос.', 'bias.'], ['пиар,', 'PR,'], ['Redmi', 'README'], ['«Ридми».', 'README.'], ['readme', 'README'], ['слейф-репликация,', 'слейв-репликация,'],
       ['мастер-слейф-репликация,', 'мастер-слейв-репликация,'], ['чаетитесь,', 'чатитесь,'], ['флеш-модели', 'flash-модели'], ['выпустить.', 'выпасть.'], ['врапать,', 'врапать,'],
       ['эксепшн.', 'exception.'], ['эксепшн', 'exception'], ['adr.md', 'adr.md'], ['MD-файл,', 'MD-файл,'], ['обычка,', 'кавычка,']]
INS = {}
WHO = {}
SEQ = {
 's02_tokeny': [('моделей Поэтому', 'моделей. Поэтому')],
 's04_cuj': [('отдельности, полностью', 'отдельности… полностью'), ('случае? в', 'случае? В')],
 's06_slon': [('контекстом. у', 'контекстом. У'), ('контекста, Elephant', 'контекста. Elephant')],
 's07_adr': [('Redis, Например,', 'Redis. Например,'), ('проекта, Соответственно,', 'проекта. Соответственно,')],
 's08_exception': [('коде, И', 'коде. И'), ('PR, И', 'PR. И'), ('в моем коде,', 'в моем коде.')],
 's09_flash': [('flash-модели По', 'flash-модели. По')],
 's10_grounding': [('документацию', 'документацию.')]}
C = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': 1.8, 'tail': 1.8, 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(C, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '../words.json'], check=True, capture_output=True)
for sid, p in PL.items():
    D = json.load(open(sid + '.edl.json')); E = D['edl']; s = json.load(open(sid + '.spec.json')); h = p['hook']; ws = []
    h = sum(1 for e in E if e.get('tag') == 'hook')  # хук по факту edl (cut.py мог разбить фразу)
    # студент без камеры — в окне камеры экран (флаг scr в edl для vertical_render.py)
    for e in E:
        e.pop('scr', None)
        for (a, b), fl in zip(p['segs'], p['flags']):
            if 'scr' in fl and a - 0.2 <= e['src_in'] < b: e['scr'] = 1
    json.dump(D, open(sid + '.edl.json', 'w'), indent=1)
    for n_, e in enumerate(E):
        sp_ = p['idx'][:p['hook']] if n_ < h else p['idx'][p['hook']:]
        ks = max(([k for k in range(i, j + 1) if e['src_in'] - 0.1 <= W[k]['start'] < e['src_out'] - 0.05] for i, j in sp_), key=len)
        for k in ks: ws.append({'t': W[k]['word'], 's': round(e['rec'] + max(0, W[k]['start'] - e['src_in']), 2), 'e': round(e['rec'] + min(W[k]['end'], e['src_out']) - e['src_in'], 2)})
    rep = dict(map(tuple, REP))
    for w in ws: w['t'] = rep.get(w['t'], w['t'])
    for a, b in SEQ.get(sid, []):  # правки фраз распознавания (несколько слов → текст из чистовика); время — первого слова
        a = a.split(); i = 0
        while i <= len(ws) - len(a):
            if [w['t'] for w in ws[i:i + len(a)]] == a:
                bb = b.split() if b else []
                new = [dict(ws[i + min(k, len(a) - 1)], t=t) for k, t in enumerate(bb)]
                ws[i:i + len(a)] = new; i += max(1, len(new))
            else: i += 1
    for after, src_t, word, nxt in INS.get(sid, []):  # слово, пропущенное Whisper (сверено по субтитрам Zoom): вставка по времени исходника
        e0 = next(e for e in E if e['src_in'] <= src_t < e['src_out']); rt = round(e0['rec'] + src_t - e0['src_in'], 2)
        k = next(i for i, w in enumerate(ws) if w['t'] == after) + 1
        ws[k - 1]['t'] += ','; ws.insert(k, {'t': word, 's': rt, 'e': rt + 0.9})
        if nxt: ws[k + 1]['s'] = round(rt + nxt, 2)
    ws[0]['t'] = ws[0]['t'][:1].upper() + ws[0]['t'][1:]
    ch, cur = [], []
    for w in ws:
        if cur and (len(cur) >= 3 or w['s'] - cur[-1]['e'] > 0.4 or re.search(r'[.?!,]$', cur[-1]['t']) or sum(len(x['t']) for x in cur) + len(w['t']) > 16): ch.append(cur); cur = []
        cur.append(w)
    if cur: ch.append(cur)
    dur, endDur = s['dur'], s['endDur']; s['chunks'] = []
    for n, c in enumerate(ch):
        en = min(ch[n + 1][0]['s'] if n + 1 < len(ch) else dur, c[-1]['e'] + 0.5)
        if c[0]['s'] < dur - endDur: s['chunks'].append({'s': c[0]['s'], 'e': round(min(en, dur - endDur), 2), 'words': [{'t': x['t'], 's': x['s']} for x in c]})
    s.update(dir='Разработка', tag='Качество', lector='Михаил Овчинников', org='Staff-инженер, Google')
    # подпись в окне камеры: на кусках студента — его имя (время ролика)
    nm = []
    for a, b, who, org in WHO.get(sid, []):
        for e in E:
            if a <= e['src_in'] < b: nm.append({'s': e['rec'], 'e': round(e['rec'] + e['src_out'] - e['src_in'], 2), 't': who, 'org': org})
    if nm: s['names'] = nm
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd'], 'scr', sum(1 for e in E if e.get('scr'))); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
