# Моушн-сцены шортсов урока 11 (19.11, легаси-проект Mastodon ч. 2; Михаил Овчинников): тексты — только из сказанного лектором; время — по словам субтитров.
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





sid = 's01_skills'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Есть'), [L('Не таскаю', 0.1, 2), L('ворох скиллов', t('ворох'), 2, ['ворох']), L('между проектами', t('между'), 2)]),
 st(t('Есть'), t('И я стараюсь'),
    A('card', i='users', t='общие goldfish — в общий репозиторий', x=CX, y=110, at=t('goldfish,'), enter='drop'),
    A('card', i='heart', t='свои — вкусовщина', x=CX, y=240, at=t('Вкусовщина.'), enter='up'),
    A('pill', t='остальные настроят другое', c='w', x=CX, y=370, at=t('Остальным'), enter='up')),
 st(t('И я стараюсь'), t('И в итоге'),
    A('tx', t='скиллы, применимые к проекту', sz=54, c='a', x=CX, y=180, at=t('скиллы,', 25), enter='slam')),
 steps(t('И в итоге'), 99, 'Повторяются из проекта в проект', [
    I('список принятых решений', 'file-check', t('списком')),
    I('OpenSpec', 'file-text', t('OpenSpec')),
    I('изолированное окружение', 'box', t('изолированное'))]),
]
sid = 's02_spec'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Детали'), [L('Агенты пишут в спеку', t('записывают'), 2), L('прямо код', t('код,'), 2, ['код'])]),
 st(t('Детали'), t('Часто'),
    A('ic', i='file-search', c='a', t='ревьюер деталей', z=140, x=CX, y=110, at=t('спецификации'), bob=5),
    A('pill', t='без избыточных деталей', c='w', x=CX, y=320, at=t('избыточные,'), enter='up'),
    A('pill', t='без деталей реализации', c='w', x=CX, y=430, at=t('реализации.'), enter='up')),
 st(t('Часто'), t('У спецификации,'),
    A('card', i='triangle-alert', t='тонкие детали: лишние или неправильные', x=CX, y=120, at=t('тонкие'), enter='drop'),
    A('tx', t='нужный уровень абстракции', sz=54, c='a', x=CX, y=290, at=t('абстракции.'), enter='slam')),
 steps(t('У спецификации,'), 99, 'Цель спецификации', [
    I('единая чёткая цель', 'target', t('единая')),
    I('решения соответствуют цели', 'link', t('соответствовать')),
    I('цель будет достигнута', 'circle-check', t('достигнута.'))]),
]
sid = 's03_antipatterns'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Следующий'), [L('10 антипаттернов', t('10'), 2, ['10']), L('спецификаций от AI', t('спецификациях,'), 2)]),
 st(t('Следующий'), t('Я на них'),
    A('ic', i='search-check', c='a', t='факт-чекер', z=140, x=CX, y=110, at=t('факт-чекер'), bob=5),
    A('pill', t='проверяет все утверждения', c='w', x=CX, y=320, at=t('утверждений,'), enter='up'),
    A('tx', t='что указано — то и должно быть', sz=48, c='a', x=CX, y=450, at=t('указано,'), enter='slam')),
 st(t('Я на них'), 99,
    A('card', i='list-checks', t='антипаттерны понравились', x=CX, y=110, at=t('понравились,'), enter='drop'),
    A('tx', t='записать в ревьюер', sz=60, c='a', x=CX, y=270, at=t('ревьюер,'), enter='slam'),
    A('pill', t='типичные и другие антипаттерны AI-спек', c='w', x=CX, y=410, at=t('типичные'), enter='up')),
]
sid = 's04_worktree'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Этот'), [L('Не мешать', 0.1, 2), L('другим агентам', t('другим'), 2, ['другим'])]),
 st(t('Этот'), t('Если он работает,'),
    A('ic', i='git-branch', c='a', t='скилл new-worker', z=140, x=CX, y=110, at=t('скилл'), bob=5),
    A('tx', t='изолированное окружение', sz=56, c='a', x=CX, y=330, at=t('изолированное'), enter='slam')),
 steps(t('Если он работает,'), t('Я его'), 'Правила воркера', [
    I('все изменения — в своей папке', 'folder', t('изменения')),
    I('временные файлы — там же', 'file', t('временные')),
    I('уникальные имена', 'tag', t('имен')),
    I('уникальные порты', 'plug', t('портов.'))]),
 st(t('Я его'), 99,
    A('pill', t='сделать фичу', c='w', x=CX, y=100, at=t('сделать,'), enter='up'),
    A('pill', t='поревьюить', c='w', x=CX, y=210, at=t('поревьюить,'), enter='up'),
    A('tx', t='готовый коммит', sz=66, c='a', x=CX, y=350, at=t('коммит,'), enter='slam')),
]
sid = 's05_goal'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Я еще'), [L('Скилл Goal', 0.1, 2, ['Goal']), L('проверяет:', t('проверяет,'), 2), L('цель достигнута?', t('достигнута.'), 2)]),
 st(t('Я еще'), t('Если он'),
    A('ic', i='target', c='a', t='скилл Goal', z=140, x=CX, y=110, at=t('Goal.', 8), bob=5),
    A('pill', t='берёт цель агента', c='w', x=CX, y=320, at=t('цель,', 10), enter='up'),
    A('card', i='flag', t='агент хочет завершить — хук', x=CX, y=440, at=t('хук'), enter='up')),
 st(t('Если он'), t('Плюс'),
    A('tx', t='цель не достигнута →', sz=54, c='a', x=CX, y=100, at=t('отправляется'), enter='slam'),
    A('pill', t='продолжай работать', c='w', x=CX, y=230, at=t('продолжать'), enter='up'),
    A('card', i='layout-dashboard', t='цель: рабочий Grafana-дашборд в Docker', x=CX, y=380, at=t('Grafana-дашборд,'), enter='up')),
 st(t('Плюс'), 99,
    A('card', i='send', t='5–10 запросов вручную', x=CX, y=110, at=t('5-10'), enter='drop'),
    A('tx', t='сначала поревьюить себя', sz=54, c='a', x=CX, y=270, at=t('поревьюить,'), enter='slam'),
    A('pill', t='проверить, что работает', c='w', x=CX, y=410, at=t('работает.', 55), enter='up')),
]
sid = 's06_loadtest'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('То есть'), [L('Доказательно', 0.1, 2, ['Доказательно']), L('подтвердить:', t('подтвердить,'), 2), L('лучше без деградации', t('деградации,'), 2)]),
 st(t('То есть'), t('С учетом'),
    A('ic', i='gauge', c='a', t='нагрузочный тест', z=140, x=CX, y=110, at=t('нагрузочный'), bob=5),
    A('tx', t='не хуже, а скорее лучше', sz=54, c='a', x=CX, y=330, at=t('хуже,'), enter='slam')),
 st(t('С учетом'), t('Я ему'),
    A('card', i='route', t='все пользовательские пути', x=CX, y=120, at=t('пользовательские'), enter='drop'),
    A('card', i='boxes', t='все компоненты системы', x=CX, y=250, at=t('компоненты'), enter='up'),
    A('tx', t='ничего не замокано', sz=60, c='a', x=CX, y=400, at=t('замоканы.'), enter='slam')),
 st(t('Я ему'), 99,
    A('ic', i='laptop', c='a', t='MacBook: 10 ядер, 32 ГБ', z=140, x=CX, y=110, at=t('MacBook,'), bob=5),
    A('tx', t='поумерь ожидания к ресурсам', sz=50, c='a', x=CX, y=330, at=t('поумерь'), enter='slam')),
]
sid = 's07_reviewers'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Смотрите,'), [L('Неудачная итерация', 0.1, 2), L('рождает', t('рождается'), 2), L('следующего ревьюера', t('ревьюер.'), 2, ['ревьюера'])]),
 st(t('Смотрите,'), t('Я говорю,'),
    A('ic', i='copy', c='a', t='клон себя', z=140, x=CX, y=110, at=t('клон'), bob=5),
    A('pill', t='те же принципы работы', c='w', x=CX, y=320, at=t('принципов'), enter='up'),
    A('card', i='file', t='начинаю с чистого листа', x=CX, y=440, at=t('чистого'), enter='up')),
 st(t('Я говорю,'), t('Я хочу'),
    A('tx', t='«Сделай ревьюера»', sz=62, c='a', x=CX, y=120, at=t('ревьюера.', 30), enter='slam'),
    A('pill', t='код нечистый — читать не буду', c='w', x=CX, y=280, at=t('нечистый,'), enter='up')),
 st(t('Я хочу'), 99,
    A('card', i='circle-help', t='есть сомнение', x=CX, y=120, at=t('сомнения', 40), enter='drop'),
    A('tx', t='новый ревьюер', sz=64, c='a', x=CX, y=280, at=t('нового'), enter='slam'),
    A('pill', t='новый файл в папке reviewers', c='w', x=CX, y=420, at=t('файл.'), enter='up')),
]
sid = 's08_conveyor'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Одни'), [L('Отдел', 0.1, 2), L('из агентов', t('агентов.'), 2, ['агентов'])]),
 steps(t('Одни'), t('в котором'), 'Полуручной конвейер', [
    I('одни пишут', 'pen-line', t('пишут,')),
    I('другие ревьюят', 'search-check', t('ревьюят,')),
    I('третьи делают таски', 'list-todo', t('третьи')),
    I('четвёртые исполняют', 'play', t('четвертые'))]),
 st(t('в котором'), t('На каждом'),
    A('ic', i='compass', c='a', t='стратегическая роль', z=140, x=CX, y=110, at=t('стратегическую'), bob=5),
    A('pill', t='направление и цели', c='w', x=CX, y=320, at=t('направление,'), enter='up'),
    A('pill', t='что беспокоит и чего избежать', c='w', x=CX, y=430, at=t('беспокоят'), enter='up'),
    A('pill', t='остальное — на откуп агенту', c='w', x=CX, y=540, at=t('откуп'), enter='up')),
 st(t('На каждом'), 99,
    A('card', i='git-compare', t='часть ревьюю сам, часть — агентам', x=CX, y=110, at=t('ревьюю,'), enter='drop'),
    A('tx', t='на уровень выше', sz=64, c='a', x=CX, y=270, at=t('уровень'), enter='slam'),
    A('pill', t='стратегия, а не отдельные файлы', c='w', x=CX, y=410, at=t('файлы.'), enter='up')),
]
sid = 's09_flash'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Сильная'), [L('Много моделей Flash', t('много', 2), 3, ['Flash']), L('перепроверяют', t('перепроверяли,'), 2), L('друг друга', t('перепроверяли,'), 2)]),
 st(t('Сильная'), t('А вот'),
    A('ic', i='zap', c='a', t='Flash', z=140, x=CX, y=110, at=t('Flash-модель'), bob=5),
    A('pill', t='рутинное ревью', c='w', x=CX, y=320, at=t('рутинный'), enter='up'),
    A('pill', t='с разных сторон, с разными промптами', c='w', x=CX, y=430, at=t('сторон,'), enter='up'),
    A('tx', t='Flash достаточно', sz=58, c='a', x=CX, y=550, at=t('достаточно.'), enter='slam')),
 st(t('А вот'), 99,
    A('card', i='landmark', t='архитектурные решения', x=CX, y=120, at=t('архитектурные'), enter='drop'),
    A('pill', t='одним способом или другим?', c='w', x=CX, y=260, at=t('тонкость,'), enter='up'),
    A('tx', t='модель сложнее', sz=64, c='a', x=CX, y=410, at=t('сложную.'), enter='slam')),
]
sid = 's10_heavy'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Да,'), [L('Высокий effort —', 0.1, 2, ['effort']), L('цена редких', t('редких,'), 2), L('сложных ревью', t('сложных'), 2)]),
 st(t('Да,'), t('Один'),
    A('ic', i='brain', c='a', t='effort', z=140, x=CX, y=110, at=t('зависит.'), bob=5),
    A('pill', t='минимальный — модель не думает', c='w', x=CX, y=320, at=t('минимальным'), enter='up'),
    A('tx', t='как ответ блиц', sz=60, c='a', x=CX, y=450, at=t('блиц.'), enter='slam')),
 st(t('Один'), t('Если можно'),
    A('tx', t='1–2 раза в день', sz=70, c='a', x=CX, y=110, at=t('Один'), enter='pop'),
    A('card', i='hourglass', t='тяжёлая модель — на час', x=CX, y=270, at=t('час'), enter='up'),
    A('pill', t='теоретический вопрос', c='w', x=CX, y=400, at=t('теоретически,'), enter='up')),
 st(t('Если можно'), 99,
    A('card', i='flask-conical', t='можно экспериментом → Flash', x=CX, y=110, at=t('Flash-модель.'), enter='drop'),
    A('card', i='brain', t='без эксперимента → сложная модель', x=CX, y=250, at=t('теоретический', 40), enter='up'),
    A('tx', t='высокий effort', sz=64, c='a', x=CX, y=400, at=t('высокий', 50), enter='slam')),
]
sid = 's11_tests'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Агент'), [L('Тесты на каждый чих —', 0.1, 2, ['каждый чих']), L('не просить агента', t('стал'), 2)]),
 steps(t('Агент'), t('И сами'), 'Ревьюер тестов', [
    I('есть ли тесты к изменениям', 'list-checks', t('Есть ли')),
    I('позитивные и негативные', 'diff', t('позитивные')),
    I('пользовательские сценарии', 'route', t('пользовательские'))]),
 st(t('И сами'), t('Вот сейчас'),
    A('tx', t='не локально', sz=64, c='a', x=CX, y=110, at=t('локально.'), enter='slam'),
    A('card', i='github', t='GitHub Actions или CI', x=CX, y=270, at=t('Actions'), enter='up')),
 st(t('Вот сейчас'), 99,
    A('card', i='git-commit-horizontal', t='доделать все 15 коммитов', x=CX, y=110, at=t('15'), enter='drop'),
    A('tx', t='запустить один раз', sz=60, c='a', x=CX, y=270, at=t('один', 45), enter='slam'),
    A('pill', t='если нет — вернуться и пофиксить', c='w', x=CX, y=410, at=t('пофиксить.'), enter='up')),
]
sid = 's12_codestyle'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Code'), [L('if → for → while → if', 0.1, 2), L('так не хочу', t('while,'), 2, ['не хочу'])]),
 steps(t('Code'), t('Я не хочу,', 30), 'Ревьюер code style', [
    I('маленькие короткие методы', 'minimize-2', t('маленькие,')),
    I('простые условия', 'split', t('Условия,')),
    I('не 12 конъюнкций', 'brackets', t('конъюнкций')),
    I('низкая вложенность', 'layers', t('низким', 28))]),
 st(t('Я не хочу,', 30), 99,
    A('tx', t='вложенность — не более 2', sz=56, c='a', x=CX, y=110, at=t('более'), enter='slam'),
    A('card', i='corner-down-left', t='early return', x=CX, y=270, at=t('early'), enter='up'),
    A('pill', t='вместо вложенных if', c='w', x=CX, y=400, at=t('вложенных'), enter='up')),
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
