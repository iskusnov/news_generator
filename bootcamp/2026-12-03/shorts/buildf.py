# Субтитры и база спек шортсов урока 15 (03.12, «Трансформация команды: методы и практики»): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1203s/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_10k': 'Безлимитные токены сотрудникам: <b>что может пойти не так</b>?',
 's02_300': 'В один день <b>уволилось 300 программистов</b>. Что дальше?',
 's03_otec': 'Исследования или прибыль: <b>кто прав</b>?',
 's04_kod': 'Если код читает ИИ, <b>важно ли его качество</b>?',
 's05_akos': 'Почему студенты с ИИ <b>заваливают контрольные</b>?',
 's06_sdk': 'Где ИИ <b>пишет код хуже всего</b>?',
 's07_graf': 'Как подтянуть команды <b>без внешнего консультанта</b>?',
 's08_opros': 'Что мешает разработчикам <b>пользоваться ИИ</b>?',
 's09_prichiny': 'Почему команды <b>не внедряют ИИ</b>?',
 's10_deepseek': 'Один на Claude, другой на DeepSeek: <b>что не так</b>?',
 's11_strah': 'Команда боится ИИ. <b>Что делать руководителю</b>?',
 's12_antimetriki': '100% работы делает ИИ — <b>это хорошо</b>?'}
REP = [['Ишка,', 'ИИшка,'], ['Ишка', 'ИИшка'], ['яишки', 'ИИшки'], ['яишкой,', 'ИИшкой,'], ['Модели,', 'модели,'], ['Одному', 'одному'], ['Эффективно,', 'эффективно,'],
       ['Клоде', 'Claude'], ['дипсиком', 'DeepSeek-ом'], ['кодексом', 'Codex-ом'], ['буткэмпа.', 'буткемпа.'], ['использоваться', 'использовать'], ['токен', 'токены'],
       ['Хотя', 'хотя'], ['Какой-нибудь', 'какой-нибудь'], ['Что-то', 'что-то'], ['Не', 'не']]
INS = {}
WHO = {}
SEQ = {
 's01_10k': [('потрачено. главное', 'потрачено. Главное'), ('момент потому что', 'момент, потому что'), ('обожглись они', 'обожглись: они'), ('долларов вот был', 'долларов. Вот был'), ('случай когда', 'случай, когда')],
 's02_300': [('директор. это', 'директор. Это')],
 's03_otec': [('другое. было', 'другое. Было')],
 's04_kod': [('как Сейчас', 'как человек. Сейчас')],
 's05_akos': [('системы. там', 'системы. И там'), ('сделать Ну,', 'сделать. Ну,'), ('справляются хотя', 'справляются, хотя')],
 's06_sdk': [('обеспечение Вот', 'обеспечение. Вот'), ('продукты то', 'продукты, то')],
 's07_graf': [('непонятный я как то', 'непонятный… Я как-то'), ('по моему По-моему,', 'по-моему, по-моему,'), ('такой-то какой-то', 'такой? Какой-то'), ('непонятный да', 'непонятный, да?'),
              ('стрелочку. я', 'стрелочку. Я'), ('цветов надо', 'цветов. Надо'), ('компании ну', 'компании. Ну'), ('дать но', 'дать. Но'), ('да? вот', 'да? Вот'), ('команда а', 'команда, а'), ('команд это', 'команд, это'), ('компании в которой', 'компании, в которой')],
 's08_opros': [('галлюцинации, Вот,', 'галлюцинации… Вот,'), ('называл... вот', 'называл… вот'), ('блока дальше', 'блока. Дальше'), ('причины кто то', 'причины. Кто-то'), ('мешает он', 'мешает. Он'), ('декабрь да мы', 'декабрь, да, мы'), ('стало то есть', 'стало. То есть')],
 's09_prichiny': [('слабый работа', 'слабая работа')],
 's10_deepseek': [('нормально, Проблемы', 'нормально… Проблемы'), ('к коду.', 'к Claude.'), ('ваш код,', 'ваш Claude,'), ('давайте Мы', 'давайте мы')],
 's11_strah': [('вас будет', 'у вас будет'), ('получаться У', 'получаться… У'), ('пользоваться. эти', 'пользоваться. Эти'), ('получаться но', 'получаться, но'), ('проблема да у', 'проблема, да, у'),
               ('разы поэтому', 'разы. Поэтому'), ('пройтись начнет', 'пройтись. Начнет'), ('сдерживать Важно', 'сдерживать. Важно')],
 's12_antimetriki': [('процесса. мы когда', 'процесса. Мы, когда')],
}
FIXT = {'s04_kod': [('человек.', 0.15)]}  # слово, которое Whisper растянул за край куска: время = предыдущее слово + dt (первое вхождение)
C = [{'id': i, 'edl': i + '.edl.json', 'title': t, 'endline': '', 'endDur': 1.8, 'tail': 1.8, 'replace': REP} for i, t in TITLES.items() if i in PL]
json.dump(C, open('cfg.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '/home/claude/news_generator/pipeline/reels.py', 'cfg.json', '/home/claude/work/b1203/words.json'], check=True, capture_output=True)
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
    for wd, dt in FIXT.get(sid, []):
        k = next(i for i, w in enumerate(ws) if w['t'] == wd); ws[k]['s'] = round(ws[k - 1]['s'] + dt, 2); ws[k]['e'] = round(ws[k]['s'] + 0.4, 2)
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
    s.update(dir='Разработка', tag='Трансформация', lector='Даниил Пилипенко', org='SymbioWay')
    # подпись в окне камеры: на кусках студента — его имя (время ролика)
    nm = []
    for a, b, who, org in WHO.get(sid, []):
        for e in E:
            if a <= e['src_in'] < b: nm.append({'s': e['rec'], 'e': round(e['rec'] + e['src_out'] - e['src_in'], 2), 't': who, 'org': org})
    if nm: s['names'] = nm
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd'], 'scr', sum(1 for e in E if e.get('scr'))); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
