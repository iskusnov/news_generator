# Субтитры и база спек шортсов урока 11 (19.11, легаси-проект Mastodon ч. 2, Михаил Овчинников): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1119s/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_skills': 'Нужно ли таскать <b>скиллы</b> между проектами?',
 's02_spec': 'Что не так со <b>спекой от AI</b>?',
 's03_antipatterns': 'Какие <b>антипаттерны</b> у AI-спек?',
 's04_worktree': 'Как запустить <b>агентов параллельно</b>?',
 's05_goal': 'Как не дать агенту <b>бросить задачу</b>?',
 's06_loadtest': 'Как доказать, что <b>оптимизация работает</b>?',
 's07_reviewers': 'Откуда берутся <b>ревьюеры</b>?',
 's08_conveyor': 'Как устроить <b>отдел из агентов</b>?',
 's09_flash': 'Сильная модель или <b>много Flash</b>?',
 's10_heavy': 'Когда нужна <b>тяжёлая модель</b>?',
 's11_tests': 'Запускать ли тесты <b>на каждый чих</b>?',
 's12_codestyle': 'Какой код <b>легко читать</b>?'}
REP = []
INS = {}
SEQ = {
 's01_skills': [('с такой точек зрения.', 'с такой точки зрения.'), ('работы с списком', 'работы со списком')],
 's02_spec': [('правильные я', 'правильные. Я'), ('чтобы содержалась спецификация избыточная лишняя', 'чтобы в спецификации содержались избыточные, лишние'), ('реализации часто агенты Если', 'реализации. Часто агенты… Если'), ('деталей. и избавлена,', 'деталей избавлена,')],
 's03_antipatterns': [('быть. такая', 'быть. Такая'), ('вот, Тогда', 'вот, тогда')],
 's04_worktree': [('своевременные', 'временные'), ('поревьюить. и', 'поревьюить, и')],
 's05_goal': [('Скилл Go', 'Скилл Goal'), ('скилл Go', 'скилл Goal'), ('что гол', 'что цель'), ('на попытке агентам', 'при попытке агента'), ('нужно ее вычислить. продолжать', 'нужно продолжать'), ('графана дашборд,', 'Grafana-дашборд,'), ('в докере,', 'в Docker,'), ('цель действительно достигнут.', 'цель действительно достигнута.')],
 's06_loadtest': [('многоуточный', 'нагрузочный'), ('польские пути,', 'пользовательские пути,'), ('32... гигабайта', '32 гигабайта')],
 's07_reviewers': [('С каждым вот неудачной', 'С каждой вот неудачной'), ('из-за такой', 'из такой'), ('с каждым вот неудачной', 'с каждой вот неудачной')],
 's08_conveyor': [('конвейер. в котором', 'конвейер, в котором'), ('стратегическими... Такими вопросами', 'стратегическими вопросами')],
 's09_flash': [('много... моделей', 'много параллельно моделей'), ('флеш-модель', 'Flash-модель'), ('флеш-моделей', 'Flash-моделей'), ('фокусами, И', 'фокусами. И'), ('примитые', 'принятие'), ('ревью все равно', 'ревью всё равно')],
 's10_heavy': [('ревьюм.', 'ревью.'), ('дотравлю флеш-модель.', 'отправлю Flash-модель.'), ('этот пост,', 'этот хост,'), ('так или это.', 'так или так.')],
 's11_tests': [('изменениям? покрыты', 'изменениям? Покрыты'), ('сценарии покрыты ли', 'сценарии? Покрыты ли'), ('сценарии которые', 'сценарии, которые'), ('локально. запускал', 'локально. Запускал'), ('сай-системе,', 'CI-системе,'), ('Сделаю тогда... можно', 'Тогда можно'), ('раз тест и', 'раз тесты и')],
 's12_codestyle': [('Вот, style требует', 'Code style требует'), ('методы. условия, да, то есть чтобы', 'методы. Условия, то есть if, чтобы'), ('наборы с 12', 'наборы из 12'), ('дизъюкций. а также', 'дизъюнкций, а также'), ('вложенных и файлсов.', 'вложенных if’ов.')],
}
FIXT = {}
C = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': 1.8, 'tail': 1.8, 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(C, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '/home/claude/work/b1119s/words.json'], check=True, capture_output=True)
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
    s.update(dir='Разработка', tag='Легаси', lector='Михаил Овчинников', org='Staff-инженер, Google')
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd']); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
