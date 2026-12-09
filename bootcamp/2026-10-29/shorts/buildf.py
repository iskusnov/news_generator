# Субтитры и база спек шортсов урока 5 (29.10, «Управление контекстом», Николай Барышников): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1029s/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_kontekst': 'Почему агент выдаёт <b>плохой результат</b>?',
 's02_komnata': 'Как на самом деле <b>представить агента</b>?',
 's03_pamyat': 'Нужна ли агенту <b>долгосрочная память</b>?',
 's05_tsikl': 'Что такое агент <b>технически</b>?',
 's06_privet': 'Почему «привет» съедает <b>2% контекста</b>?',
 's07_tupaya': 'Когда модель <b>начинает тупить</b>?',
 's08_kaps': 'Почему КАПС в промпте <b>до сих пор работает</b>?',
 's09_angl': 'На каком языке <b>общаться с моделью</b>?',
 's10_200strok': 'Как сделать, чтобы агент <b>не читал файл целиком</b>?',
 's11_musorka': 'Где держать <b>все скиллы и MCP</b>?',
 's12_health': 'С чего начать <b>новый проект с агентом</b>?',
 's13_doobuchenie': 'Есть ли смысл <b>дообучать модель</b>?'}
REP = [['MCP-шек,', 'MCP,'], ['MCP-шки,', 'MCP,'], ['ЛМК,', 'LLM,'], ['LN', 'LLM'], ['Лэмки.', 'LLM-ки.'], ['кодекс', 'Codex'],
       ['Cloud', 'Claude'], ['харднесса,', 'harness’а,'], ['хелс.', 'health.'], ['хелс', 'health'], ['хелс,', 'health,'], ['бэкэм', 'бэкенд'], ['МСП,', 'MCP,'],
       ['капсулу', 'капсом'], ['эксепшн,', 'exception,'], ['эксепшн', 'exception'], ['эксепшном', 'exception’ом'], ['1', 'один']]
INS = {}
SEQ = {
 's01_kontekst': [('контекст инжиниринга, это', 'контекст-инжиниринг — это'), ('контекст инжиниринга больше', 'контекст-инжиниринга больше')],
 's05_tsikl': [('Это цикл, который Ответ от агента Он в', 'это цикл, который ответ от агента в'), ('обратно И добавляет контекст Но', 'обратно и добавляет контекст. Но')],
 's06_privet': [('на старте,', 'на старте.'), ('я тоже начинаю', 'Я тоже начинаю')],
 's07_tupaya': [('из 40 процентной зоны то', 'из 40-процентной зоны, то'), ('контекста это ваша умная зона', 'контекста — это ваша умная зона.'), ('40 процентов', '40%')],
 's08_kaps': [('по-дурацки,', 'По-дурацки,')],
 's09_angl': [('Так вот, Вектор', 'Так вот, вектор'), ('общайся со мной на русском размышляя выполняя задачу на английском Нету', '«Общайся со мной на русском, размышляя, выполняя задачу на английском». Нету'),
              ('и здесь тоже очень простая вещь на самом деле просто надо надо сказать модельки о том что общайся со мной на русском размышляя выполняя задачу на английском',
               'И здесь тоже очень простая вещь, на самом деле: просто надо сказать модельке: «Общайся со мной на русском, размышляя, выполняя задачу на английском».')],
 's11_musorka': [('а где-нибудь. в', 'а где-нибудь, в')],
 's13_doobuchenie': [('пар э-э-э... запросов,', 'пар запросов,'), ('инструкциям.', 'инструкцией.')],
}
FIXT = {}
C = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': 1.8, 'tail': 1.8, 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(C, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '/home/claude/work/b1029/words.json'], check=True, capture_output=True)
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
    s.update(dir='Разработка', tag='Контекст', lector='Николай Барышников', org='ex-Yandex Cloud')
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd']); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
