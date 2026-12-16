# Моушн-сцены шортсов урока 07 (05.11, RAG; Николай Барышников): тексты — только из сказанного лектором; время — по словам субтитров.
import json, re
def A(k, **kw): kw['k'] = k; return kw
def st(at, out, *a): return {"kind": "stage", "at": at, "out": out, "actors": list(a)}
def kin(at, out, lines): return {"kind": "kinetic", "at": at, "out": out, "lines": lines}
def steps(at, out, hd, items): return {"kind": "steps", "at": at, "out": out, "hd": hd, "items": items}
def L(t, at, size=None, hl=None):
    d = {"t": t, "at": at}
    if size: d['size'] = size
    if hl: d['hl'] = hl
    return d
def I(t, i, at, mark=None):
    d = {"t": t, "i": i, "at": at}
    if mark: d['mark'] = mark
    return d
nz = lambda x: re.sub(r'[^\wё-]', '', x.lower().replace('ё', 'е'))
SP = {}
def T(sid, ph, after=0):
    s = SP.setdefault(sid, json.load(open(sid + '.spec.json'))); Wd = [w for c in s['chunks'] for w in c['words']]; p = [nz(x) for x in ph.split()]
    for i in range(len(Wd)):
        if Wd[i]['s'] >= after and all(i + k < len(Wd) and nz(Wd[i + k]['t']) == p[k] for k in range(len(p))): return Wd[i]['s']
    raise ValueError(f'{sid}: нет «{ph}» после {after}')
CX = 540; S = {}





