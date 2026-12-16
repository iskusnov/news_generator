# Субтитры и база спек шортсов урока 10 (17.11, практика на Mastodon, Михаил Овчинников): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1117s/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_report': 'Какой первый <b>промпт</b> в чужом репозитории?',
 's02_deepwiki': 'Как быстро понять <b>чужой репозиторий</b>?',
 's03_details': 'Зачем отдавать <b>детали</b> агенту?',
 's04_types': 'Почему <b>тестов</b> бывает мало?',
 's05_canary': 'Как выкатывать <b>большое изменение</b>?',
 's06_specs': 'Какие <b>три спеки</b> нужны до оптимизации?',
 's07_minimal': 'Зачем просить агента <b>менять меньше</b>?',
 's08_trust': 'Когда агенту <b>нельзя верить</b> на слово?',
 's09_notclear': 'Как понять, что <b>модель не справилась</b>?',
 's10_top3': 'Почему не разбирать <b>всё сразу</b>?',
 's11_adr': 'Как агенту записывать <b>решения</b>?',
 's12_models': 'Какую <b>модель</b> дать ревьюеру?'}
REP = []
INS = {}
SEQ = {
 's01_report': [('параграфов. и', 'параграфов и'), ('своему агенту', 'своего агента'), ('депозиторием.', 'репозиторием.')],
 's02_deepwiki': [('deeppiki.com', 'deepwiki.com'), ('бэкэнда, фронтэнда', 'бэкенда, фронтенда'), ('данных. и', 'данных и'), ('использовать этим', 'пользоваться этим')],
 's03_details': [('старался не', 'Я старался не'), ('детали. наладить', 'детали. Я хочу наладить')],
 's04_types': [('бэкэнд', 'бэкенд'), ('местах, Для', 'местах. Для'), ('нагрузки, В', 'нагрузки, в')],
 's05_canary': [('возможность... Следить', 'возможность следить'), ('волнами. и', 'волнами, и')],
 's06_specs': [('пользователь ожидается', 'пользователь ожидает'), ('да, И', 'да, и'), ('далее. H-кейсов.', 'далее, edge-кейсов.')],
 's07_minimal': [('Все спейки,', 'Все спеки,'), ('просить. выбрать', 'просить выбрать'), ('вручную. с', 'вручную, с')],
 's09_notclear': [('решениям. и к', 'решениям и к'), ('вместо', 'Вместо'), ('короче,', 'Короче,'), ('сдал', 'дал'), ('пункт, Да,', 'пункт. Да,')],
 's10_top3': [('все, что он', 'Всё, что он'), ('каждой... точки,', 'каждой точки'), ('и Обзор текста', 'и обзор текстом')],
 's11_adr': [('критиковать. и', 'критиковать и'), ('точнейшие', 'уточняющие'), ('создав', 'создаёт'), ('ADR new,', 'adr-new,'), ('решения которые', 'решения, которые')],
 's12_models': [('для имплементации', 'две имплементации'), ('флеш-модели.', 'Flash-модели.'), ('review соответствие', 'ревьюит соответствие'), ('файла. две', 'файла, две')],
}
FIXT = {}
C = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': 1.8, 'tail': 1.8, 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(C, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '/home/claude/work/b1117s/words.json'], check=True, capture_output=True)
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
    s.update(dir='Разработка', tag='Mastodon', lector='Михаил Овчинников', org='Staff-инженер, Google')
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd']); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
