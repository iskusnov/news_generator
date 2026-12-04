# План графики урока 15 (03.12.2026, «Трансформация команды: методы и практики», Даниил Пилипенко) — время исходника → list.json + gfx.json (nation_base.py)
# Раскладка frame3 (NB_SY=117): экран 1504×846 + колонка справа с живой камерой лектора (avo).
# Экран Zoom 1760×900 — та же геометрия, что 01.12: слайд слева (x 18–1421, y 63–808), окно камеры Zoom справа вне слайда —
# NB_SCROP=1422:800:9:50 вырезает слайд 16:9, плашка «Нэйшн» не нужна.
# Демонстрация 669,5–4568,5 с (NCC экрана с камерой avo по прокси 1 к/с); до неё (618,7–662,6) и после (4568,5–конец) — камера на весь кадр (NB_NSCROP=1600:900:80:0).
import json, base64
import numpy as np
W = '/home/claude/work/b1203/'
CH = json.load(open(W + 'chapters_src.json'))
LECT = 'Даниил Пилипенко'; ORG = 'SymbioWay'; NUM = '15'; ROLE = 'dev'; TOP = 117; TOPIC = 'Трансформация команды: методы и практики'
PHOTO = 'data:image/jpeg;base64,' + base64.b64encode(open(W + 'photo.jpg', 'rb').read()).decode()
DUR = 4651.4; T0 = 618.7; SHARE = (669.5, 4568.5)
PARTS = {'Часть 1. Способы внедрения изменений в командах': 'Часть 1 · Способы внедрения изменений',
         'Часть 2. Проблемы внедрения «снизу вверх»': 'Часть 2 · Проблемы «снизу вверх»',
         'Часть 3. Проблемы внедрения «сверху вниз»': 'Часть 3 · Проблемы «сверху вниз»',
         'Часть 4. Что мешает разработчикам использовать ИИ': 'Часть 4 · Что мешает использовать ИИ',
         'Часть 5. Рекомендации руководителям': 'Часть 5 · Рекомендации руководителям',
         'Часть 6. Связь с целями и результатами бизнеса': 'Часть 6 · Связь с целями бизнеса'}
L = []; G = {'frames': [], 'cards': [], 'qside': [], 'noshare': [[600.0, SHARE[0]], [SHARE[1], DUR + 20]]}
for i, c in enumerate(CH):
    a = 0 if i == 0 else c['t']; b = CH[i + 1]['t'] if i + 1 < len(CH) else DUR + 20
    f = f'gfx/fr_{c["n"].replace(".", "_")}.png'
    L.append({'out': W + f, 'spec': {'type': 'frame3', 'top': TOP, 'photo': PHOTO, 'lector': LECT, 'org': ORG, 'role': ROLE,
              'part': PARTS[c['part']], 'ch': c['n'], 'chTitle': c['title'], 'progress': round(max(0, c['t'] - T0) / (DUR - T0), 3)}})
    G['frames'].append([a, b, f])
L.append({'out': W + 'gfx/qside2.png', 'alpha': 1, 'spec': {'type': 'qside3', 'top': TOP}})
G['qside_png'] = 'gfx/qside2.png'
def card(cid, t, dur, spec, alpha=1, kind='overlay', png=None):
    f = png or f'gfx/{cid}.png'
    if not png: L.append({'out': W + f, 'alpha': alpha, 'spec': spec})
    G['cards'].append({'id': cid, 'from': t, 'to': t + dur, 'png': f, 'kind': kind})
P = json.load(open(W + 'participants.json'))
G['qside'] += [list(x) for x in P]
for cid, t, n, title, sub in [('part1', 618.7, 1, 'Способы внедрения изменений в командах', 'Два направления: сверху вниз и снизу вверх — и какое эффективнее'),
                              ('part2', 1006.5, 2, 'Проблемы внедрения «снизу вверх»', 'Каждый внедряет как хочет и умеет: нет системности и синергетического эффекта'),
                              ('part3', 1285.6, 3, 'Проблемы внедрения «сверху вниз»', 'Нет навыков — страхи, нет мотивации — сопротивление'),
                              ('part4', 2027.2, 4, 'Что мешает разработчикам использовать ИИ', 'Опрос 205 разработчиков: пять групп причин'),
                              ('part5', 3574.8, 5, 'Рекомендации руководителям', 'Инициатива снизу, обучение, токены с лимитом, обмен опытом и неудачами'),
                              ('part6', 3737.4, 6, 'Связь с целями и результатами бизнеса', 'Что нужно бизнесу, метрики и антиметрики внедрения ИИ')]:
    card(cid, t, 4.6, {'type': 'chapter', 'n': n, 'total': 6, 'title': title, 'sub': sub}, alpha=0, kind='chapter')
