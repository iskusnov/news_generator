# Моушн-сцены шортсов урока 5 (29.10, «Управление контекстом»; Николай Барышников): тексты — только из сказанного лектором; время — по словам субтитров.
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



sid = 's01_kontekst'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Да,'), [L('90% проблем', t('90%'), 2, ['90%']), L('с агентом —', t('агентом,'), 2), L('проблема контекста', t('проблема'), 2, ['контекста'])]),
 st(t('Да,'), t('Но', 15),
    A('pill', t='раньше: front-end, back-end', c='w', x=CX, y=120, at=t('front-end,'), enter='up'),
    A('tx', t='контекст-инжиниринг', sz=66, c='a', x=CX, y=280, at=t('контекст-инжиниринг'), enter='pop'),
    A('pill', t='это новая инженерия', c='w', x=CX, y=420, at=t('новая'), enter='up')),
 st(t('Но', 15), t('То', 41),
    A('ic', i='layers', c='a', t='интеграции, мультиагенты', z=130, x=CX, y=110, at=t('интеграции,'), bob=5),
    A('tx', t='самое основное — контекст', sz=58, c='a', x=CX, y=320, at=t('основное'), enter='slam'),
    A('pill', t='плохое качество → смотрите в контекст', c='w', x=CX, y=470, at=t('плохое'), enter='up')),
 st(t('То', 41), 99,
    A('ic', i='scale', c='a', t='при правильном промпте', z=140, x=CX, y=120, at=t('правильном'), bob=5),
    A('tx', t='маленькая ≈ большая', sz=72, c='a', x=CX, y=360, at=t('маленькая'), enter='pop')),
]
sid = 's02_komnata'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Что'), [L('Агент —', t('Агент'), 2), L('слепой немой человек', t('слепой'), 2), L('в тёмной комнате', t('тёмной'), 2, ['тёмной'])]),
 st(t('Что'), t('Агент', 18),
    A('ic', i='bot', c='a', t='что такое агент?', z=150, x=CX, y=150, at=t('агент?', 7), bob=5),
    A('pill', t='как себе представить агента', c='w', x=CX, y=420, at=t('представить'), enter='up')),
 st(t('Агент', 18), t('Золотое'),
    A('ic', i='eye-off', c='a', t='в тёмной комнате', z=130, x=CX, y=100, at=t('тёмной', 18), bob=5),
    A('pill', t='есть мозг', c='w', x=300, y=320, at=t('мозг,'), enter='up'),
    A('pill', t='не понимает, где он', c='r', x=760, y=320, at=t('где'), enter='up'),
    A('card', i='map-pin', t='определить себя в окружении', x=CX, y=470, at=t('определить'), enter='up')),
 st(t('Золотое'), 99,
    A('tx', t='золотое правило', sz=56, c='a', x=CX, y=80, at=t('Золотое'), enter='pop'),
    A('card', i='minimize-2', t='чем меньше контекста —', x=CX, y=210, at=t('Чем'), enter='up'),
    A('pill', t='тем больше качества и быстрее', c='w', x=CX, y=320, at=t('качества'), enter='up'),
    A('pill', t='долго объяснять — забудет', c='r', x=CX, y=430, at=t('забудет,', 55), enter='up'),
    A('pill', t='начнёт галлюцинировать', c='r', x=CX, y=530, at=t('галлюцинировать,'), enter='up')),
]
sid = 's03_pamyat'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Как'), [L('Удалите файл памяти —', 0.1, 2), L('и сделаете', t('сделаете'), 2), L('с большим качеством', t('большим'), 2, ['качеством'])]),
 st(t('Как'), t('И,'),
    A('ic', i='database', c='a', t='долгосрочная память', z=140, x=CX, y=110, at=t('долгосрочная'), bob=5),
    A('tx', t='больше вредит, чем помогает', sz=54, c='a', x=CX, y=300, at=t('вредит,'), enter='slam'),
    A('pill', t='смена модели, harness’а, агента', c='w', x=CX, y=430, at=t('смене'), enter='up'),
    A('pill', t='следующий агент может не понять', c='r', x=CX, y=530, at=t('следующий'), enter='up')),
 st(t('И,'), t('Даже'),
    A('card', i='file-text', t='MD-файлы памяти', x=CX, y=130, at=t('MD-файлы'), enter='drop'),
    A('tx', t='огромная помойка', sz=72, c='a', x=CX, y=320, at=t('помойку,'), enter='slam'),
    A('pill', t='убивает качество', c='r', x=CX, y=460, at=t('убивает'), enter='up')),
 steps(t('Даже'), 99, 'Попробуйте', [
    I('удалить файл памяти', 'trash-2', t('удалить')),
    I('выполнить ту же задачу', 'repeat', t('выполнить')),
    I('скорее всего — лучше', 'circle-check', t('Высокая', 45))]),
]
sid = 's05_tsikl'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Но'), [L('Агент —', 0.1, 2), L('это цикл', t('цикл,'), 2, ['цикл']), L('ответ → обратно в контекст', t('возвращает'), 3)]),
 st(t('Но'), t('Мы'),
    A('ic', i='refresh-ccw', c='a', t='обратная связь от среды', z=140, x=CX, y=130, at=t('обратную'), bob=5),
    A('tx', t='осознаёт, где находится', sz=58, c='a', x=CX, y=360, at=t('осознавать,'), enter='pop')),
 {"kind": "nodes", "at": t('Мы'), "out": t('И', 49.8),
  "nodes": [{"t": "задача", "i": "play", "x": 250, "y": 160, "at": t('Мы') + 0.1},
            {"t": "exception", "i": "triangle-alert", "x": 830, "y": 160, "at": t('exception,')},
            {"t": "в вопрос", "i": "message-square", "x": 830, "y": 480, "at": t('добавляем')},
            {"t": "по-другому", "i": "circle-check", "x": 250, "y": 480, "at": t('по-другому»,')}],
  "links": [{"a": 0, "b": 1, "at": t('exception,') + 0.2, "dot": t('exception,') + 0.5},
            {"a": 1, "b": 2, "at": t('добавляем'), "dot": t('добавляем') + 0.3},
            {"a": 2, "b": 3, "at": t('еще'), "dot": t('еще') + 0.3},
            {"a": 3, "b": 0, "at": t('успеху.'), "dot": t('успеху.') + 0.3}]},
 st(t('И', 49.8), 99,
    A('tx', t='прорывная история', sz=66, c='a', x=CX, y=150, at=t('прорывной'), enter='slam'),
    A('pill', t='агенты стали заменять людей', c='w', x=CX, y=360, at=t('заменять'), enter='up')),
]
sid = 's06_privet'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Когда'), [L('Сказал «привет» —', t('привет'), 2), L('и потратил', t('потратил'), 2), L('2% контекста', t('2%'), 2, ['2%'])]),
 steps(t('Когда'), t('То', 24), 'Грузится всегда', [
    I('системный промпт', 'file-cog', t('системный')),
    I('весь список MCP', 'plug', t('MCP,')),
    I('весь список тулов и скиллов', 'wrench', t('тулов,'))]),
 st(t('То', 24), t('И', 32.8),
    A('ic', i='package-open', c='a', t='много тулов в проекте', z=140, x=CX, y=120, at=t('тулов', 24), bob=5),
    A('tx', t='перегружает окно на старте', sz=54, c='a', x=CX, y=350, at=t('перегружаете'), enter='slam')),
 st(t('И', 32.8), 99,
    A('pill', t='2% — ещё нормально', c='w', x=CX, y=110, at=t('нормально.'), enter='up'),
    A('tx', t='24%', sz=150, c='a', x=CX, y=320, at=t('24%'), enter='slam'),
    A('pill', t='срезается сразу же', c='r', x=CX, y=490, at=t('срезается'), enter='up')),
]
sid = 's07_tupaya'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Тупая'), [L('Вышли за 40%', t('40-процентной'), 2, ['40%']), L('— модель', t('моделька'), 2), L('превращается в тупую', t('тупую'), 2, ['тупую'])]),
 st(t('Тупая'), t('Опять'),
    A('tx', t='40%', sz=150, c='a', x=CX, y=180, at=t('40%'), enter='slam'),
    A('pill', t='умная зона', c='g', x=CX, y=380, at=t('умная'), enter='up'),
    A('pill', t='у всех по-разному, в среднем', c='w', x=CX, y=480, at=t('по-разному,'), enter='up')),
 steps(t('Опять'), t('Раньше'), 'Как работать', [
    I('задачу — в 40% контекста', 'target', t('помещать')),
    I('дошли до 40% — новая сессия', 'rotate-ccw', t('заходите')),
    I('лучше поставить лимит', 'gauge', t('лимит,'))]),
 st(t('Раньше'), 99,
    A('pill', t='раньше — дичь творила', c='r', x=CX, y=110, at=t('дичь'), enter='up'),
    A('tx', t='сейчас — путается', sz=64, c='a', x=CX, y=290, at=t('путается'), enter='pop'),
    A('pill', t='долго тестирует и переделывает', c='w', x=CX, y=440, at=t('тесты'), enter='up')),
]
sid = 's08_kaps'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Когда'), [L('Тупость,', 0.1, 2), L('но до сих пор', t('до'), 2), L('работает', t('работает.'), 2, ['работает'])]),
 st(t('Когда'), t('По-дурацки,'),
    A('ic', i='minimize-2', c='a', t='компакт', z=140, x=CX, y=130, at=t('компакт,'), bob=5),
    A('tx', t='теряет часть важного', sz=60, c='a', x=CX, y=360, at=t('важного.'), enter='slam')),
 st(t('По-дурацки,'), t('Просто', 35),
    A('tx', t='КАПСОМ', sz=120, c='a', x=CX, y=130, at=t('капсом'), enter='slam'),
    A('tx', t='!!!', sz=120, c='a', x=CX, y=300, at=t('восклицательный'), enter='pop'),
    A('pill', t='выделяется из общего текста', c='w', x=CX, y=470, at=t('выделяется'), enter='up')),
 st(t('Просто', 35), 99,
    A('ic', i='sparkles', c='a', t='паттерн выбивается из общего', z=140, x=CX, y=130, at=t('паттерн'), bob=5),
    A('pill', t='LLM считает это важным', c='w', x=CX, y=380, at=t('важным.'), enter='up')),
]
sid = 's09_angl'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Нету'), [L('Пишите', 0.1, 2), L('на английском', t('английском.'), 2, ['английском'])]),
 st(t('Нету'), t('Так'),
    A('pill', t='нормальных замеров нет', c='w', x=CX, y=150, at=t('замеров'), enter='up'),
    A('tx', t='решается просто', sz=64, c='a', x=CX, y=350, at=t('решается'), enter='pop')),
 st(t('Так'), t('И', 32),
    A('pill', t='корни, окончания, приставки, падежи', c='w', x=CX, y=110, at=t('корней,'), enter='up'),
    A('card', i='languages', t='русский вектор — больше', x=CX, y=260, at=t('больше,', 23), enter='up'),
    A('tx', t='английский компактнее', sz=60, c='a', x=CX, y=430, at=t('компактные'), enter='slam')),
 steps(t('И', 32), 99, 'Скажите модели', [
    I('общайся со мной на русском', 'message-circle', t('«Общайся', 33)),
    I('размышляй на английском', 'brain', t('размышляя,', 33)),
    I('выполняй задачу на английском', 'circle-check', t('выполняя', 33))]),
]
sid = 's10_200strok'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Ну'), [L('Нет индекса', t('нет'), 2), L('в первых 200 строках?', t('200'), 2, ['200']), L('создай и сохрани', t('создай'), 2)]),
 st(t('Ну'), t('Я'),
    A('ic', i='file-text', c='a', t='модель читает файл кусками', z=140, x=CX, y=110, at=t('читает'), bob=5),
    A('tx', t='200 → 2000', sz=96, c='a', x=CX, y=330, at=t('2000,'), enter='slam'),
    A('pill', t='у вас может быть по-другому', c='w', x=CX, y=490, at=t('по-другому,'), enter='up')),
 steps(t('Я'), t('Пишите'), 'Первые 200 строк', [
    I('забить пустыми строками', 'minus', t('пустыми')),
    I('короткая документация', 'file-text', t('документацию')),
    I('индекс', 'list', t('индекс', 35))]),
 st(t('Пишите'), 99,
    A('tx', t='guardrail', sz=80, c='a', x=CX, y=90, at=t('guardrail,'), enter='pop'),
    A('card', i='scan-search', t='прочитай файл, пойми, что там', x=CX, y=230, at=t('прочитай'), enter='up'),
    A('pill', t='нет индекса — создай и сохрани', c='w', x=CX, y=350, at=t('создай', 50), enter='up'),
    A('pill', t='потом — обращается к индексу', c='g', x=CX, y=460, at=t('обращаться'), enter='up')),
]
sid = 's11_musorka'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Это'), [L('Пусть там будет', t('пусть'), 2), L('мусорка', t('мусорка,'), 2, ['мусорка'])]),
 st(t('Это'), t('Но', 11),
    A('tx', t='гемор ещё тот', sz=64, c='a', x=CX, y=150, at=t('гемор'), enter='slam'),
    A('card', i='plug', t='пишу MCP, которая делает это сама', x=CX, y=350, at=t('MCP,'), enter='up')),
 st(t('Но', 11), t('Но', 32),
    A('pill', t='глобальные — выпилить', c='r', x=CX, y=100, at=t('выпилить'), enter='up'),
    A('ic', i='folder-archive', c='a', t='отдельная папочка', z=130, x=CX, y=270, at=t('папочку,'), bob=5),
    A('pill', t='скиллы, MCP, ещё что-то', c='w', x=CX, y=480, at=t('Скиллы,', 25), enter='up')),
 steps(t('Но', 32), 99, 'В проекте с кодом', [
    I('только то, что нужно', 'circle-check', t('нужно.')),
    I('добавление и удаление — в плане', 'list-checks', t('добавление,'))]),
]
sid = 's12_health'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Поэтому'), [L('Первая фича —', t('фичи,'), 2), L('просто health', t('health.'), 2, ['health'])]),
 st(t('Поэтому'), t('У', 13),
    A('ic', i='bone', c='a', t='сначала — базовый скелет', z=140, x=CX, y=150, at=t('скелет.'), bob=5),
    A('pill', t='хороший пример фичи', c='w', x=CX, y=420, at=t('хороший', 9), enter='up')),
 {"kind": "nodes", "at": t('У', 13), "out": t('И', 25),
  "nodes": [{"t": "фронтенд: ручка", "i": "monitor", "x": 250, "y": 220, "at": t('фронтенде')},
            {"t": "бэкенд: 200", "i": "server", "x": 830, "y": 220, "at": t('бэкенд')}],
  "links": [{"a": 0, "b": 1, "at": t('вызывает'), "dot": t('вызывает') + 0.3}]},
 steps(t('И', 25), 99, 'Дальше', [
    I('маленькими фичами', 'puzzle', t('маленькими')),
    I('на скелет — ручки понемногу', 'plus', t('ручки,')),
    I('меньше фича — меньше правок плана', 'circle-check', t('Чем'))]),
]
sid = 's13_doobuchenie'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Тебе'), [L('Дообучение даёт', 0.1, 2), L('максимум —', t('максимум'), 2), L('стиль общения', t('стиля'), 2, ['стиль'])]),
 st(t('Тебе'), t('Что'),
    A('ic', i='database', c='a', t='огромный датасет', z=140, x=CX, y=110, at=t('датасет'), bob=5),
    A('tx', t='100 000 пар', sz=96, c='a', x=CX, y=320, at=t('100'), enter='slam'),
    A('pill', t='запрос — ответ, качественные', c='w', x=CX, y=480, at=t('качественные.'), enter='up')),
 st(t('Что'), t('Поэтому'),
    A('pill', t='новым знаниям — вряд ли', c='r', x=CX, y=150, at=t('знаниям.'), enter='up'),
    A('tx', t='чуть-чуть стиль', sz=64, c='a', x=CX, y=330, at=t('стиль', 30), enter='pop')),
 st(t('Поэтому'), 99,
    A('card', i='file-cog', t='одна системная инструкция', x=CX, y=130, at=t('инструкцией.'), enter='up'),
    A('pill', t='«общайся как кто-то»', c='w', x=CX, y=250, at=t('«общайся'), enter='up'),
    A('tx', t='лучше и дешевле', sz=68, c='a', x=CX, y=420, at=t('дешевле'), enter='slam')),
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
