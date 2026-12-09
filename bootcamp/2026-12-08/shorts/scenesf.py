# Моушн-сцены шортсов урока 15 (08.12, практикум: Pi-агент, локальные модели, роутинг; Николай Барышников): тексты — только из сказанного лектором; время — по словам субтитров.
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



sid = 's01_zhelezo'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вообще'), [L('Модельку можно', t('модельку'), 2), L('запустить', t('запустить'), 2), L('и на телефоне', t('телефоне.'), 2, ['телефоне'])]),
 st(t('Вообще'), t('Если'),
    A('tx', t='вообще не обязательно', sz=62, c='a', x=CX, y=90, at=t('обязательно.'), enter='pop'),
    A('card', i='hourglass', t='просто будет тупить', x=CX, y=210, at=t('тупить.'), enter='up'),
    A('pill', t='у меня же GPU сгорело', c='r', x=CX, y=320, at=t('сгорело.'), enter='up'),
    A('pill', t='карты — бешеных денег, космос', c='w', x=CX, y=420, at=t('бешеных'), enter='up'),
    A('pill', t='оперативка — очень дорого', c='w', x=CX, y=520, at=t('оперативка'), enter='up')),
 st(t('Если'), t('И', 35.5),
    A('ic', i='brain', c='a', t='жажда запустить модель побольше', z=140, x=CX, y=120, at=t('жажда'), bob=5),
    A('tx', t='много маленьких вариантов', sz=60, c='a', x=CX, y=330, at=t('маленьких'), enter='pop'),
    A('pill', t='для RAG', c='w', x=200, y=470, at=t('RAG'), enter='up'),
    A('pill', t='для ризонинга', c='w', x=520, y=470, at=t('ризонинга'), enter='up'),
    A('pill', t='decision-модель', c='w', x=860, y=470, at=t('decision'), enter='up')),
 st(t('И', 35.5), t('Так', 43),
    A('ic', i='repeat', c='a', t='много обращений в эту модель', z=140, x=CX, y=120, at=t('обращений'), bob=5),
    A('tx', t='дешевле — в облаке', sz=72, c='a', x=CX, y=360, at=t('облаке,'), enter='slam'),
    A('pill', t='гораздо дешевле', c='w', x=CX, y=490, at=t('гораздо'), enter='up')),
 steps(t('Так', 43), 99, 'Железо — смотря для чего', [
    I('есть обоснование — можно', 'circle-check', t('обоснование,')),
    I('обычно — на обычном компе', 'monitor', t('обычном')),
    I('вопрос терпения', 'hourglass', t('терпения'))]),
]
sid = 's02_decision'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вот'), [L('Отдельная модель —', t('отдельная'), 2), L('классификатор:', t('классификатор,'), 2, ['классификатор:']), L('какую модель вызвать', t('какую'), 3)]),
 st(t('Вот'), t('И', 10.5),
    A('ic', i='brain-circuit', c='a', t='decision-модель', z=150, x=CX, y=130, at=t('decision'), bob=5),
    A('tx', t='4 гига', sz=96, c='a', x=CX, y=350, at=t('4'), enter='slam'),
    A('pill', t='помогает при классификации запросов', c='w', x=CX, y=490, at=t('классификации'), enter='up')),
 {"kind": "nodes", "at": t('И', 10.5), "out": t('И', 25.5),
  "nodes": [{"t": "каждый запрос", "i": "message-square", "x": 250, "y": 160, "at": t('каждый')},
            {"t": "decision-модель", "i": "brain-circuit", "x": 830, "y": 160, "at": t('каждый') + 0.3},
            {"t": "облачные модели", "i": "cloud-sun", "x": 250, "y": 480, "at": t('облачные')},
            {"t": "локальная модель", "i": "cpu", "x": 830, "y": 480, "at": t('локальную')}],
  "links": [{"a": 0, "b": 1, "at": t('каждый') + 0.5, "dot": t('каждый') + 0.8},
            {"a": 1, "b": 2, "at": t('принимает'), "dot": t('принимает') + 0.3},
            {"a": 1, "b": 3, "at": t('решение'), "dot": t('решение') + 0.3}]},
 st(t('И', 25.5), t('Слушай,'),
    A('ic', i='gauge', c='a', t='супер оптимизирует весь pipeline', z=140, x=CX, y=120, at=t('pipeline', 20) if False else t('И', 25.5) + 0.1, bob=5),
    A('card', i='brain-circuit', t='маленькая моделька', x=CX, y=360, at=t('маленькая', 26), enter='up'),
    A('pill', t='какую модель отправить', c='w', x=CX, y=480, at=t('отправить.'), enter='up')),
 st(t('Слушай,'), 99,
    A('tx', t='честный ответ', sz=64, c='a', x=CX, y=90, at=t('честный'), enter='pop'),
    A('card', i='bot', t='внутри тоже LLM-ка', x=CX, y=210, at=t('LLM-ка.'), enter='up'),
    A('pill', t='как её обучали — не знаю', c='w', x=CX, y=320, at=t('обучали,'), enter='up'),
    A('card', i='chart-bar', t='посмотрел бенчи: кто лучше справляется', c='g', x=CX, y=450, at=t('бенчи'), enter='up')),
]
sid = 's03_routing'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Как'), [L('40% прироста', t('40%'), 2, ['40%']), L('за счёт роутинга', t('роутинг'), 2), L('клиент не заметил', t('Клиент'), 2)]),
 {"kind": "nodes", "at": t('Как'), "out": t('Штука'),
  "nodes": [{"t": "Pi", "i": "bot", "x": 250, "y": 160, "at": t('Pi,')},
            {"t": "LiteLLM — прокси", "i": "route", "x": 830, "y": 160, "at": t('LiteLLM,')},
            {"t": "локальная", "i": "cpu", "x": 250, "y": 480, "at": t('локальное,')},
            {"t": "облако", "i": "cloud-sun", "x": 830, "y": 480, "at": t('облако.')}],
  "links": [{"a": 0, "b": 1, "at": t('LiteLLM,') + 0.3, "dot": t('отправляет')},
            {"a": 1, "b": 2, "at": t('локальное,') + 0.2, "dot": t('решение,')},
            {"a": 1, "b": 3, "at": t('облако.') + 0.2, "dot": t('решение,') + 0.3}]},
 st(t('Штука'), t('Вот', 46),
    A('ic', i='route', c='a', t='LiteLLM', z=140, x=CX, y=110, at=t('Штука'), bob=5),
    A('card', i='lightbulb', t='очень хорошая идея', x=CX, y=310, at=t('хорошая'), enter='up'),
    A('pill', t='маршрутизация запросов в LLM-ку', c='w', x=CX, y=410, at=t('маршрутизации'), enter='up'),
    A('tx', t='30–40% эффективности', sz=64, c='a', x=CX, y=520, at=t('30-40'), enter='slam')),
 st(t('Вот', 46), t('То', 52.5),
    A('card', i='target', t='модельку правильно выбираешь', x=CX, y=140, at=t('правильно'), enter='up'),
    A('tx', t='экономия колоссальная', sz=70, c='a', x=CX, y=360, at=t('колоссальная.'), enter='slam')),
 steps(t('То', 52.5), 99, 'Не всегда в большую модель', [
    I('большая — когда надо', 'brain', t('действительно')),
    I('иногда — API, практически бесплатная', 'banknote', t('API,'))]),
]
sid = 's04_dynamo'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Смотри,'), [L('Два месяца', t('Два'), 2), L('в феврале — Dynamo', t('феврале'), 2, ['Dynamo']), L('Убийца.', t('Убийца.'), 2, ['Убийца'])]),
 st(t('Смотри,'), t('Вот', 8.5),
    A('ic', i='cpu', c='a', t='во-первых, vLLM — круто', z=140, x=CX, y=130, at=t('vLLM'), bob=5),
    A('tx', t='во-вторых, Dynamo', sz=80, c='a', x=CX, y=400, at=t('Dynamo.', 6), enter='slam')),
 st(t('Вот', 8.5), t('Это', 20),
    A('card', i='hammer', t='своя платформа под inference', x=CX, y=110, at=t('платформу'), enter='drop'),
    A('tx', t='два месяца', sz=90, c='a', x=CX, y=270, at=t('два', 14), enter='slam'),
    A('pill', t='в феврале вышел Dynamo', c='w', x=CX, y=410, at=t('феврале', 15), enter='up'),
    A('card', i='circle-x', t='Убийца', c='r', x=CX, y=520, at=t('Убийца.', 17), enter='up')),
 steps(t('Это', 20), t('Вот', 42), 'Dynamo', [
    I('платформа для инференсов', 'server', t('платформа')),
    I('довольно просто ставится', 'wrench', t('ставится.')),
    I('крутой inference в компании', 'building-2', t('компании,')),
    I('можно управлять', 'gauge', t('управлять.'))]),
 st(t('Вот', 42), 99,
    A('ic', i='rocket', c='a', t='мы на ней всё и строим', z=160, x=CX, y=180, at=t('строим.'), bob=5)),
]
sid = 's05_pereproshit'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вот'), [L('Не контролируешь', t('контролируешь'), 2), L('модели —', t('модели,'), 2), L('чуть выше среднего', t('чуть'), 2, ['среднего'])]),
 st(t('Вот'), t('Поэтому'),
    A('ic', i='package', c='a', t='сами разворачивают модельку', z=140, x=CX, y=120, at=t('разворачивают,'), bob=5),
    A('card', i='ban', t='сильно не доверяю', c='r', x=CX, y=360, at=t('доверяю.'), enter='up'),
    A('pill', t='я в Pi работаю всегда', c='w', x=CX, y=480, at=t('работаю'), enter='up')),
 st(t('Поэтому'), t('Потому', 37),
    A('card', i='code', t='DeepSeek harness — супер открытый', x=CX, y=90, at=t('DeepSeek'), enter='drop'),
    A('pill', t='можно руками поправить', c='w', x=CX, y=200, at=t('руками'), enter='up'),
    A('pill', t='модельки через приложение — не стал бы', c='r', x=CX, y=310, at=t('приложение'), enter='up'),
    A('tx', t='больше контроля', sz=70, c='a', x=CX, y=450, at=t('контроля,'), enter='slam')),
 st(t('Потому', 37), t('И', 50.5),
    A('ic', i='brain', c='a', t='мозги Pi можно перепрошить', z=150, x=CX, y=130, at=t('мозги'), bob=5),
    A('pill', t='небольшие extension', c='w', x=CX, y=420, at=t('небольшие'), enter='up')),
 st(t('И', 50.5), 99,
    A('pill', t='«Весь системный промпт ты напиши…»', c='w', x=CX, y=130, at=t('промпт'), enter='drop'),
    A('pill', t='и он это сделает', c='g', x=CX, y=260, at=t('сделает.'), enter='up'),
    A('tx', t='играть на качестве', sz=72, c='a', x=CX, y=420, at=t('играть'), enter='slam')),
]
sid = 's06_subagenty'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Все'), [L('«Запусти сабагентов', t('«Запусти'), 2), L('асинхронно,', t('асинхронно,'), 2), L('выполни 30 параллельно»', t('выполни'), 3, ['30'])]),
 st(t('Все'), t('Сабагенты'),
    A('ic', i='puzzle', c='a', t='экстеншены', z=150, x=CX, y=130, at=t('экстеншены.'), bob=5),
    A('pill', t='компоненты можно перезаписывать', c='w', x=CX, y=380, at=t('перезаписывать'), enter='up'),
    A('card', i='code', t='напрямую к API и SDK Pi', x=CX, y=490, at=t('SDK'), enter='up')),
 st(t('Сабагенты'), t('И', 42.5),
    A('tx', t='Сабагенты', sz=90, c='a', x=CX, y=90, at=t('Сабагенты'), enter='slam'),
    A('pill', t='потрясающая штука в Pi', c='w', x=CX, y=210, at=t('потрясающая'), enter='up'),
    A('card', i='users', t='куча готовых агентов', x=CX, y=330, at=t('готовых'), enter='up'),
    A('card', i='workflow', t='внутри есть сценарии', x=CX, y=450, at=t('сценарии.'), enter='up')),
 st(t('И', 42.5), 99,
    A('ic', i='message-circle', c='a', t='прекрасно понимает', z=140, x=CX, y=120, at=t('прекрасно'), bob=5),
    A('card', i='network', t='мультиагентные сценарии', x=CX, y=360, at=t('мультиагентные,'), enter='up'),
    A('pill', t='просто описываешь, какой нужен', c='w', x=CX, y=480, at=t('описываешь,'), enter='up')),
]
sid = 's07_poisk'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вообще,'), [L('Поиск должен', t('Поэтому'), 2), L('всегда быть', t('всегда'), 2), L('суперский', t('суперский.'), 2, ['суперский'])]),
 st(t('Вообще,'), t('Но'),
    A('ic', i='scan-search', c='a', t='задача Research — много подзадач', z=140, x=CX, y=110, at=t('Research,'), bob=5),
    A('pill', t='как ищем контент в интернете', c='w', x=CX, y=340, at=t('ищем'), enter='up'),
    A('pill', t='как его извлекаем', c='w', x=CX, y=440, at=t('извлекаем,'), enter='up'),
    A('pill', t='как ориентируемся в своём пространстве', c='w', x=CX, y=540, at=t('ориентироваться'), enter='up')),
 st(t('Но'), t('И', 25.5),
    A('tx', t='поиск', sz=110, c='a', x=CX, y=130, at=t('поиск.', 19), enter='slam'),
    A('pill', t='должен всегда быть суперский', c='w', x=CX, y=300, at=t('суперский.', 21), enter='up'),
    A('card', i='link', t='подключать через API', x=CX, y=420, at=t('API'), enter='up')),
 st(t('И', 25.5), t('Состояние'),
    A('ic', i='crown', c='a', t='моделька, лучшая в бенчмарках', z=140, x=CX, y=120, at=t('лучшая'), bob=5),
    A('pill', t='можно запустить локально', c='w', x=CX, y=380, at=t('локально'), enter='up'),
    A('pill', t='не обязательно', x=CX, y=480, at=t('обязательно.'), enter='up')),
 st(t('Состояние'), 99,
    A('ic', i='history', c='a', t='долговременная память', z=140, x=CX, y=120, at=t('долговременная'), bob=5),
    A('pill', t='отдельный компонент, отдельная моделька', c='w', x=CX, y=370, at=t('компонент,'), enter='up'),
    A('pill', t='сам управляет своей памятью', c='w', x=CX, y=490, at=t('управлял'), enter='up')),
]
sid = 's08_vybor'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Вообще'), [L('Не заморачиваться —', t('заморачиваться,'), 2), L('брать самую верхнюю', t('брать'), 2, ['верхнюю']), L('и запускать', t('запускать.'), 2)]),
 st(t('Вообще'), t('Это', 21),
    A('ic', i='chart-bar', c='a', t='LLM Leaderboard', z=140, x=CX, y=110, at=t('LLM'), bob=5),
    A('pill', t='OpenRouter', c='w', x=200, y=360, at=t('OpenRouter,'), enter='up'),
    A('pill', t='Hugging Face', c='w', x=540, y=360, at=t('HuggingFace'), enter='up'),
    A('pill', t='Arena', c='w', x=860, y=360, at=t('Arena'), enter='up'),
    A('card', i='gauge', t='частые бенчмарки', x=CX, y=480, at=t('бенчмарки,'), enter='up')),
 steps(t('Это', 21), t('То', 38), 'Начинаем с популярности', [
    I('пока не знаем, что за модель', 'circle-help', t('знаем,')),
    I('страничка на Hugging Face', 'book-open', t('страничку,')),
    I('для чего эта модель', 'target', t('чего', 36))]),
 st(t('То', 38), t('То', 48),
    A('card', i='triangle-alert', t='недостаточно просто запустить', c='r', x=CX, y=110, at=t('недостаточно'), enter='drop'),
    A('tx', t='квантование', sz=96, c='a', x=CX, y=290, at=t('квантование'), enter='slam'),
    A('pill', t='чтобы влезла как надо', c='w', x=CX, y=440, at=t('влезла'), enter='up')),
 st(t('То', 48), 99,
    A('tx', t='каждая моделька уникальна', sz=60, c='a', x=CX, y=200, at=t('уникальна'), enter='pop')),
]
sid = 's09_vektory'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Абсолютно'), [L('Все модели', t('Все'), 2), L('это делают.', t('делают.'), 2), L('Вообще все.', t('Вообще'), 2, ['все.'])]),
 st(t('Абсолютно'), t('И', 25),
    A('tx', t='мультимодальная', sz=76, c='a', x=CX, y=90, at=t('Мультимодальная'), enter='slam'),
    A('pill', t='текст', c='w', x=200, y=250, at=t('текст,'), enter='up'),
    A('pill', t='картинка', c='w', x=540, y=250, at=t('картинка,'), enter='up'),
    A('pill', t='аудио', c='w', x=860, y=250, at=t('аудио.'), enter='up'),
    A('card', i='layers', t='не только текст, но и картинки', x=CX, y=420, at=t('картинки'), enter='up')),
 st(t('И', 25), t('И', 37),
    A('ic', i='users', c='a', t='MoE-модели', z=140, x=CX, y=110, at=t('MoE,'), bob=5),
    A('card', i='brain-circuit', t='отдельные эксперты', x=CX, y=360, at=t('эксперты,'), enter='up'),
    A('pill', t='много всяких экспертиз', c='w', x=CX, y=480, at=t('экспертиз'), enter='up')),
 st(t('И', 37), t('Одно'),
    A('tx', t='мультимодальная', sz=76, x=CX, y=130, at=t('мультимодальная,', 37), enter='pop'),
    A('pill', t='другая архитектура', c='a', x=CX, y=320, at=t('другая'), enter='up')),
 st(t('Одно'), 99,
    A('tx', t='одно другому не противоречит', sz=54, c='a', x=CX, y=130, at=t('Одно'), enter='pop'),
    A('card', i='binary', t='все работают через вектор', x=CX, y=330, at=t('вектор'), enter='up')),
]
sid = 's10_kukbuk'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Я'), [L('Зайти в папку,', t('папку,'), 2), L('запустить агента:', t('запустить'), 2), L('«Проанализируй cookbook»', t('«Проанализируй'), 3, ['cookbook»'])]),
 st(t('Я'), t('В', 16),
    A('ic', i='message-square', c='a', t='почитал ваши отзывы', z=140, x=CX, y=120, at=t('отзывы,'), bob=5),
    A('card', i='refresh-cw', t='совсем другой формат урока', x=CX, y=380, at=t('совсем'), enter='up')),
 st(t('В', 16), t('Я', 24),
    A('ic', i='package', c='a', t='архив', z=140, x=CX, y=110, at=t('архив.'), bob=5),
    A('card', i='file-text', t='все документы, чтобы развернуть окружение', x=CX, y=360, at=t('документы,'), enter='up'),
    A('pill', t='точно такое же, как у меня', c='w', x=CX, y=480, at=t('меня.', 20), enter='up')),
 steps(t('Я', 24), t('И', 37.5), 'Всё есть в архиве', [
    I('Pi-агент', 'bot', t('Pi-агента,')),
    I('локальные и decision-модели', 'cpu', t('локальные')),
    I('поиск и роутинг', 'route', t('поиск,')),
    I('запуск модели локально', 'server', t('локально,'))]),
 st(t('И', 37.5), 99,
    A('card', i='list-ordered', t='в агенте постепенно выполняете этапы', x=CX, y=120, at=t('постепенно'), enter='drop'),
    A('tx', t='чтобы вы сами могли это сделать', sz=50, c='a', x=CX, y=330, at=t('сами', 47), enter='pop')),
]
sid = 's12_vesa'; t = lambda p, a=0: T(sid, p, a)
S[sid] = [
 kin(0, t('Да,'), [L('Бывают —', t('Бывают'), 2), L('качаются сутками', t('качаются'), 2, ['сутками'])]),
 st(t('Да,'), t('Hugging'),
    A('ic', i='package', c='a', t='там лежат веса', z=140, x=CX, y=110, at=t('веса.'), bob=5),
    A('card', i='binary', t='просто большой бинарник', x=CX, y=330, at=t('бинарник,'), enter='up'),
    A('pill', t='количество весов и связей', c='w', x=CX, y=440, at=t('связей,'), enter='up'),
    A('pill', t='больше модель — больше размер', c='w', x=CX, y=540, at=t('размеру'), enter='up')),
 st(t('Hugging'), t('И', 39),
    A('ic', i='book-open', c='a', t='Hugging Face', z=140, x=CX, y=110, at=t('Hugging'), bob=5),
    A('pill', t='репозиторий всех моделей', c='w', x=CX, y=330, at=t('репозиторий'), enter='up'),
    A('pill', t='как запустить, ошибки', c='w', x=CX, y=430, at=t('запустить,'), enter='up'),
    A('pill', t='квантизация, как использовать', c='w', x=CX, y=530, at=t('квантизация'), enter='up')),
 st(t('И', 39), 99,
    A('card', i='file-search', t='читать описание модели', x=CX, y=100, at=t('описание'), enter='drop'),
    A('pill', t='эксперты внутри разные', c='w', x=CX, y=220, at=t('эксперты'), enter='up'),
    A('pill', t='как влияет квантизация', c='w', x=CX, y=320, at=t('влияет,'), enter='up'),
    A('tx', t='много полезной инфы', sz=64, c='a', x=CX, y=460, at=t('полезной'), enter='slam')),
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