SIDE = [
 ('t_dir', 784.4, 'Термин', 'Сверху вниз и снизу вверх', 'Любые изменения в командах можно внедрять в двух направлениях: подсказывая команде решения или поддерживая решения, которые команда уже сама приняла.'),
 ('t_system', 1026.6, 'Термин', 'Несистемность', 'Каждый внедряет как хочет и умеет. Если нет системности, то нет управляемости, нет предсказуемости, нет масштабируемости.'),
 ('t_graph', 1720.6, 'Термин', 'Граф команд', 'Брать тех, кто владеет какими-то методиками, и соединять с теми, кто ими не владеет, — такой обмен знаниями устроить.'),
 ('t_gateway', 2333.0, 'Термин', 'Гейтвей', 'Специальные шлюзы, которые будут очищать данные.'),
 ('t_reviewer', 2975.7, 'Термин', 'Агент-ревьюер', 'Агент, который ревьюит код на логические ошибки, на безопасность; отдельный агент может ревьюить на качество кода.'),
 ('t_anti', 4466.5, 'Термин', 'Антиметрики', 'Например, использование токенов в единицу времени: плохо, когда их очень много или очень мало.'),
]
QUO = [
 ('q_comb', 909.5, 'Однозначно комбинированный вариант самый эффективный'),
 ('q_err', 1970.1, 'Ошибки будут, и это нормально'),
 ('q_human', 2883.0, 'ИИшка, она, в общем, работает в этом смысле как человек'),
 ('q_limit', 3647.4, 'Безлимит не даём, какой-то лимит на определённый период времени'),
 ('q_ask', 4043.6, 'Если вы общаетесь со своим руководством, обязательно спросите его, какие цели вообще у бизнеса'),
]
for cid, t, kind, term, text in SIDE: card(cid, t, 9, {'type': 'side', 'kind': kind, 'term': term, 'text': text})
for cid, t, text in QUO: card(cid, t, 8, {'type': 'side', 'kind': 'Цитата', 'text': text, 'who': LECT})
# тёмная плитка Zoom с именем студента: (1) в камере (avo тёмная) вне qside → qside;
# (2) без демонстрации экран показывает ту же плитку → вырезаем из noshare и закрываем окно экрана карточкой лектора (speakerbox)
_a = np.fromfile(W + 'avo.raw', np.uint8); _n = _a.size // (320 * 180); AM = _a[:_n * 320 * 180].reshape(_n, 180, 320).mean((1, 2))
_s = np.fromfile(W + 'scr.raw', np.uint8); _m = _s.size // (480 * 246); SV = _s[:_m * 480 * 246].reshape(_m, 246, 480)[:, :, 30:450].mean((1, 2))
def _runs(ts, gap=3, pad=0.7):
    R = []
    for t in sorted(ts):
        if R and t - R[-1][1] <= gap: R[-1][1] = t + 1
        else: R.append([t, t + 1])
    return [[a - pad, b + pad] for a, b in R]
_inn = lambda t, L: any(a <= t < b for a, b in L)
_dark = [t for t in range(int(T0), min(_n, int(DUR) + 1)) if AM[t] < 40]
_ns_t = [t for a, b in G['noshare'] for t in range(int(max(a, T0)) + 1, int(min(b, DUR)) + 1)]
_darkS = [t for t in _ns_t if t < _m and SV[t] < 40]   # экран без демонстрации: тёмная плитка участника
_badV = _runs(sorted(set([t for t in _dark if _inn(t, G['noshare'])] + _darkS)))
_bad = _runs([t for t in _dark if not _inn(t, G['qside']) and not _inn(t, G['noshare'])])
ns = []
for a, b in G['noshare']:
    cur = [[a, b]]
    for x, y in _badV:
        nxt = []
        for c, d in cur:
            if y <= c or x >= d: nxt.append([c, d]); continue
            if x > c: nxt.append([c, x])
            if y < d: nxt.append([y, d])
        cur = nxt
    ns += [iv for iv in cur if iv[1] - iv[0] > 6.0]
G['noshare'] = ns
for a, b in _bad + _badV: G['qside'].append([a, b])
L.append({'out': W + 'gfx/nsbox2.png', 'alpha': 1, 'spec': {'type': 'speakerbox', 'top': TOP, 'photo': PHOTO, 'lector': LECT, 'org': ORG, 'role': ROLE, 'num': NUM, 'title': TOPIC}})
# окно экрана без демонстрации (после конца демонстрации), не занятое полноэкранной камерой, закрываем карточкой лектора
_scr = []; _p = SHARE[1]
for a, b in [x for x in ns if x[0] >= SHARE[1] - 1] + [[DUR + 20, DUR + 20]]:
    if a - _p > 0.3: _scr.append([_p, a])
    _p = b
for a, b in _scr: card(f'ns{a:.0f}', a - 0.5, b - a + 1.0, None, png='gfx/nsbox2.png')
print('screen-cover', _scr, '; cam-fix', _bad, '; noshare-fix', _badV)
L.append({'out': W + 'gfx/end2.png', 'spec': {'type': 'end', 'num': NUM, 'topic': TOPIC, 'title': 'До встречи на следующем уроке',
          'text': 'Домашнего задания на этом уроке не было. Текстовая версия урока, шпаргалка и файл для нейросети — на странице урока.'}})
G.update({'intro_mp4': 'gfx/intro2.mp4', 'intro': 'gfx/end2.png', 'end': 'gfx/end2.png'})
json.dump(L, open(W + 'list.json', 'w'), ensure_ascii=False)
json.dump(G, open(W + 'gfx.json', 'w'), ensure_ascii=False, indent=1)
print(len(L), 'кадров;', len(G['cards']), 'плашек;', len(G['qside']), 'вопросов; noshare', [[round(a,1), round(b,1)] for a, b in G['noshare']])