sid = 's01_llm'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('LLM сама'), [L('RAG —', 0.1, 2), L('обёртка вокруг LLM', t('обёртка'), 2, ['обёртка'])]),
 st(t('LLM сама'), t('Это просто'),
    A('ic', i='brain', c='a', t='LLM', z=140, x=CX, y=110, at=t('LLM', 2), bob=5),
    A('tx', t='сама никуда не ходит', sz=58, c='a', x=CX, y=330, at=t('ходит.'), enter='slam'),
    A('pill', t='нет механизмов «сходи куда-то»', c='w', x=CX, y=460, at=t('механизмов,'), enter='up')),
 st(t('Это просто'), t('То есть,', 29),
    A('card', i='message-square', t='вопрос-ответная система', x=CX, y=150, at=t('вопрос-ответной'), enter='drop'),
    A('tx', t='RAG — обёртка', sz=64, c='a', x=CX, y=310, at=t('обёртка', 20), enter='slam')),
 steps(t('То есть,', 29), 99, 'До запроса в LLM', [
    I('не хватает контекста', 'cloud-sun', t('контекста')),
    I('обогащаем', 'plus', t('Обогащаем,')),
    I('перебираем', 'shuffle', t('перебираем,')),
    I('меняем суть и формат', 'wand-sparkles', t('суть,'))]),
]
sid = 's02_vector'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Но'), [L('Не обязательно', 0.1, 2), L('усложнять', t('усложнять'), 2), L('векторной базой', t('векторной'), 2, ['векторной базой'])]),
 st(t('Но'), t('И это'),
    A('ic', i='search', c='a', t='как будем искать?', z=140, x=CX, y=110, at=t('искать'), bob=5),
    A('card', i='terminal', t='grep по файлам — тоже вариант', x=CX, y=330, at=t('grep'), enter='up')),
 st(t('И это'), t('На самом'),
    A('pill', t='задачу часто игнорируют', c='w', x=CX, y=110, at=t('игнорируют'), enter='up'),
    A('tx', t='«сделаем векторный индекс»', sz=50, c='a', x=CX, y=250, at=t('векторный'), enter='slam'),
    A('pill', t='как будто другого варианта нет', c='w', x=CX, y=390, at=t('варианта'), enter='up')),
 steps(t('На самом'), 99, 'Альтернативы поиска', [
    I('grep', 'terminal', t('grep', 35)),
    I('поиск по дереву', 'network', t('дереву,')),
    I('под ваш RAG', 'settings-2', t('строите.'))]),
]
sid = 's03_refund'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Это вот'), [L('Бот поддержки', 0.1, 2), L('вернул деньги', t('вернул'), 2, ['деньги']), L('клиенту', t('клиенту,'), 2)]),
 st(t('Это вот'), t('и там,'),
    A('ic', i='plane', c='a', t='авиакомпания', z=140, x=CX, y=110, at=t('авиакомпанией'), bob=5),
    A('card', i='bot', t='бот вернул деньги клиенту', x=CX, y=330, at=t('бот', 10), enter='up'),
    A('pill', t='а правила такого не было', c='w', x=CX, y=460, at=t('правила'), enter='up')),
 st(t('и там,'), t('Это важно.'),
    A('ic', i='scale', c='a', t='суды в Штатах', z=140, x=CX, y=110, at=t('суды'), bob=5),
    A('pill', t='бот ответил неверно', c='w', x=CX, y=330, at=t('неверно,'), enter='up'),
    A('tx', t='на компанию подали в суд', sz=50, c='a', x=CX, y=460, at=t('выиграли,'), enter='slam')),
 st(t('Это важно.'), 99,
    A('tx', t='контроль ответа', sz=68, c='a', x=CX, y=150, at=t('контроль'), enter='slam'),
    A('pill', t='то, что вы отвечаете, — очень важно', c='w', x=CX, y=310, at=t('отвечаете,'), enter='up')),
]
sid = 's04_dupes'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Здесь'), [L('Хэш-сумма', 0.1, 2), L('не сходится —', t('сходится,'), 2), L('уже другой файл', t('другой'), 2, ['другой файл'])]),
 steps(t('Здесь'), t('У тебя есть', 28), 'Откуда дубли', [
    I('повторная загрузка', 'repeat', t('повторная')),
    I('тот же ID', 'hash', t('ID-шником')),
    I('почти одинаковые файлы', 'files', t('Почти')),
    I('чуть поменял — другой файл', 'file-diff', t('поменял,'))]),
 st(t('У тебя есть', 28), t('У тебя есть', 47),
    A('card', i='clock', t='сортировка по времени', x=CX, y=110, at=t('сортировка'), enter='drop'),
    A('pill', t='новые заменены устаревшими', c='w', x=CX, y=250, at=t('устаревшими,'), enter='up'),
    A('tx', t='ID тот же, документ — не тот', sz=50, c='a', x=CX, y=400, at=t('неправильные.'), enter='slam')),
 st(t('У тебя есть', 47), 99,
    A('card', i='message-square', t='отзыв о фильме на разных сайтах', x=CX, y=130, at=t('отзывы'), enter='drop'),
    A('tx', t='один и тот же смысл', sz=60, c='a', x=CX, y=290, at=t('смыслом.'), enter='slam'),
    A('pill', t='таких тоже много', c='w', x=CX, y=430, at=t('Таких'), enter='up')),
]
sid = 's05_chunk'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('То есть ты'), [L('Половина функции —', t('половину'), 2), L('никакого смысла', t('смысла'), 2, ['никакого'])]),
 st(t('То есть ты'), t('А есть'),
    A('card', i='file-text', t='очень большой чанк', x=CX, y=110, at=t('большой'), enter='drop'),
    A('pill', t='вряд ли найдёшь', c='w', x=CX, y=240, at=t('найдешь.', 8), enter='up'),
    A('ic', i='scale', c='a', t='ищешь в законе', z=130, x=CX, y=380, at=t('законе'), bob=5)),
 st(t('А есть'), t('То есть,', 53),
    A('card', i='scroll-text', t='огромная портянка — та, что нужна', x=CX, y=110, at=t('портянка,'), enter='drop'),
    A('pill', t='сравниваем близость', c='w', x=CX, y=250, at=t('близость,'), enter='up'),
    A('tx', t='найдётся маленький абзац', sz=54, c='a', x=CX, y=390, at=t('маленький', 49), enter='slam')),
 st(t('То есть,', 53), 99,
    A('card', i='scissors', t='абзац поделил напополам', x=CX, y=130, at=t('напополам.', 55), enter='drop'),
    A('tx', t='смысл теряется', sz=64, c='a', x=CX, y=290, at=t('теряешь.'), enter='slam')),
]
sid = 's06_embed'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Где'), [L('Векторная база —', 0.1, 2), L('не панацея', t('панацея'), 2, ['не панацея'])]),
 steps(t('Где'), t('И, собственно,'), 'Где ошибается эмбеддинг', [
    I('отрицания', 'ban', t('отрицание,')),
    I('числа и коды', 'hash', t('чисел')),
    I('лексический поиск', 'text-search', t('лексически'))]),
 st(t('И, собственно,'), t('Если мы берем'),
    A('card', i='stethoscope', t='редкая терминология', x=CX, y=110, at=t('терминология,'), enter='drop'),
    A('pill', t='общая маленькая модель', c='w', x=CX, y=250, at=t('общую'), enter='up'),
    A('tx', t='векторы не сходятся', sz=58, c='a', x=CX, y=390, at=t('сходиться.'), enter='slam')),
 st(t('Если мы берем'), 99,
    A('ic', i='graduation-cap', c='a', t='дообучение эмбеддингов', z=140, x=CX, y=110, at=t('дообучаем,'), bob=5),
    A('pill', t='например, на медицинских данных', c='w', x=CX, y=320, at=t('медицинских'), enter='up'),
    A('tx', t='гораздо лучше', sz=64, c='a', x=CX, y=450, at=t('лучше.'), enter='slam')),
]
sid = 's07_reindex'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Ты все'), [L('Всё', 0.1, 2), L('переиндексировать', t('переиндексировать'), 2, ['переиндексировать']), L('заново', t('заново.', 4), 2)]),
 st(t('Ты все'), t('Если ты'),
    A('ic', i='database', c='a', t='векторная база', z=140, x=CX, y=110, at=t('векторную'), bob=5),
    A('pill', t='модель эмбеддинга — своя размерность', c='w', x=CX, y=320, at=t('размерность,'), enter='up')),
 st(t('Если ты'), t('Поэтому'),
    A('card', i='replace', t='поставил другую модель', x=CX, y=110, at=t('другую'), enter='drop'),
    A('pill', t='тот же текст — другой вектор', c='w', x=CX, y=250, at=t('вектор'), enter='up'),
    A('tx', t='совпадений не найдёшь', sz=56, c='a', x=CX, y=400, at=t('совпадений'), enter='slam')),
 st(t('Поэтому'), 99,
    A('card', i='lock', t='неизменяемые чанки', x=CX, y=110, at=t('неизменяемые'), enter='drop'),
    A('pill', t='заново перегоняешь в новые векторы', c='w', x=CX, y=250, at=t('перегоняешь'), enter='up'),
    A('tx', t='переиндексация', sz=66, c='a', x=CX, y=400, at=t('переиндексация.'), enter='slam')),
]
sid = 's08_noanswer'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Если у'), [L('Лучше не ответить,', 0.1, 2, ['не ответить']), L('чем ответить плохо', t('плохо'), 2)]),
 st(t('Если у'), t('Можно'),
    A('pill', t='ответ неправильный или не уверены', c='w', x=CX, y=120, at=t('неправильный'), enter='up'),
    A('tx', t='лучше не отвечать', sz=62, c='a', x=CX, y=270, at=t('отвечать.'), enter='slam'),
    A('pill', t='неочевидная вещь', c='w', x=CX, y=410, at=t('неочевидная'), enter='up')),
 steps(t('Можно'), t('То есть', 40), 'Вместо ответа', [
    I('уточняющий вопрос', 'message-circle-question', t('уточняющий')),
    I('помочь доформулировать', 'pen-line', t('доформировать')),
    I('накидать ссылки', 'link', t('ссылки')),
    I('передать человеку', 'user', t('человеку'))]),
 st(t('То есть', 40), 99,
    A('card', i='list-ordered', t='правило: меньше топ-2 — не выдавать', x=CX, y=150, at=t('топ-2,'), enter='drop')),
]
sid = 's09_newmodel'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Это даже'), [L('Жуткая,', 0.1, 2), L('бесявая история', t('бесявая'), 2, ['бесявая'])]),
 st(t('Это даже'), t('И выходит'),
    A('tx', t='дико бесит', sz=66, c='a', x=CX, y=110, at=t('бесит,'), enter='slam'),
    A('card', i='settings', t='harness, guardrail', x=CX, y=270, at=t('harness,'), enter='up'),
    A('pill', t='dark factory: код пишется сам', c='w', x=CX, y=400, at=t('factory,'), enter='up')),
 st(t('И выходит'), t('Но каждый раз,', 45),
    A('card', i='sparkles', t='выходит новая модель', x=CX, y=110, at=t('новая', 25), enter='drop'),
    A('tx', t='раз в два месяца', sz=62, c='a', x=CX, y=260, at=t('месяца'), enter='slam'),
    A('pill', t='два месяца — догнать качество', c='w', x=CX, y=400, at=t('догнать'), enter='up'),
    A('pill', t='и опять всё заново', c='w', x=CX, y=510, at=t('заново.'), enter='up')),
 st(t('Но каждый раз,', 45), 99,
    A('tx', t='вовремя увидеть', sz=64, c='a', x=CX, y=150, at=t('увидеть.'), enter='slam'),
    A('pill', t='сменил модель — что-то изменилось', c='w', x=CX, y=300, at=t('меняется.', 47), enter='up')),
]
sid = 's10_golden'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Без'), [L('Golden dataset —', t('golden'), 2), L('это ваш автотест', t('автотест.'), 2, ['автотест'])]),
 st(t('Без'), t('То есть часто'),
    A('ic', i='star', c='a', t='golden dataset', z=140, x=CX, y=110, at=t('golden', 4), bob=5),
    A('tx', t='без него качество не померить', sz=50, c='a', x=CX, y=330, at=t('померим'), enter='slam'),
    A('pill', t='постоянно обновлять, гонять на проде', c='w', x=CX, y=460, at=t('обновлять'), enter='up'),
    A('pill', t='иначе — работаете вслепую', c='w', x=CX, y=560, at=t('вслепую.'), enter='up')),
 st(t('То есть часто'), t('Похоже'),
    A('card', i='hourglass', t='тратят кучу времени на создание', x=CX, y=110, at=t('кучу'), enter='drop'),
    A('tx', t='ответ неправильный — запишите', sz=50, c='a', x=CX, y=270, at=t('запишите'), enter='slam')),
 st(t('Похоже'), 99,
    A('card', i='bug', t='поймали баг', x=CX, y=110, at=t('баг'), enter='drop'),
    A('pill', t='не просто пофиксить', c='w', x=CX, y=240, at=t('пофиксить,'), enter='up'),
    A('tx', t='ещё написать тест', sz=60, c='a', x=CX, y=380, at=t('тест', 55), enter='slam')),
]
OUT = []
for sid, sc in S.items():
    s = SP[sid]; end = round(s['dur'] - s['endDur'], 2)
    for x in sc:
        if x['out'] == 99: x['out'] = end
    for a, b in zip(sc, sc[1:]):
        assert a['at'] < a['out'] <= b['at'] + 0.01, (sid, a['kind'], a['at'], a['out'], b['at'])
    for x in sc:
        for el in x.get('lines', []) + x.get('items', []) + x.get('actors', []):
            assert x['at'] - 0.01 <= el['at'] <= x['out'] - 0.3 or x is sc[0], (sid, x['kind'], el.get('t'), el['at'], x['at'], x['out'])
    for x in sc[1:]:  # панель не пустует > 1,5 с (правка Антона 03.12): первый элемент сцены — не позже чем через 0,3 с после её начала
        els = x.get('lines', []) + x.get('items', []) + x.get('actors', []) + x.get('nodes', [])
        e0 = min(els, key=lambda e: e['at'])
        if e0['at'] - x['at'] > 1.5: e0['at'] = round(x['at'] + 0.3, 2)
    f = sc[0]; f['lines'][0]['at'] = min(f['lines'][0]['at'], 0.1)   # хук: первая строка сразу, без пустой панели
    s['scenes'] = sc
    s['sfx'] = [{'file': 'sfx_whoosh.wav', 'at': 0.0, 'vol': 0.35}] + [{'file': 'sfx_pop.wav', 'at': l['at'], 'vol': 0.35} for l in f['lines']]
    s['pv'] = [1.0] + [round((x['at'] + x['out']) / 2, 2) for x in sc[1:]] + [round(s['dur'] - 0.8, 2)]
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1); OUT.append(s)
    print(sid, [(x['kind'], x['at'], x['out']) for x in sc])
json.dump(OUT, open('specs_motion.json', 'w'), ensure_ascii=False)
