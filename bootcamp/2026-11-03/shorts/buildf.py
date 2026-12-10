# Субтитры и база спек шортсов урока 6 (03.11, «Разработка агентов», Николай Барышников; s11 — Михаил Овчинников): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1103s/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_rocket': 'Сложно ли <b>писать агентов</b>?',
 's02_api': 'Что такое агент <b>внутри</b>?',
 's03_markdown': 'Как дать агенту <b>память</b> проще всего?',
 's04_context': 'Помнит ли модель <b>прошлый запрос</b>?',
 's05_errors': 'Что делать, когда агент <b>получил ошибку</b>?',
 's06_stateless': 'Зачем делать агента <b>stateless</b>?',
 's07_harness': 'Что такое <b>harness</b> у агента?',
 's08_frameworks': 'Какой <b>фреймворк для агентов</b> выбрать?',
 's09_guardrails': 'Системный промпт — это <b>guardrail</b>?',
 's10_creds': 'Можно ли давать агенту <b>доступ к базе</b>?',
 's11_mike': 'Почему агенту нужны <b>чёткие правила</b>?',
 's12_json': 'Почему агентам лучше <b>общаться в JSON</b>?'}
REP = [['МСП', 'MCP'], ['МСП,', 'MCP,'], ['MCP-шек,', 'MCP,'], ['IDK,', 'ADK,'], ['Лайнграф', 'LangGraph'], ['Лайнграф,', 'LangGraph,'], ['Лайнграф.', 'LangGraph.'],
       ['стейтлесс', 'stateless'], ['стейтлесс.', 'stateless.'], ['стейтлесс,', 'stateless,'], ['Стейтлесс', 'Stateless'], ['стейтлесс-агенты.', 'stateless-агенты.'],
       ['стейтфул,', 'stateful,'], ['Стейтфул', 'Stateful'], ['hardness', 'harness'], ['персентная', 'персистентная'], ['проанктирование,', 'промптирование,'],
       ['код-код,', 'Claude Code,'], ['код-кода,', 'Claude Code,'], ['ищите', 'ищете'], ['эксепшн', 'exception']]
INS = {}
SEQ = {
 's01_rocket': [('rocket Важная', 'rocket science. Важная'), ('science. и есть', 'science. И есть')],
 's03_markdown': [('И персистентная', 'Персистентная'), ('угодно. и получать', 'угодно. И получать')],
 's04_context': [('который ты который ты прислал.', 'который ты прислал.')],
 's12_json': [('а структурированно.', 'а структурированно.')],
 's05_errors': [('вот если агента вы вызвали модельку запрос отправили там тулу свою вызвали у вас появилась какая-то ошибка там exception какой-то вывалился возьмите',
                 'вот: если агента вы вызвали, модельку, запрос отправили, тулу свою вызвали, у вас появилась какая-то ошибка, exception какой-то вывалился — возьмите'),
                ('отправьте следующем сообщении В очень большой долю', 'отправьте следующим сообщением. С очень большой долей')],
 's06_stateless': [('нет состояния, Ну,', 'нет состояния. Ну,')],
 's07_harness': [('Франсом Коллинг.', 'function calling.'), ('structure output.', 'structured output.'), ('structure output,', 'structured output,'), ('Structure Output', 'Structured Output')],
 's08_frameworks': [('оптимизаций У', 'оптимизаций. У'), ('стандарты Я', 'стандарты. Я'), ('ADK Он', 'ADK. Он'), ('простой Там', 'простой. Там'), ('код, У', 'код. У'), ('чего нет', 'чего нет.')],
 's09_guardrails': [('гардрейлы не другие.', 'гардрейлы другие.'), ('системный, И', 'системный. И')],
 's11_mike': [('Агента нету', 'У агента нету')],
 's12_json': [('structure output,', 'structured output,')],
}
FIXT = {}
C = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': 1.8, 'tail': 1.8, 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(C, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '/home/claude/work/b1103/w/words.json'], check=True, capture_output=True)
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
    s.update(dir='Разработка', tag='Агенты', lector='Николай Барышников', org='ex-Yandex Cloud')
    if sid == 's11_mike': s.update(lector='Михаил Овчинников', org='Staff-инженер, Google')
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd']); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
