# Моушн-сцены шортсов урока 23.10 («Устройство LLM и практики качества»): тексты — только из сказанного лектором; время — по словам субтитров.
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


sid = 's01_pravila'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Как'), [L('Длинная сессия —', t('длинная,'), 2), L('агент может', t('агент'), 2), L('легко забыть правила', t('забыть.'), 3, ['забыть'])]),
 st(t('Как'), t('Но,'),
    A('ic', i='file-text', c='a', t='этот файл', z=150, x=CX, y=150, at=t('этот'), bob=5),
    A('card', i='terminal', t='включается в системный промпт', x=CX, y=380, at=t('системный'), enter='up'),
    A('pill', t='в начале каждой сессии', c='w', x=CX, y=510, at=t('начале'), enter='up')),
 st(t('Но,'), t('Во-первых,'),
    A('ic', i='layers', c='a', t='контекст сессии', z=140, x=CX, y=130, at=t('контекст,'), bob=5),
    A('pill', t='становится очень много', c='w', x=CX, y=330, at=t('много?'), enter='up'),
    A('card', i='combine', t='сжимается — компакт контекста', x=CX, y=430, at=t('сжимается,'), enter='up'),
    A('card', i='triangle-alert', t='правила могут легко выпасть', c='r', x=CX, y=540, at=t('выпасть.'), enter='up')),
 steps(t('Во-первых,'), t('Если', 43), 'Простые правила в rules', [
    I('забивают контекст', 'layers', t('забивают')),
    I('могут потеряться', 'circle-x', t('потеряться,'), 'x'),
    I('недетерминированный инструмент', 'shuffle', t('недетерминированный'))]),
 st(t('Если', 43), 99,
    A('card', i='wrench', t='вам не хватает линтера', x=CX, y=100, at=t('линтера.'), enter='drop'),
    A('tx', t='AI его не обойдёт', sz=72, c='a', x=CX, y=270, at=t('обойдет,'), enter='pop'),
    A('pill', t='коммит не пропустит', x=CX, y=420, at=t('коммит'), enter='up'),
    A('pill', t='CI не проедет', c='r', x=CX, y=520, at=t('CI'), enter='up')),
]
sid = 's02_tokeny'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Дело'), [L('Экономия токенов', t('экономии'), 2), L('прямо противоположна', t('противоположна'), 2), L('повышению качества', t('повышения'), 2, ['качества'])]),
 st(t('Дело'), t('Поэтому'),
    A('pill', t='ни в один заход', c='w', x=300, y=110, at=t('один'), enter='up'),
    A('pill', t='ни в два захода', c='w', x=780, y=110, at=t('два'), enter='up'),
    A('pill', t='ни в 10 заходов reasoning', c='w', x=CX, y=220, at=t('10'), enter='up'),
    A('pill', t='ни в 15 итераций', c='w', x=CX, y=330, at=t('15'), enter='up'),
    A('card', i='circle-x', t='не способна решить задачу надёжно', c='r', x=CX, y=480, at=t('надежно.'), enter='up')),
 st(t('Поэтому'), t('Поэтому', 33),
    A('ic', i='users', c='a', t='огромное количество ревьюеров', z=150, x=CX, y=130, at=t('огромное'), bob=5),
    A('pill', t='ревьюят код', x=300, y=360, at=t('код,'), enter='up'),
    A('pill', t='ревьюят спеки', x=780, y=360, at=t('спеки,'), enter='up'),
    A('pill', t='каждый PR-реквест', x=CX, y=460, at=t('каждый'), enter='up'),
    A('pill', t='с разных моделей', c='w', x=CX, y=550, at=t('моделей.'), enter='up')),
 steps(t('Поэтому', 33), t('Единственный'), 'Генерирует LLM', [
    I('код', 'code', t('код', 34)),
    I('документацию', 'file-text', t('документация')),
    I('спеки', 'scroll-text', t('спеки', 41)),
    I('сохранить токены не получится', 'coins', t('сохранить'), 'x')]),
 st(t('Единственный'), 99,
    A('tx', t='Единственная альтернатива', sz=60, x=CX, y=150, at=t('Единственный'), enter='drop'),
    A('card', i='eye', t='читать всё самостоятельно', c='a', x=CX, y=380, at=t('читать'), enter='up')),
]
sid = 's03_speka'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вот'), [L('Один неправильный флаг,', t('неправильный'), 3), L('один не тот символ —', t('символ'), 3), L('всё пойдёт по известному месту', t('известному'), 3, ['известному'])]),
 st(t('Вот'), t('Первое.'),
    A('ic', i='file-code', c='a', t='скрипт на 100 строк кода', z=150, x=CX, y=140, at=t('скрипт,'), bob=5),
    A('pill', t='маленький скриптик', c='w', x=CX, y=380, at=t('маленький'), enter='up'),
    A('tx', t='Нужна ли спецификация?', sz=60, x=CX, y=500, at=t('Нужно'), enter='pop')),
 st(t('Первое.'), t('Поэтому'),
    A('card', i='git-branch', t='логика, в которой легко запутаться', x=CX, y=110, at=t('логику,'), enter='drop'),
    A('pill', t='даже в 100 строках', c='w', x=CX, y=250, at=t('Даже'), enter='up'),
    A('pill', t='один неправильный флаг', c='r', x=CX, y=370, at=t('неправильный', 24), enter='up'),
    A('pill', t='один не тот символ', c='r', x=CX, y=470, at=t('символ', 27), enter='up')),
 st(t('Поэтому'), t('Нам'),
    A('pill', t='сравнить результат с намерением', c='w', x=CX, y=100, at=t('сравнить'), enter='drop'),
    A('card', i='target', t='спека фиксирует намерение', x=CX, y=270, at=t('фиксирует'), enter='up'),
    A('card', i='file-code', t='скрипт фиксирует факт', c='a', x=CX, y=430, at=t('факт.'), enter='up')),
 st(t('Нам'), 99,
    A('ic', i='bot', c='a', t='агент сравнит одно с другим', z=150, x=CX, y=150, at=t('сравнил'), bob=5),
    A('pill', t='со спекой', x=CX, y=390, at=t('спекой,'), enter='up'),
    A('card', i='circle-check', t='чтобы он не запутался', c='g', x=CX, y=500, at=t('запутался.'), enter='up')),
]
sid = 's04_cuj'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вот'), [L('Технически правильные', t('технически'), 2), L('действия по отдельности —', t('отдельности…'), 3), L('сломаться в продакшене', t('сломаться'), 2, ['продакшене'])]),
 st(t('Вот'), t('В', 20),
    A('tx', t='Рефакторинг', sz=90, c='a', x=CX, y=110, at=t('рефакторинга.'), enter='pop'),
    A('pill', t='какой там пользователь?', c='w', x=CX, y=260, at=t('пользователь?'), enter='up'),
    A('card', i='package', t='поменял одну библиотеку на другую', x=CX, y=380, at=t('библиотеку'), enter='up'),
    A('pill', t='какие пользовательские пути проверить?', x=CX, y=510, at=t('Какие'), enter='up')),
 steps(t('В', 20), t('Вы', 37.5), 'Описание путей', [
    I('полезно в любом случае', 'circle-check', t('полезным,')),
    I('агент продумает', 'brain', t('продумать,')),
    I('сможет ли пользователь', 'user', t('пользователь', 29)),
    I('завершить свой путь', 'route', t('завершить'), 'ok')]),
 st(t('Вы', 37.5), t('Потому', 50),
    A('pill', t='меняете модули', c='w', x=CX, y=100, at=t('модули,'), enter='drop'),
    A('pill', t='сигнатуры функций', c='w', x=CX, y=200, at=t('сигнатуры'), enter='up'),
    A('pill', t='подменяете библиотеки', c='w', x=CX, y=300, at=t('подменяете'), enter='up'),
    A('card', i='circle-check', t='технически всё может прекрасно работать', c='g', x=CX, y=460, at=t('прекрасно'), enter='up')),
 st(t('Потому', 50), 99,
    A('card', i='triangle-alert', t='в контекст этого не добавили', c='r', x=CX, y=130, at=t('контекст'), enter='drop'),
    A('pill', t='в первую очередь — себе', x=CX, y=320, at=t('себе,'), enter='up'),
    A('pill', t='во вторую — агенту и LLM', c='w', x=CX, y=440, at=t('агенту', 55), enter='up')),
]
sid = 's05_readme'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Есть'), [L('«Какой-то дурак', t('дурак'), 2), L('поставил транзакцию,', t('транзакцию'), 3), L('я её выкину»', t('выкину.'), 2, ['выкину»'])]),
 st(t('Есть'), t('Так,'),
    A('ic', i='route', c='a', t='пользовательские пути', z=150, x=CX, y=150, at=t('пользовательские'), bob=5),
    A('pill', t='точно есть у вас на сайте', c='w', x=CX, y=380, at=t('сайте.'), enter='up'),
    A('card', i='file-text', t='описать просто в README', x=CX, y=500, at=t('README.'), enter='up')),
 st(t('Так,'), t('Опишите', 30),
    A('tx', t='README', sz=96, c='a', x=CX, y=110, at=t('Сделайте'), enter='pop'),
    A('pill', t='то, что из кода непонятно', x=CX, y=270, at=t('непонятно.'), enter='up'),
    A('pill', t='пути из кода не очевидны', c='w', x=CX, y=380, at=t('очевидны.'), enter='up'),
    A('pill', t='сложно восстановить даже человеку', c='r', x=CX, y=490, at=t('восстановить'), enter='up')),
 steps(t('Опишите', 30), t('Ой,', 37), 'Положите в README', [
    I('пользовательские пути', 'route', t('Опишите', 30)),
    I('неочевидные связи', 'link', t('неочевидные')),
    I('принятые решения', 'gavel', t('решения,'), 'ok')]),
 st(t('Ой,', 37), 99,
    A('card', i='database', t='«транзакция здесь не нужна»', c='r', x=CX, y=110, at=t('транзакцию', 40), enter='drop'),
    A('pill', t='в коде не видно, зачем она', c='w', x=CX, y=290, at=t('видно,'), enter='up'),
    A('card', i='file-check', t='в README: делаем затем и затем', c='g', x=CX, y=450, at=t('README', 46), enter='up')),
]
sid = 's06_slon'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('И'), [L('Агент Goldfish —', t('Goldfish,'), 2, ['Goldfish']), L('золотая рыбка', t('золотая'), 2), L('нет никакой памяти', t('никакой'), 3)]),
 st(t('И'), t('У', 19),
    A('tx', t='Elephant & Goldfish', sz=64, c='a', x=CX, y=100, at=t('elephant'), enter='drop'),
    A('ic', i='brain', t='слон — большой агент', z=150, x=CX, y=250, at=t('Слон'), bob=5),
    A('pill', t='обладает большим контекстом', c='w', x=CX, y=500, at=t('большим'), enter='up')),
 st(t('У', 19), t('В', 31),
    A('card', i='folder-tree', t='понимание всего проекта', c='g', x=CX, y=110, at=t('понимание'), enter='drop'),
    A('card', i='magnet', t='очень сильный bias', c='r', x=CX, y=270, at=t('bias.'), enter='up'),
    A('pill', t='сдвинут на то, что сам сказал', c='w', x=CX, y=420, at=t('сдвинут'), enter='up'),
    A('pill', t='и что вы ему сообщили', c='w', x=CX, y=520, at=t('сообщили.'), enter='up')),
 st(t('В', 31), t('Elephant', 43),
    A('ic', i='fish', c='a', t='Goldfish — золотая рыбка', z=150, x=CX, y=140, at=t('Goldfish,', 36), bob=5),
    A('pill', t='нет никакой памяти', c='w', x=CX, y=380, at=t('никакой', 38), enter='up'),
    A('card', i='circle', t='пустой агент, без контекста', x=CX, y=500, at=t('пустой'), enter='up')),
 st(t('Elephant', 43), 99,
    A('ic', i='brain', t='Elephant генерирует', z=140, x=290, y=150, at=t('генерирует'), bob=5),
    A('ic', i='fish', c='a', t='Goldfish ревьюит', z=140, x=790, y=150, at=t('Goldfish', 53), bob=5),
    A('pill', t='спецификацию или код', c='w', x=CX, y=460, at=t('спецификацию'), enter='up')),
]
sid = 's07_adr'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Например,'), [L('«Это всё фигня,', t('фигня,'), 2), L('не подходит MySQL,', t('MySQL,'), 2), L('переходим на Redis»', t('Redis.'), 2, ['Redis»'])]),
 st(t('Например,'), t('Логично,'),
    A('ic', i='database', c='a', t='MySQL везде в коде и в проде', z=150, x=CX, y=150, at=t('MySQL.', 5), bob=5),
    A('pill', t='запросы похожи на key value', c='w', x=CX, y=430, at=t('key'), enter='up')),
 st(t('Логично,'), t('Если'),
    A('ic', i='bot', t='агент придёт и скажет', z=130, x=CX, y=110, at=t('агент', 16), bob=5),
    A('card', i='triangle-alert', t='нарушены принципы проектирования', c='r', x=CX, y=330, at=t('нарушены'), enter='up'),
    A('tx', t='Не порядок.', sz=72, x=CX, y=490, at=t('порядок.'), enter='pop')),
 st(t('Если'), t('Агент', 46),
    A('ic', i='file-text', c='a', t='adr.md для каждого проекта', z=140, x=CX, y=130, at=t('adr.md'), bob=5),
    A('card', i='server', t='MySQL — мастер-слейв-репликация', x=CX, y=370, at=t('мастер-слейв-репликация,'), enter='up'),
    A('pill', t='админы умеют только MySQL', c='w', x=CX, y=500, at=t('администраторы'), enter='up')),
 st(t('Агент', 46), 99,
    A('ic', i='bot', t='агент-ревьюер', z=130, x=CX, y=110, at=t('ревью'), bob=5),
    A('pill', t='не с абстрактным пониманием', c='r', x=CX, y=330, at=t('абстрактным'), enter='up'),
    A('card', i='scale', t='сравнит с вашим decision record', c='g', x=CX, y=470, at=t('decision'), enter='up')),
]
sid = 's08_exception'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('И', 6), [L('Одна простая задача —', t('одну'), 3), L('ревьюить только', t('ревьюить'), 2), L('exception', t('exception,'), 2, ['exception'])]),
 st(t('И', 6), t('Я', 20),
    A('ic', i='user-check', c='a', t='отдельный LLM-эксперт', z=150, x=CX, y=140, at=t('отдельного'), bob=5),
    A('pill', t='в промпте — самые базовые мысли', c='w', x=CX, y=380, at=t('промпте'), enter='up'),
    A('pill', t='как обрабатывать exception', x=CX, y=490, at=t('обрабатывать'), enter='up')),
 steps(t('Я', 20), t('чтобы', 34), 'Мои требования к ошибкам', [
    I('обработка прозрачная', 'eye', t('прозрачной,')),
    I('знаю, какая ошибка', 'search', t('знал,')),
    I('не проглатываются', 'ban', t('проглатывались,')),
    I('где-то отразилась', 'file-check', t('отразилась,'), 'ok')]),
 st(t('чтобы', 34), t('Я', 40),
    A('card', i='siren', t='критические — завершение приложения', c='r', x=CX, y=150, at=t('критические'), enter='drop'),
    A('card', i='refresh-cw', t='некритические — не приводят', c='g', x=CX, y=380, at=t('некритические'), enter='up')),
 st(t('Я', 40), 99,
    A('ic', i='git-pull-request', c='a', t='запуск на каждый мой PR', z=140, x=CX, y=120, at=t('PR.'), bob=5),
    A('tx', t='exception goldfish reviewer', sz=56, x=CX, y=350, at=t('goldfish'), enter='pop'),
    A('pill', t='только исключения в моём коде', c='w', x=CX, y=490, at=t('исключение', 55), enter='up')),
]
sid = 's09_flash'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('По'), [L('80% моих агентов —', t('80%'), 2, ['80%']), L('только flash-модели', t('flash-модели.'), 2, ['flash-модели'])]),
 st(t('По'), t('Я', 12),
    A('card', i='scroll-text', t='чем лучше написана спека', x=CX, y=130, at=t('лучше'), enter='drop'),
    A('ic', i='coins', c='a', t='тем дешевле модель для кода', z=150, x=CX, y=300, at=t('дешевую'), bob=5)),
 st(t('Я', 12), t('Вот,', 36),
    A('pill', t='раньше — high-end, pro-версии', c='w', x=CX, y=100, at=t('high-end,'), enter='drop'),
    A('pill', t='за счёт этих практик', x=CX, y=200, at=t('практик,'), enter='up'),
    A('tx', t='80%', sz=130, c='a', x=CX, y=330, at=t('80%', 28), enter='pop'),
    A('pill', t='flash-модели, medium-low reasoning', x=CX, y=510, at=t('medium-low'), enter='up')),
 steps(t('Вот,', 36), 99, 'Почему хватает маленьких', [
    I('их много', 'users', t('много,')),
    I('оценивают с разных сторон', 'scan-search', t('оценивают,')),
    I('не путаются в контексте', 'layers', t('путаются')),
    I('работа распараллелена', 'split', t('распараллелена,'), 'ok')]),
]
sid = 's10_grounding'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Значит,'), [L('Или агент', t('агент'), 2), L('это придумал?', t('придумал?'), 2, ['придумал?']), L('мог сгаллюцинировать', t('сгаллюцинировать'), 3)]),
 st(t('Значит,'), t('Поэтому'),
    A('tx', t='Граундинг', sz=96, c='a', x=CX, y=110, at=t('граундинг'), enter='pop'),
    A('card', i='mountain', t='привязка выводов агента к земле', x=CX, y=300, at=t('привязывание'), enter='up'),
    A('pill', t='к ground-фактам', c='w', x=CX, y=450, at=t('ground-фактам,'), enter='up')),
 st(t('Поэтому'), t('Для'),
    A('ic', i='bot', t='«возьмём эту базу данных»', z=140, x=CX, y=120, at=t('базу'), bob=5),
    A('pill', t='потому что она умеет такую фичу', c='w', x=CX, y=350, at=t('фичу.'), enter='up'),
    A('card', i='circle-help', t='или агент это придумал?', c='r', x=CX, y=480, at=t('придумал?', 25), enter='up')),
 st(t('Для'), t('В', 52),
    A('card', i='list-checks', t='у меня в правилах', x=CX, y=110, at=t('правилах,'), enter='drop'),
    A('pill', t='важные или все факты', c='w', x=CX, y=260, at=t('факты,'), enter='up'),
    A('tx', t='grounded', sz=90, c='a', x=CX, y=390, at=t('grounded,'), enter='pop'),
    A('pill', t='привязаны к земле', x=CX, y=520, at=t('привязаны'), enter='up')),
 st(t('В', 52), 99,
    A('ic', i='link', c='a', t='указывает ссылку', z=140, x=CX, y=120, at=t('ссылку,'), bob=5),
    A('pill', t='файл из вашего репозитория', x=CX, y=350, at=t('файл'), enter='up'),
    A('pill', t='внешняя документация', c='w', x=CX, y=460, at=t('внешнюю'), enter='up')),
]
sid = 's11_temperatura'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Стоит'), [L('Пишете код —', t('коде'), 2), L('не задумываетесь', t('задумываетесь'), 3), L('про температуру', t('температуру.'), 2, ['температуру'])]),
 st(t('Стоит'), t('Температура'),
    A('ic', i='thermometer', c='a', t='заморачиваться с температурой?', z=150, x=CX, y=140, at=t('заморачиваться'), bob=5),
    A('pill', t='или ту, что закладывает вендор', c='w', x=CX, y=400, at=t('вендор?'), enter='up')),
 st(t('Температура'), t('И', 29.5),
    A('card', i='message-circle', t='просто чатитесь — не заморачивайтесь', x=CX, y=110, at=t('чатитесь,'), enter='drop'),
    A('card', i='workflow', t='автоматизируете с помощью LLM', c='a', x=CX, y=270, at=t('автоматизируете'), enter='up'),
    A('pill', t='предсказуемый результат', c='w', x=CX, y=410, at=t('предсказуемого'), enter='up'),
    A('pill', t='→ меньшая температура', c='g', x=CX, y=510, at=t('меньшую'), enter='up')),
 st(t('И', 29.5), t('Если', 46),
    A('ic', i='wand-sparkles', c='a', t='креативный результат', z=140, x=CX, y=120, at=t('креативного'), bob=5),
    A('pill', t='→ большая температура', c='r', x=CX, y=350, at=t('большую'), enter='up'),
    A('pill', t='разнообразные тексты', c='w', x=CX, y=450, at=t('разнообразные'), enter='up'),
    A('pill', t='не повторялись слова', c='w', x=CX, y=540, at=t('повторялись'), enter='up')),
 st(t('Если', 46), 99,
    A('ic', i='repeat', c='a', t='каждый раз одинаково', z=150, x=CX, y=150, at=t('одинаково,'), bob=5),
    A('pill', t='→ меньшая температура', c='g', x=CX, y=410, at=t('меньшую', 50), enter='up')),
]
sid = 's12_intellekt'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Механизм'), [L('У самой LLM', t('самой'), 2), L('интеллекта', t('интеллекта'), 2), L('очень мало', t('мало.'), 2, ['мало'])]),
 st(t('Механизм'), t('Мы'),
    A('ic', i='bot', c='a', t='механизм агентов', z=150, x=CX, y=140, at=t('агентов,'), bob=5),
    A('pill', t='целый новый уровень интеллекта', c='w', x=CX, y=390, at=t('уровень'), enter='up'),
    A('pill', t='механизм reasoning', x=CX, y=490, at=t('reasoning.'), enter='up')),
 steps(t('Мы'), t('И', 33), 'Как работает агент', [
    I('проход — следующий токен', 'hash', t('один', 22)),
    I('много проходов — предложение', 'layers', t('множество-множество')),
    I('reasoning — каждый шаг', 'brain', t('reasoning,', 29))]),
 st(t('И', 33), t('У', 39),
    A('card', i='message-circle-question', t='обсуждает сам с собой', x=CX, y=130, at=t('обсудить,'), enter='drop'),
    A('tx', t='Туда ли я иду?', sz=72, c='a', x=CX, y=330, at=t('иду.'), enter='pop')),
 st(t('У', 39), 99,
    A('pill', t='у самой LLM — интеллекта мало', c='r', x=CX, y=110, at=t('мало.', 44), enter='drop'),
    A('pill', t='+ reasoning, агентскость', x=CX, y=240, at=t('агентскости'), enter='up'),
    A('tx', t='интеллекта очень много', sz=72, c='a', x=CX, y=400, at=t('интеллекта', 52), enter='pop')),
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
        els = x.get('lines', []) + x.get('items', []) + x.get('actors', [])
        e0 = min(els, key=lambda e: e['at'])
        if e0['at'] - x['at'] > 1.5: e0['at'] = round(x['at'] + 0.3, 2)
    f = sc[0]; f['lines'][0]['at'] = min(f['lines'][0]['at'], 0.1)   # хук: первая строка сразу, без пустой панели
    s['scenes'] = sc
    s['sfx'] = [{'file': 'sfx_whoosh.wav', 'at': 0.0, 'vol': 0.35}] + [{'file': 'sfx_pop.wav', 'at': l['at'], 'vol': 0.35} for l in f['lines']]
    s['pv'] = [1.0] + [round((x['at'] + x['out']) / 2, 2) for x in sc[1:]] + [round(s['dur'] - 0.8, 2)]
    json.dump(s, open(sid + '.spec.json', 'w'), ensure_ascii=False, indent=1); OUT.append(s)
    print(sid, [(x['kind'], x['at'], x['out']) for x in sc])
json.dump(OUT, open('specs_motion.json', 'w'), ensure_ascii=False)
