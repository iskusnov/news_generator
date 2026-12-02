# Субтитры и база спек шортсов урока 13 (01.12, «Карьерный трек»): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1201/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_grejdy': 'Сколько лет опыта теперь <b>у джуниора</b>?',
 's02_rynok_rf': 'Рынок IT в России: <b>падение закончилось</b>?',
 's03_ssha': 'ИИ заменяет джунов — <b>почему рынок растёт</b>?',
 's04_otkliki_dzhun': 'Сколько откликов нужно <b>джуну</b>?',
 's05_deficit': 'Где сейчас <b>не хватает разработчиков</b>?',
 's06_krugozor': 'Можно ли сейчас быть <b>«только бэкенд»</b>?',
 's07_kontekst': 'Больше спецификаций или <b>меньше контекста</b>?',
 's08_parallel': 'Как исследовать 10 сайтов <b>за 10 минут</b>?',
 's09_produkt': 'Зачем разработчику <b>думать о продукте</b>?',
 's10_sobes': 'Можно ли списывать с ИИ <b>на собеседовании</b>?',
 's11_tysyacha': 'Почему ваше резюме <b>никто не открыл</b>?',
 's12_puzyr': 'Когда лопнет <b>пузырь ИИ</b>?'}
REP = [['IE', 'ИИ'], ['ChargePT', 'ChatGPT'], ['ивишкой', 'ИИшкой'], ['ИДЕшке.', 'IDE.'], ['ивлс,', 'evals,'], ['медлом', 'мидлом'],
       ['синер,', 'сеньор,'], ['Синер', 'Сеньор'], ['синер', 'сеньор'], ['САПа', 'SAP'], ['бэкэнд-разработчики,', 'бэкенд-разработчики,'],
       ['Забеседуем', 'Собеседуем'], ['backend,', 'бэкенд,'], ['frontend', 'фронтенд'], ['backend', 'бэкенд'], ['HeadHunter.', 'HeadHunter.']]
INS = {'s03_ssha': [('востребованность', 1375.6, 'востребованность', 1.1)]}
WHO = {'s12_puzyr': [(3060.0, 3070.2, 'Евгений Шарыпов', 'участник')]}
SEQ = {'s05_deficit': [('устаревший немножко сведение,', 'устаревшие немножко сведения,'), ('Данные не проверенные,', 'Данные непроверенные,')],
       's06_krugozor': [('Вы же из главы', 'Вы же из головы'), ('Ну, конечно, считается СИЕ, как еще.', '')],
       's07_kontekst': [('поговорим. знаем.', 'знаем.'), ('надо, можно больше', 'надо как можно больше'), ('получаем Ну,', 'получаем, ну,')],
       's10_sobes': [('пользоваться и технологией', 'пользоваться ИИ-технологией'), ('но вот у нас', 'Но вот у нас'), ('IDE. и,', 'IDE. И,')],
       's12_puzyr': [('ИИ А чем-то', 'ИИ чем-то'), ('сфокусируется. в течение', 'в течение'), ('в 28-29 будет', 'в… 28-м, 29-м будет'), ('однозначно.', 'Однозначно.')],
       's09_produkt': [('кодит пусть даже с ИИшкой и не думает о пользователях это', 'кодит, пусть даже с ИИшкой, и не думает о пользователях, это'),
                       ('большой минус ему вот поэтому', 'большой минус ему. Поэтому'), ('минус ему', 'минус ему.'), ('думали. пользователях,', 'думали о пользователях,'), ('пользователях у вас всех опыт большой вот но тем не менее да сейчас', 'пользователях, у вас всех опыт большой. Но тем не менее, сейчас'),
                       ('общаться с заказчиками понимать потребность предлагать продуктовые решения там делать прототипы в конце концов обсуждать требования и так далее', 'общаться с заказчиками, понимать потребность, предлагать продуктовые решения, делать прототипы, обсуждать требования и так далее.'),
                       ('с заказчиками. значит,', 'с заказчиками,')],
       's11_tysyacha': [('общаться максимально с', 'общаться максимально с')],
       's03_ssha': [('когда падение', 'Когда падение')],
       's02_rynok_rf': [('с начала 2014', 'С начала 2014'), ('примерно на 50%,', 'примерно на 50%.'), ('вот синяя кривая', 'Вот синяя кривая'), ('рынок в целом', 'Рынок в целом'), ('снижались. впервые', 'снижались. Впервые')],
       's08_parallel': [('было проведено. сделано', 'было сделано.')],
       's02_rynok_rf_': [],
       's01_grejdy': [('такое разделение, что Junior', 'такое разделение: Junior'), ('до двух лет, Middle', 'до двух лет. Middle')]}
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
        sp_ = p['idx'][:1] if n_ < h else p['idx'][1:]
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
    s.update(dir='Разработка', tag='Карьера', lector='Даниил Пилипенко', org='SymbioWay')
    # подпись в окне камеры: на кусках студента — его имя (время ролика)
    nm = []
    for a, b, who, org in WHO.get(sid, []):
        for e in E:
            if a <= e['src_in'] < b: nm.append({'s': e['rec'], 'e': round(e['rec'] + e['src_out'] - e['src_in'], 2), 't': who, 'org': org})
    if nm: s['names'] = nm
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd'], 'scr', sum(1 for e in E if e.get('scr'))); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
