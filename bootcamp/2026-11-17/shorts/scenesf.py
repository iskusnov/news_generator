# Моушн-сцены шортсов урока 10 (17.11, практика на Mastodon; Михаил Овчинников): тексты — только из сказанного лектором; время — по словам субтитров.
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




sid = 's01_report'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Я начну'), [L('Ограничить агента:', 0.1, 2), L('не более двух параграфов', t('двух'), 2), L('и 300 слов', t('300'), 2, ['300'])]),
 st(t('Я начну'), t('Что меня'),
    A('ic', i='terminal', c='a', t='первый вопрос агенту', z=140, x=CX, y=110, at=t('запущу'), bob=5),
    A('pill', t='в каждом новом репозитории', c='w', x=CX, y=310, at=t('каждым'), enter='up'),
    A('card', i='file-text', t='краткий отчёт', x=CX, y=420, at=t('краткий'), enter='up'),
    A('tx', t='что есть, а чего нет', sz=58, c='a', x=CX, y=540, at=t('чего'), enter='slam')),
 steps(t('Что меня'), 99, 'Первым делом', [
    I('код-стайл', 'palette', t('код-стайл.')),
    I('линтеры', 'list-checks', t('линтеры')),
    I('статический анализ', 'scan-search', t('статического')),
    I('чему соответствовать', 'target', t('соответствовать.'))]),
]
sid = 's02_deepwiki'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Но'), [L('Всё о репозитории', 0.1, 2), L('этот сервис', t('сервис'), 2), L('собрал', t('собрал.'), 2, ['собрал'])]),
 st(t('Но'), t('Соответственно,', 31),
    A('ic', i='book-open', c='a', t='DeepWiki', z=140, x=CX, y=110, at=t('DeepWiki,'), bob=5),
    A('pill', t='есть open-source аналог', c='w', x=CX, y=320, at=t('open-source'), enter='up'),
    A('card', i='github', t='документация любого GitHub-репозитория', x=CX, y=440, at=t('GitHub'), enter='up')),
 st(t('Соответственно,', 31), t('Ну,'),
    A('tx', t='красивая диаграмма', sz=62, c='a', x=CX, y=150, at=t('диаграмма,'), enter='slam'),
    A('pill', t='очень простая, очень понятная', c='w', x=CX, y=300, at=t('простая,'), enter='up')),
 steps(t('Ну,'), t('Можете', 50), 'DeepWiki описывает', [
    I('архитектуру', 'network', t('архитектуру,')),
    I('модели данных', 'database', t('модели')),
    I('нотификации, поиск', 'bell', t('нотификации,')),
    I('компоненты UI', 'layout-grid', t('компоненты'))]),
 st(t('Можете', 50), 99,
    A('pill', t='можно установить в свой репозиторий', c='w', x=CX, y=150, at=t('установить'), enter='up'),
    A('tx', t='поддерживает автоматически', sz=56, c='a', x=CX, y=300, at=t('автоматически'), enter='slam')),
]
sid = 's03_details'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Ну'), [L('Детали', 0.1, 2), L('отдаём агентам', t('агентам,'), 2, ['агентам'])]),
 st(t('Ну'), t('Я старался'),
    A('ic', i='telescope', c='a', t='разведка', z=140, x=CX, y=110, at=t('разведки,'), bob=5),
    A('tx', t='не погружаться в детали', sz=56, c='a', x=CX, y=330, at=t('погружаться'), enter='slam'),
    A('pill', t='смотреть на проблему высокоуровнево', c='w', x=CX, y=470, at=t('высокоуровневого.'), enter='up')),
 st(t('Я старался'), 99,
    A('card', i='zap', t='читаю поверхностно — ради ускорения', x=CX, y=110, at=t('поверхностно'), enter='drop'),
    A('tx', t='механизмы контроля', sz=62, c='a', x=CX, y=290, at=t('механизмы'), enter='slam'),
    A('pill', t='чтобы можно было доверять агенту', c='w', x=CX, y=430, at=t('доверять'), enter='up')),
]
sid = 's04_types'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Отсутствие'), [L('Не подойдёт', 0.1, 2), L('просто запуск тестов', t('запуск'), 2, ['тестов'])]),
 st(t('Отсутствие'), t('Для'),
    A('ic', i='gem', c='a', t='Ruby', z=140, x=CX, y=110, at=t('Ruby'), bob=5),
    A('tx', t='нет статической типизации', sz=54, c='a', x=CX, y=320, at=t('статической'), enter='slam'),
    A('pill', t='тесты прошли — ещё не гарантия', c='w', x=CX, y=450, at=t('проходит'), enter='up'),
    A('pill', t='проблемы в неожиданных местах', c='w', x=CX, y=550, at=t('неожиданных'), enter='up')),
 st(t('Для'), 99,
    A('card', i='activity', t='метрики в реальном продакшене', x=CX, y=130, at=t('продакшене'), enter='drop'),
    A('tx', t='без реальной нагрузки — тяжело', sz=52, c='a', x=CX, y=300, at=t('нагрузки,'), enter='slam')),
]
sid = 's05_canary'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Особенно'), [L('Не на весь трафик,', 0.1, 2), L('а этапами, волнами', t('этапами,'), 2, ['волнами'])]),
 st(t('Особенно'), t('И тут'),
    A('ic', i='activity', c='a', t='метрики: было и стало', z=140, x=CX, y=110, at=t('метрики'), bob=5),
    A('pill', t='что-то сломалось?', c='w', x=CX, y=320, at=t('сломалось,'), enter='up'),
    A('tx', t='откатить релиз', sz=62, c='a', x=CX, y=450, at=t('откатывать,'), enter='slam')),
 st(t('И тут'), 99,
    A('card', i='package', t='сейчас: сборка и публикация', x=CX, y=100, at=t('сборку'), enter='drop'),
    A('tx', t='1% → 2% → 3%', sz=70, c='a', x=CX, y=250, at=t('называется'), enter='slam'),
    A('pill', t='в случае чего — откатить назад', c='w', x=CX, y=390, at=t('откатить'), enter='up'),
    A('pill', t='такого инструмента нет', c='w', x=CX, y=500, at=t('инструмента'), enter='up')),
]
sid = 's06_specs'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('А именно'), [L('Пользовательская спека', 0.1, 2), L('не должна меняться', t('меняться'), 2, ['не должна'])]),
 steps(t('А именно'), t('Соответственно,', 27), 'Три уровня спецификации', [
    I('пользователь: что ожидает', 'user', t('пользовательском')),
    I('система: компоненты', 'boxes', t('системном')),
    I('база данных: запросы', 'database', t('базы'))]),
 st(t('Соответственно,', 27), t('Я буду'),
    A('card', i='user', t='пользовательская — не меняется', x=CX, y=100, at=t('пользовательская,', 29), enter='up'),
    A('card', i='boxes', t='средняя — чуть-чуть', x=CX, y=220, at=t('Средняя'), enter='up'),
    A('card', i='database', t='база данных — полностью', x=CX, y=340, at=t('последняя,'), enter='up'),
    A('pill', t='фиксирую, как ведёт себя Postgres', c='w', x=CX, y=470, at=t('зафиксировать'), enter='up')),
 st(t('Я буду'), 99,
    A('tx', t='старая и новая спека', sz=58, c='a', x=CX, y=120, at=t('сравнивать,', 49), enter='slam'),
    A('pill', t='эквивалентность и правильность', c='w', x=CX, y=270, at=t('эквивалентности,'), enter='up'),
    A('pill', t='ничего не забыть: edge-кейсы', c='w', x=CX, y=380, at=t('забыл,'), enter='up')),
]
sid = 's07_minimal'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Все спеки'), [L('Минимум изменений,', 0.1, 2, ['Минимум']), L('но достичь результата', t('достичь'), 2)]),
 st(t('Все спеки'), t('Поэтому,'),
    A('ic', i='book-open', c='a', t='спеки читаю вручную', z=140, x=CX, y=110, at=t('вручную,'), bob=5),
    A('card', i='fish', t='Elephant and Goldfish Review', x=CX, y=330, at=t('Elephant'), enter='up'),
    A('pill', t='изменения соответствуют спекам?', c='w', x=CX, y=460, at=t('соответствуют'), enter='up')),
 st(t('Поэтому,'), 99,
    A('tx', t='один компонент системы', sz=58, c='a', x=CX, y=110, at=t('одному'), enter='slam'),
    A('pill', t='как можно меньше изменений', c='w', x=CX, y=260, at=t('меньше', 35), enter='up'),
    A('pill', t='меньше менять компонентов', c='w', x=CX, y=370, at=t('менять', 40), enter='up'),
    A('card', i='shield', t='зоны ответственности не менять', x=CX, y=490, at=t('ответственности'), enter='up')),
]
sid = 's08_trust'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Значит,'), [L('Не верить агенту', 0.1, 2), L('на слово', t('слово'), 2, ['на слово'])]),
 st(t('Значит,'), t('Можно'),
    A('card', i='user', t='пользовательская спека: прочитали', x=CX, y=100, at=t('пользовательскую'), enter='up'),
    A('card', i='boxes', t='компонентная спека', x=CX, y=220, at=t('компонентская'), enter='up'),
    A('pill', t='лайки есть — нечего перепроверять', c='w', x=CX, y=350, at=t('лайки'), enter='up'),
    A('tx', t='контроллеры — перепроверить', sz=50, c='a', x=CX, y=480, at=t('контроллеры'), enter='slam')),
 st(t('Можно'), 99,
    A('tx', t='«Почему сразу так не сделали?»', sz=48, c='a', x=CX, y=140, at=t('Почему'), enter='slam'),
    A('pill', t='здесь я агенту не доверяю', c='w', x=CX, y=300, at=t('доверяю.'), enter='up')),
]
sid = 's09_notclear'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Это'), [L('Нравятся ответы,', 0.1, 2), L('потому что', t('потому'), 2), L('я их не понимаю', t('понимаю.'), 2, ['не понимаю'])]),
 st(t('Это'), t('Вместо'),
    A('tx', t='хорошее решение или плохое?', sz=52, c='a', x=CX, y=150, at=t('хорошее'), enter='slam'),
    A('pill', t='нужно больше требований к решениям', c='w', x=CX, y=300, at=t('требований'), enter='up')),
 st(t('Вместо'), t('То есть'),
    A('card', i='search', t='поиск по индексу < 1 мс', x=CX, y=100, at=t('индексу'), enter='drop'),
    A('tx', t='звучит подозрительно', sz=58, c='a', x=CX, y=250, at=t('подозрительно,'), enter='slam'),
    A('pill', t='модель не справилась с задачей', c='w', x=CX, y=400, at=t('справилась'), enter='up')),
 st(t('То есть'), 99,
    A('pill', t='решает каждый пункт отдельно', c='w', x=CX, y=120, at=t('решает'), enter='up'),
    A('tx', t='куча изменений', sz=64, c='a', x=CX, y=270, at=t('куча'), enter='slam'),
    A('pill', t='которые друг на друга повлияют', c='w', x=CX, y=410, at=t('повлияют.'), enter='up')),
]
sid = 's10_top3'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('В таком'), [L('В контекст агента', 0.1, 2), L('влезает,', t('влезает,'), 2), L('в мой — не влезает', t('мой'), 2, ['не влезает'])]),
 st(t('В таком'), t('Всё,'),
    A('tx', t='самые тяжеловесные', sz=60, c='a', x=CX, y=150, at=t('тяжеловесных'), enter='slam'),
    A('pill', t='и сложные', c='w', x=CX, y=290, at=t('сложных.'), enter='up')),
 st(t('Всё,'), t('Для'),
    A('card', i='trash-2', t='19 пунктов — выкидываю', x=CX, y=100, at=t('19'), enter='drop'),
    A('pill', t='заново', c='w', x=CX, y=230, at=t('Заново.'), enter='up'),
    A('tx', t='топ-3', sz=96, c='a', x=CX, y=380, at=t('топ-3.'), enter='slam')),
 st(t('Для'), 99,
    A('card', i='workflow', t='одна диаграмма на точку', x=CX, y=110, at=t('диаграмму,'), enter='drop'),
    A('pill', t='что происходит в базе данных', c='w', x=CX, y=240, at=t('базе'), enter='up'),
    A('tx', t='почему такая нагрузка', sz=56, c='a', x=CX, y=390, at=t('характер'), enter='slam')),
]
sid = 's11_adr'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Теперь,'), [L('Сначала обсудить', t('обсудил'), 2), L('и покритиковать', t('покритиковал.'), 2, ['покритиковать'])]),
 st(t('Теперь,'), t('То есть'),
    A('ic', i='file-text', c='a', t='файл принятых решений', z=140, x=CX, y=110, at=t('файл'), bob=5),
    A('pill', t='для каждой проблемы — решение', c='w', x=CX, y=330, at=t('способы'), enter='up')),
 steps(t('То есть'), t('Таким'), 'Скилл adr-new', [
    I('решение понятно — записываем', 'check', t('запишем,')),
    I('агент критикует и спрашивает', 'message-circle-question', t('критиковать')),
    I('создаёт драфт', 'file-pen-line', t('драфт.')),
    I('понравился — в файл', 'file-check', t('запишу.'))]),
 st(t('Таким'), 99,
    A('card', i='file-text', t='спека — желаемое поведение', x=CX, y=130, at=t('желаемое'), enter='drop'),
    A('tx', t='ADR — сквозные решения', sz=56, c='a', x=CX, y=290, at=t('сквозные.'), enter='slam')),
]
sid = 's12_models'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Задача'), [L('Модель —', 0.1, 2), L('по сложности задачи', t('сложности.'), 2), L('сложная → сложная', t('сложная'), 2, ['сложная'])]),
 st(t('Задача'), t('Вы можете'),
    A('card', i='git-compare', t='«сравни код со спекой»', x=CX, y=130, at=t('сравни'), enter='drop'),
    A('tx', t='простая модель', sz=62, c='a', x=CX, y=290, at=t('простую'), enter='slam')),
 st(t('Вы можете'), t('Если он'),
    A('tx', t='два скилла ревью', sz=60, c='a', x=CX, y=100, at=t('два'), enter='pop'),
    A('pill', t='прямолинейные ревьюеры', c='w', x=CX, y=240, at=t('прямолинейными,'), enter='up'),
    A('pill', t='сравнить два файла', c='w', x=CX, y=350, at=t('файла,'), enter='up'),
    A('card', i='zap', t='на Flash-модели', x=CX, y=480, at=t('Flash-модели.'), enter='up')),
 st(t('Если он'), 99,
    A('card', i='fish', t='ревью: код и ADR', x=CX, y=130, at=t('ADR,'), enter='drop'),
    A('tx', t='продакшен-лог', sz=60, c='r', x=CX, y=290, at=t('продакшен'), enter='slam')),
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
