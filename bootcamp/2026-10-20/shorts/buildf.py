# Субтитры и база спек шортсов урока 20.10 («Продуктовая итерация через AI-аналитику»): reels.py → слова только из запланированных фраз (SHORTS.md шаг 4).
import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/work/b1020/shorts'); from wtools import W
PL = {p['id']: p for p in json.load(open('planf.json'))}
TITLES = {
 's01_16k': 'Сколько может стоить <b>агент на выходных</b>?',
 's02_izolyaciya': 'Можно ли пустить ИИ <b>в свой браузер</b>?',
 's03_zolotoe': 'Как получить от агента <b>точный ответ</b>?',
 's04_parallel': 'Как разобрать 500 визитов <b>не за часы</b>?',
 's05_tokeny': 'Что <b>не надо поручать</b> агенту?',
 's06_net_api': 'Нет API — <b>как достать данные</b>?',
 's07_skill': 'Промпт или скилл: <b>что точнее</b>?',
 's08_modeli': 'Нужна ли агентам <b>самая сильная модель</b>?',
 's09_pd': 'Как не отдать нейросети <b>персональные данные</b>?',
 's10_fon': 'У кого агенты <b>работают ночью</b>?',
 's11_mcp': 'Что умеет агент <b>с Chrome MCP</b>?',
 's12_login': 'Как дать ИИ доступ к аккаунту <b>без риска</b>?'}
REP = [['EI', 'ИИ'], ['IISHKA', 'ИИшка'], ['Иишку', 'ИИшку'], ['Иишка', 'ИИшка'], ['Иишка?', 'ИИшка?'], ['Иишка...', 'ИИшка…'], ['иишке', 'ИИшке'], ['иишки,', 'ИИшке,'],
       ['КВН', 'Qwen'], ['ДИПСИК', 'DeepSeek'], ['Квент', 'Qwen'], ['мэндпойнты,', 'эндпойнты,'], ['промот.', 'промпт.'], ['промт,', 'промпт,'], ['промта,', 'промпта,'],
       ['mcp', 'MCP'], ['отрегулирую', 'отрегулируй'], ['демант', 'on-demand'], ['e-агент', 'ИИ-агент']]
INS = {}
WHO = {}
SEQ = {
 's01_16k': [('потратили. и', 'потратили и'), ('суббота, с 7 понедельника,', 'суббота… понедельник,'), ('Поэтому он on-demand', 'Поэтому on-demand')],
 's02_izolyaciya': [('Все в', 'Всё в'), ('основному хрому.', 'основному Chrome.')],
 's03_zolotoe': [('запрос чем', 'запрос, чем'), ('точнее это вот', 'точнее. Это вот'), ('с и агентами', 'с ИИ-агентами.'), ('тем чтобы данные которые', 'тем, чтобы данные, которые'),
                 ('объему чем', 'объему. Чем'), ('агента тем', 'агента, тем')],
 's04_parallel': [('100-500 даже 100', '100–500, даже 100'), ('300-200', '300–200'), ('запускать. плеера', 'запускать плеера'), ('100-500', '100–500'), ('20-30', '20–30')],
 's05_tokeny': [('использовать и агенты,', 'использовать ИИ-агенты,'), ('Это очень важное', 'это очень важное')],
 's06_net_api': [('попросите', 'Попросите'), ('мы даем', 'Мы даём'), ('ИИшке а', 'ИИшке, а'), ('результат поскольку', 'результат, поскольку'), ('должен быть результат', 'должен быть результат.')],
 's07_skill': [('бота, агента мы', 'бота, агента, мы'), ('результаты мы не', 'результаты. Мы не'), ('вещей. поэтому', 'вещей. Поэтому'), ('пошагово Значит,', 'пошагово. Значит,'), ('ИИ-агента. описанный', 'ИИ-агента, описанный')],
 's08_modeli': [('рассказывать. в данном', 'рассказывать. В данном'), ('дешевым', 'дешёвым')],
 's09_pd': [('люди, Персональные', 'люди. Персональные'), ('осуществить, Или', 'осуществить. Или'), ('такой gateway.', 'такой Gateway.')],
 's10_fon': [('руки а', 'руки, а'), ('сорока это довольно много', 'сорока — это довольно много.'), ('жесткие мультиагентную', 'жёсткие. Мультиагентную'), ('систему это', 'систему — это'), ('ограничения', 'ограничения.')],
 's11_mcp': [('возможности но конечно', 'возможности, но, конечно,'), ('законодательства вообще', 'законодательства. Вообще'), ('приложений сайтов', 'приложений, сайтов'), ('и из LLM моделей,', 'из LLM-моделей,'), ('управлять. очень', 'управлять. Очень')],
 's12_login': [('страшно. тот', 'страшно. Тот'), ('Яндекса. с него', 'Яндекса, с него'), ('удалить,', 'удалить.')]}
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
    s.update(dir='Разработка', tag='AI-аналитика', lector='Даниил Пилипенко', org='SymbioWay')
    # подпись в окне камеры: на кусках студента — его имя (время ролика)
    nm = []
    for a, b, who, org in WHO.get(sid, []):
        for e in E:
            if a <= e['src_in'] < b: nm.append({'s': e['rec'], 'e': round(e['rec'] + e['src_out'] - e['src_in'], 2), 't': who, 'org': org})
    if nm: s['names'] = nm
    s['hookEnd'] = round(E[h - 1]['rec'] + E[h - 1]['src_out'] - E[h - 1]['src_in'], 2) if h else 0
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1)
    print('##', sid, dur, 'hook', s['hookEnd'], 'scr', sum(1 for e in E if e.get('scr'))); print(' '.join(f"[{c['s']:.1f}]" + ' '.join(w['t'] for w in c['words']) for c in s['chunks']))
