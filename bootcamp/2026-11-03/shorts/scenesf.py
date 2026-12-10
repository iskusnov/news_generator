# Моушн-сцены шортсов урока 6 (03.11, «Разработка агентов»; Николай Барышников, s11 — Михаил Овчинников): тексты — только из сказанного лектором; время — по словам субтитров.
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



sid = 's01_rocket'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Важная'), [L('Это совсем', 0.1, 2), L('не rocket science', t('rocket'), 2, ['rocket', 'science'])]),
 st(t('Важная'), t('Мне'),
    A('ic', i='bot', c='a', t='агенты сейчас', z=140, x=CX, y=110, at=t('агенты'), bob=5),
    A('pill', t='воспринимаются как Claude Code', c='w', x=CX, y=330, at=t('воспринимаются'), enter='up'),
    A('pill', t='как будто других агентов нет', c='r', x=CX, y=450, at=t('будто'), enter='up')),
 st(t('Мне'), t('И', 24),
    A('ic', i='search', c='a', t='погрузиться и понять, что внутри', z=130, x=CX, y=110, at=t('погрузились,'), bob=5),
    A('tx', t='это не rocket science', sz=64, c='a', x=CX, y=340, at=t('rocket', 20), enter='slam')),
 st(t('И', 24), 99,
    A('card', i='file-code', t='слитые исходники Claude Code', x=CX, y=130, at=t('слитые'), enter='drop'),
    A('pill', t='как агент работает внутри', c='w', x=CX, y=280, at=t('работает', 30), enter='up'),
    A('tx', t='сегодня пишем агентов', sz=60, c='a', x=CX, y=430, at=t('пописать'), enter='pop')),
]
sid = 's02_api'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Что'), [L('Агент внутри —', 0.1, 2), L('это просто', t('просто'), 2), L('вызов API', t('вызов'), 2, ['API'])]),
 st(t('Что'), t('Давай'),
    A('ic', i='bot', c='a', t='что такое агент?', z=140, x=CX, y=110, at=t('агент', 4.5), bob=5),
    A('tx', t='ничего, кроме вызова API', sz=56, c='a', x=CX, y=320, at=t('ничего'), enter='slam'),
    A('card', i='brain', t='есть модель — в неё ходим', x=CX, y=460, at=t('модель,'), enter='up')),
 st(t('Давай'), t('прослойка'),
    A('ic', i='code', c='a', t='агент на самом деле —', z=140, x=CX, y=120, at=t('агент', 18), bob=5),
    A('tx', t='просто код', sz=80, c='a', x=CX, y=360, at=t('код.'), enter='slam')),
 st(t('прослойка'), 99,
    A('pill', t='прослойка между событием и моделькой', c='w', x=CX, y=110, at=t('прослойка'), enter='up'),
    A('card', i='plug', t='SDK вызывает метод по API', x=CX, y=270, at=t('SDK,'), enter='up'),
    A('tx', t='параметры — и всё', sz=60, c='a', x=CX, y=430, at=t('параметры'), enter='pop')),
]
sid = 's03_markdown'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('И'), [L('Персистентная', 0.1, 2), L('память —', t('память'), 2), L('файловая система', t('файловая'), 2, ['файловая'])]),
 st(t('И'), t('То'),
    A('ic', i='folder-tree', c='a', t='храним всё что угодно', z=140, x=CX, y=110, at=t('И'), bob=5),
    A('tx', t='без MCP', sz=80, c='a', x=CX, y=320, at=t('MCP'), enter='slam'),
    A('pill', t='никуда не нужно ходить', c='w', x=CX, y=450, at=t('куда-то'), enter='up')),
 st(t('То'), t('положить'),
    A('ic', i='headset', c='a', t='агент поддержки', z=140, x=CX, y=110, at=t('агента'), bob=5),
    A('tx', t='самый простой вариант', sz=58, c='a', x=CX, y=320, at=t('простой'), enter='pop'),
    A('pill', t='вся документация по продукту', c='w', x=CX, y=450, at=t('документацию'), enter='up')),
 steps(t('положить'), 99, 'Решение первого уровня', [
    I('документация → Markdown', 'file-text', t('Markdown,')),
    I('к файловой системе', 'folder-tree', t('привязать')),
    I('смонтировать в Docker', 'package', t('смонтировать')),
    I('индекс и поиск по нему', 'search', t('индекс'))]),
]
sid = 's04_context'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Нет,'), [L('Тулы, MCP, скиллы', t('тулы,'), 2), L('забивают', t('забивают'), 2), L('твой контекст', t('контекст.'), 2, ['контекст'])]),
 st(t('Нет,'), t('Да,'),
    A('tx', t='каждый раз объявлять? не обязательно', sz=48, c='a', x=CX, y=90, at=t('обязательно.'), enter='slam'),
    A('card', i='history', t='previous_response_id', x=CX, y=250, at=t('previous'), enter='up'),
    A('pill', t='читает историю прошлых диалогов', c='w', x=CX, y=390, at=t('историю'), enter='up'),
    A('pill', t='можно объявить один раз', c='w', x=CX, y=500, at=t('Можно'), enter='up')),
 st(t('Да,'), t('Все'),
    A('ic', i='message-square', c='a', t='у него весь твой диалог', z=140, x=CX, y=110, at=t('весь'), bob=5),
    A('pill', t='один из этапов — определение функций', c='w', x=CX, y=380, at=t('определение'), enter='up')),
 st(t('Все'), 99,
    A('ic', i='wrench', c='a', t='тулы, MCP, скиллы', z=130, x=CX, y=110, at=t('тулы,', 37), bob=5),
    A('tx', t='передаются в каждом запросе', sz=54, c='a', x=CX, y=330, at=t('передаются'), enter='slam'),
    A('pill', t='поэтому забивают контекст', c='r', x=CX, y=460, at=t('модель.'), enter='up')),
]
sid = 's05_errors'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Про'), [L('Не выкидывайте', 0.1, 2), L('exception —', t('exception,'), 2, ['exception']), L('отправьте в модельку', t('отправьте'), 2, ['модельку'])]),
 steps(t('Про'), t('Агенты'), 'Если вывалилась ошибка', [
    I('вызвали модель или тулу', 'play', t('вызвали,')),
    I('появился exception', 'triangle-alert', t('ошибка,')),
    I('текст ошибки → в модель', 'send', t('отправьте', 20)),
    I('моделька сама поймёт', 'circle-check', t('поймет,'))]),
 st(t('Агенты'), 99,
    A('tx', t='агенты должны быть маленькие', sz=54, c='a', x=CX, y=90, at=t('маленькие.'), enter='slam'),
    A('pill', t='маленькая конкретная задачка', c='w', x=CX, y=240, at=t('маленькую'), enter='up'),
    A('card', i='minimize-2', t='меньше контекста состояния', x=CX, y=380, at=t('контекста'), enter='up'),
    A('pill', t='выше качество, гибче, удобнее', c='w', x=CX, y=510, at=t('качество,'), enter='up')),
]
sid = 's06_stateless'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Ну,'), [L('Stateless —', 0.1, 2), L('не значит', t('не'), 2), L('«нет состояния»', t('состояния.'), 2, ['нет'])]),
 st(t('Ну,'), t('Агенты,', 20),
    A('tx', t='stateless-агенты', sz=64, c='a', x=CX, y=90, at=t('stateless-агенты.'), enter='pop'),
    A('card', i='database', t='stateful — база данных', x=CX, y=260, at=t('Stateful'), enter='up'),
    A('card', i='send', t='stateless — скрипт отправки письма', x=CX, y=410, at=t('скрипт,'), enter='up')),
 st(t('Агенты,', 20), t('И', 45),
    A('ic', i='server', c='a', t='как с микросервисами', z=140, x=CX, y=110, at=t('Агенты,', 20), bob=5),
    A('pill', t='запуск на любой ноде', c='w', x=CX, y=330, at=t('любой'), enter='up'),
    A('tx', t='состояние можно получить', sz=56, c='a', x=CX, y=460, at=t('получить.'), enter='slam')),
 st(t('И', 45), 99,
    A('ic', i='bot', c='a', t='твой агент', z=140, x=CX, y=110, at=t('агент,', 46), bob=5),
    A('pill', t='не одна конкретная сессия', c='r', x=CX, y=330, at=t('сессию,'), enter='up'),
    A('tx', t='любые запросы', sz=66, c='a', x=CX, y=460, at=t('любые'), enter='slam')),
]
sid = 's07_harness'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Если'), [L('Harness — ОС,', 0.1, 2, ['Harness']), L('планировщик —', t('планировщик'), 2), L('function calling', t('function'), 2, ['function', 'calling'])]),
 st(t('Если'), t('И', 27),
    A('card', i='square-function', t='function calling', x=CX, y=110, at=t('функция,'), enter='drop'),
    A('pill', t='на это обучалась LLM', c='w', x=CX, y=240, at=t('обучалась'), enter='up'),
    A('card', i='file-code', t='сначала — structured output', x=CX, y=370, at=t('Сначала'), enter='up'),
    A('pill', t='структурированный вывод', c='w', x=CX, y=490, at=t('структурированный'), enter='up')),
 st(t('И', 27), 99,
    A('ic', i='layers', c='a', t='вокруг — harness', z=140, x=CX, y=110, at=t('harness', 27), bob=5),
    A('pill', t='как Deep Learning и ML', c='w', x=CX, y=300, at=t('Deep'), enter='up'),
    A('card', i='file-text', t='дать файл — harness', x=CX, y=410, at=t('Предоставление'), enter='up'),
    A('card', i='eye', t='прочитать файл — агент', x=CX, y=520, at=t('чтение'), enter='up')),
]
sid = 's08_frameworks'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('У'), [L('Google ADK —', 0.1, 2, ['ADK']), L('мой любимый', t('любимый'), 2), L('фреймворк', t('фреймворк.'), 2)]),
 st(t('У'), t('И', 20),
    A('tx', t='две большие системы', sz=56, c='a', x=CX, y=80, at=t('две'), enter='pop'),
    A('card', i='repeat', t='чистый агент — цикл', x=CX, y=230, at=t('цикл,'), enter='up'),
    A('card', i='git-branch', t='граф — направленный сценарий', x=CX, y=370, at=t('направленный'), enter='up'),
    A('pill', t='когда-то завершится', c='w', x=CX, y=490, at=t('завершится.'), enter='up')),
 st(t('И', 20), t('Гугловый', 30),
    A('ic', i='workflow', c='a', t='LangGraph', z=140, x=CX, y=110, at=t('LangGraph', 20), bob=5),
    A('pill', t='клиенты часто просят именно его', c='w', x=CX, y=330, at=t('просят'), enter='up'),
    A('tx', t='до сих пор популярен', sz=56, c='a', x=CX, y=460, at=t('популярна'), enter='slam')),
 st(t('Гугловый', 30), 99,
    A('tx', t='Google ADK', sz=72, c='a', x=CX, y=90, at=t('ADK,', 30), enter='pop'),
    A('pill', t='завязан на Gemini и Cloud', c='r', x=CX, y=230, at=t('Gemini'), enter='up'),
    A('card', i='code', t='чистый, понятный код', x=CX, y=360, at=t('чистый,', 40), enter='up'),
    A('pill', t='довольно простой', c='w', x=CX, y=490, at=t('простой.'), enter='up')),
]
sid = 's09_guardrails'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('И'), [L('Guardrail для нас —', 0.1, 2, ['Guardrail']), L('системный промпт', t('промпт'), 2, ['промпт'])]),
 steps(t('И'), t('Но'), 'Пачка проверок', [
    I('модель-судья', 'gavel', t('судья,')),
    I('статические: RegExp', 'filter', t('статические')),
    I('firewall', 'shield', t('firewall,')),
    I('классификатор: опасно?', 'scale', t('классификатор,'))]),
 st(t('Но'), 99,
    A('tx', t='но это не guardrail', sz=60, c='a', x=CX, y=80, at=t('гардрейл', 33), enter='slam'),
    A('card', i='file-cog', t='промпт: что агент не должен делать', x=CX, y=230, at=t('прописано,'), enter='up'),
    A('pill', t='у провайдера — свои проверки', c='w', x=CX, y=370, at=t('провайдера'), enter='up'),
    A('pill', t='твоих guardrails там нет', c='r', x=CX, y=490, at=t('твоих'), enter='up')),
]
sid = 's10_creds'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('У'), [L('Креды в агенте?', 0.1, 2), L('Схватит', t('схватит'), 2), L('и унесёт в облако', t('облако.'), 2, ['облако'])]),
 st(t('У'), t('Окей,'),
    A('ic', i='database', c='a', t='у БД есть креды', z=140, x=CX, y=110, at=t('БД'), bob=5),
    A('pill', t='в агент их не засовываешь', c='r', x=CX, y=320, at=t('засовываешь'), enter='up'),
    A('card', i='lock', t='БД под MCP, креды — там', x=CX, y=450, at=t('прячут'), enter='up')),
 st(t('Окей,'), 99,
    A('pill', t='так все делают', c='w', x=CX, y=100, at=t('так', 24), enter='up'),
    A('tx', t='но это ненадёжно', sz=60, c='a', x=CX, y=240, at=t('ненадежным,'), enter='slam'),
    A('card', i='landmark', t='банковская история?', x=CX, y=380, at=t('банковская'), enter='up'),
    A('pill', t='нужны ещё системы проверки', c='r', x=CX, y=500, at=t('системы'), enter='up')),
]
sid = 's11_mike'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вы'), [L('Ответь одним', 0.1, 2), L('предложением,', t('предложением,'), 2), L('абзацем, страницей', t('абзацем'), 2, ['страницей'])]),
 st(t('Вы'), t('У', 25),
    A('tx', t='готовы отвечать на 50 вопросов?', sz=48, c='a', x=CX, y=90, at=t('50'), enter='pop'),
    A('card', i='file-text', t='агент выдаёт 4 страницы', x=CX, y=240, at=t('4'), enter='up'),
    A('pill', t='«то же самое — в одном абзаце»', c='w', x=CX, y=370, at=t('одном'), enter='up'),
    A('pill', t='не больше 3 вопросов на пункт', c='w', x=CX, y=490, at=t('3'), enter='up')),
 st(t('У', 25), t('Да,'),
    A('ic', i='brain', c='a', t='агент не знает, сколько вы переварите', z=130, x=CX, y=110, at=t('понимания'), bob=5),
    A('tx', t='я его всё время ограничиваю', sz=52, c='a', x=CX, y=330, at=t('ограничиваю.'), enter='slam'),
    A('pill', t='специальные правила', c='w', x=CX, y=460, at=t('правила.'), enter='up')),
 st(t('Да,'), 99,
    A('card', i='user-check', t='другому агенту — перепроверку', x=CX, y=110, at=t('перепроверку,'), enter='up'),
    A('pill', t='«ты эксперт» — давно не влияет', c='r', x=CX, y=260, at=t('эксперт,'), enter='up'),
    A('tx', t='важен чистый контекст', sz=60, c='a', x=CX, y=420, at=t('чистый'), enter='slam')),
]
sid = 's12_json'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('А'), [L('Мой любимый —', 0.1, 2), L('structured output', t('structured'), 2, ['structured', 'output']), L('структурированно', t('структурированно.'), 2)]),
 st(t('А'), t('Ну,'),
    A('tx', t='общаться структурами', sz=60, c='a', x=CX, y=80, at=t('структурами'), enter='pop'),
    A('card', i='file-code', t='пишите в JSON', x=CX, y=220, at=t('JSON,'), enter='up'),
    A('pill', t='скрипт не ищет по файлу', c='w', x=CX, y=350, at=t('ищете'), enter='up'),
    A('pill', t='обращается по ключу фазы', c='w', x=CX, y=470, at=t('ключу'), enter='up')),
 st(t('Ну,'), 99,
    A('ic', i='zap', c='a', t='файл не читаете', z=140, x=CX, y=110, at=t('читаете,'), bob=5),
    A('tx', t='константное обращение', sz=58, c='a', x=CX, y=320, at=t('константное'), enter='slam'),
    A('pill', t='контекст не засоряете', c='w', x=CX, y=450, at=t('засоряете.'), enter='up')),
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
