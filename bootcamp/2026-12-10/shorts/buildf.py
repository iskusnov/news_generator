# Субтитры и база спек шортсов урока 17 (10.12, «Evals: контроль качества агентов», Михаил Овчинников): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1210s/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_evals': 'Что на самом деле <b>проверяют evals</b>?',
 's02_trust': 'Чему агенту <b>нельзя верить</b>?',
 's03_layers': 'Как оценить, хорошо ли <b>работает агент</b>?',
 's04_mistakes': 'Откуда берутся <b>проверки в evals</b>?',
 's05_code': 'Как сделать evals <b>для кода</b>?',
 's06_rules': 'Почему агенту нужны <b>сотни кейсов</b>?',
 's07_judge': 'Как настроить <b>LLM-судью</b>?',
 's08_meta': 'Что такое <b>метаморфические тесты</b>?',
 's09_recruiter': 'Где прячется <b>промпт-инъекция</b>?',
 's10_conseca': 'Как ограничить агента <b>заранее</b>?',
 's11_leak': 'Почему агент <b>выдаёт лишнее</b>?',
 's12_collective': 'Кто учит модели <b>программировать</b>?'}
REP = [['ИВАЛСами.', 'evals.'], ['ИВАЛСами', 'evals'], ['ВАЛС', 'evals'], ['ваусы', 'evals'], ['ЛМК', 'LLM'], ['лмк', 'LLM'], ['LM', 'LLM'], ['лнк', 'LLM'],
       ['фигопатию,', 'сикофантию,'], ['overdue.', 'override.'], ['консека', 'Conseca'], ['Консека', 'Conseca'], ['промкингекции', 'промпт-инъекции'],
       ['OpenAerianTropic', 'OpenAI и Anthropic'], ['Anthropica', 'Anthropic'], ['evals.dataset.', 'eval-датасет.'], ['пудовике', 'пункте'], ['Польстер', 'Пользователь']]
INS = {}
SEQ = {
 's01_evals': [('evals. в качестве', 'evals в качестве'), ('и валс,', 'evals'), ('прошла lm,', 'прошла LLM,'), ('И следует ее', 'И исследует её')],
 's02_trust': [('тулов. желательно,', 'тулов. Желательно,'), ('данные Тулы', 'данные тулы'), ('вернуть Поэтому', 'вернуть. Поэтому')],
 's04_mistakes': [('придумала. именно', 'придумала: именно')],
 's05_code': [('структурная. цикломатическая', 'структурная, цикломатическая'), ('evals. тренируйтесь', 'evals. Тренируйтесь')],
 's06_rules': [('проверили, Можно', 'проверили, можно'), ('себя, Или', 'себя, или')],
 's08_meta': [('будут... то', 'будут перефразированы, то'), ('в того,', 'в том,')],
 's09_recruiter': [('ограничим разделим', 'ограничим — разделим')],
 's10_conseca': [('тулы, И какие', 'тулы и какие'), ('агента. от', 'агента от'), ('каждая Представляет', 'каждая представляет')],
 's11_leak': [('центр «Подписывайтесь». в', 'центр в')],
 's12_collective': [('некоторые Сейчас', 'некоторые. Сейчас'), ('генерирует генерирует', 'генерирует')],
}
FIXT = {}
C = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': 1.8, 'tail': 1.8, 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(C, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '/home/claude/work/b1210/w/words.json'], check=True, capture_output=True)
for sid, p in PL.items():
    D = json.load(open(sid + '.edl.json')); E = D['edl']; s = json.load(open(sid + '.spec.json')); ws = []
    h = sum(1 for e in E if e.get('tag') == 'hook')  # хук по факту edl (cut.py/camfix мог разбить фразу)
    used = set()
    for n_, e in enumerate(E):
        sp_ = p['idx'][:p['hook']] if n_ < h else p['idx'][p['hook']:]
        ks = [k for i, j in sp_ for k in range(i, j + 1) if e['src_in'] - 0.25 <= W[k]['start'] < e['src_out'] - 0.05 and (n_ < h or k not in used)]
        # каждое слово — в один кусок (ближайший по времени), внутри куска — в порядке плана
        for k in ks:
            if n_ >= h: used.add(k)
            ws.append({'t': W[k]['word'], 's': round(e['rec'] + max(0, W[k]['start'] - e['src_in']), 2), 'e': round(e['rec'] + min(W[k]['end'], e['src_out']) - e['src_in'], 2)})
    rep = dict(map(tuple, REP))
    for w in ws: w['t'] = rep.get(w['t'], w['t'])
    for a, b in SEQ.get(sid, []):  # правки фраз распознавания (несколько слов → текст); время — первого слова
        a = a.split(); i = 0
        while i <= len(ws) - len(a):
            if [w['t'] for w in ws[i:i + len(a)]] == a:
                bb = b.split() if b else []
                new = [dict(ws[i + min(k, len(a) - 1)], t=t) for k, t in enumerate(bb)]
                ws[i:i + len(a)] = new; i += max(1, len(new))
            else: i += 1
    ws[0]['t'] = ws[0]['t'][:1].upper() + ws[0]['t'][1:]
    if h < len(E):  # первое слово тела после хука — с заглавной
        k0 = next(i for i, w in enumerate(ws) if w['s'] >= E[h]['rec'] - 0.01); ws[k0]['t'] = ws[k0]['t'][:1].upper() + ws[k0]['t'][1:]
    ch, cur = [], []
    for w in ws:
        if cur and (len(cur) >= 3 or w['s'] - cur[-1]['e'] > 0.4 or re.search(r'[.?!,…»—:]$', cur[-1]['t']) or sum(len(x['t']) for x in cur) + len(w['t']) > 16): ch.append(cur); cur = []
        cur.append(w)
    if cur: ch.append(cur)
    dur, endDur = s['dur'], s['endDur']; s['chunks'] = []
    for n, c in enumerate(ch):
        en = min(ch[n + 1][0]['s'] if n + 1 < len(ch) else dur, c[-1]['e'] + 0.5)
        if c[0]['s'] < dur - endDur: s['chunks'].append({'s': c[0]['s'], 'e': round(min(en, dur - endDur), 2), 'words': [{'t': x['t'], 's': x['s']} for x in c]})
    s.update(dir='Разработка', tag='Evals', lector='Михаил Овчинников', org='Staff-инженер, Google')
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd']); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
