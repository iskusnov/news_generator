# План графики урока 13 (01.12.2026, «Карьерный трек и трансформация профессии разработчика», Даниил Пилипенко) — время исходника → list.json + gfx.json (nation_base.py)
# Раскладка frame3 (NB_SY=117): экран 1504×846 + колонка справа с живой камерой лектора (avo).
# Экран Zoom 1760×900: слайд слева (x 18–1421, y 63–808), окно камеры Zoom справа вне слайда (x 1440–1760, y 0–180) —
# NB_SCROP=1422:800:9:50 вырезает слайд 16:9, окно Zoom в кадр не попадает, плашка «Нэйшн» не нужна.
# Демонстрация 478–2653 с (детект по прокси экрана); после — вопросы без демонстрации: noshare (видео активного спикера, NB_NSCROP=1600:900:80:0).
import json, base64, re
import numpy as np
W = '/home/claude/work/b1201/'
CH = json.load(open(W + 'chapters_src.json'))
LECT = 'Даниил Пилипенко'; ORG = 'SymbioWay'; NUM = '13'; ROLE = 'dev'; TOP = 117; TOPIC = 'Карьерный трек и трансформация профессии разработчика'
PHOTO = 'data:image/jpeg;base64,' + base64.b64encode(open(W + 'photo.jpg', 'rb').read()).decode()
DUR = 3814.4; T0 = 496.6; SHARE = (478.0, 2652.6)
PARTS = {'Часть 1. Текущее состояние рынка IT': 'Часть 1 · Рынок IT', 'Часть 2. Избыток и дефицит кадров': 'Часть 2 · Избыток и дефицит',
         'Часть 3. Сдвиг грейдов': 'Часть 3 · Сдвиг грейдов', 'Часть 4. Как оставаться на плаву': 'Часть 4 · Как оставаться на плаву',
         'Часть 5. Вопросы и ответы': 'Часть 5 · Вопросы и ответы'}
L = []; G = {'frames': [], 'cards': [], 'qside': [], 'noshare': [[SHARE[1], DUR + 20]]}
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
# реплики участников (по .vtt, все не-лектор) — «Вопрос из зала» на камере
P = json.load(open(W + 'participants.json'))
G['qside'] += [list(x) for x in P]
for cid, t, n, title, sub in [('part1', 496.6, 1, 'Текущее состояние рынка IT', 'Вакансии и резюме за 12 лет по данным HeadHunter, рынок США, прогноз Всемирного экономического форума'),
                              ('part2', 1491.8, 2, 'Избыток и дефицит кадров', 'Дефицит в разных сферах разный и зависит от уровня специалиста'),
                              ('part3', 1698.3, 3, 'Сдвиг грейдов', 'Как менялись границы junior, middle и senior по стажу'),
                              ('part4', 1969.6, 4, 'Как оставаться на плаву', 'Кругозор, глубина знаний, инженер, управляющий ИИ-инструментами, продуктовое мышление'),
                              ('part5', 2650.7, 5, 'Вопросы и ответы', 'Переход в разработку, собеседования, пузырь ИИ, поиск работы, когнитивная нагрузка')]:
    card(cid, t, 4.6, {'type': 'chapter', 'n': n, 'total': 5, 'title': title, 'sub': sub}, alpha=0, kind='chapter')
SIDE = [
 ('t_deficit', 667.8, 'Термин', 'Дефицит кадров', 'Количество вакансий больше, чем количество резюме. На 40% — это означает достаточно серьёзный дефицит кадров.'),
 ('t_grade', 1706.1, 'Термин', 'Грейд по стажу', 'Рекрутеры и HR-ы любят по длительности опыта определять грейд человека. Понятно, что это не очень правильная методика.'),
 ('t_spec', 2309.5, 'Термин', 'Спецификация', 'Детальное, формальное, структурированное, систематизированное описание всего, что нам важно в той или иной системе.'),
 ('t_context', 2325.7, 'Термин', 'Экономия контекста', 'Чем меньшее количество контекста мы используем, тем точнее мы получаем результат.'),
 ('t_qss', 2453.7, 'Термин', 'Качество · скорость · стоимость', 'Из трёх параметров — качества, скорости и стоимости — можно выбрать только два.'),
]
QUO = [
 ('q_prof', 1448.6, 'Меняется профессия, но нет такого, что разработчики стали не нужны'),
 ('q_engineers', 2235.1, 'Вы становитесь инженерами сейчас, которые управляют инструментами'),
 ('q_cheat', 2910.6, 'Пусть списывают, как раз мы адаптируем собеседование под списывание'),
]
for cid, t, kind, term, text in SIDE: card(cid, t, 9, {'type': 'side', 'kind': kind, 'term': term, 'text': text})
for cid, t, text in QUO: card(cid, t, 8, {'type': 'side', 'kind': 'Цитата', 'text': text, 'who': LECT})
# 25.11 QA: тёмная плитка Zoom с именем студента — (1) в камере (avo тёмная, m<40) вне qside → qside;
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
_darkS = [t for t in range(int(SHARE[1]) + 1, min(_m, int(DUR) + 1)) if SV[t] < 40]   # экран без демонстрации: тёмная плитка участника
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
    ns += [iv for iv in cur if iv[1] - iv[0] > 6.0]   # короткие (<6 с) окна полноэкранной камеры между репликами участников не ставим — без мигания
G['noshare'] = ns
for a, b in _bad + _badV: G['qside'].append([a, b])
L.append({'out': W + 'gfx/nsbox2.png', 'alpha': 1, 'spec': {'type': 'speakerbox', 'top': TOP, 'photo': PHOTO, 'lector': LECT, 'org': ORG, 'role': ROLE, 'num': NUM, 'title': TOPIC}})
# окно экрана без демонстрации, не занятое полноэкранной камерой, закрываем карточкой лектора (дополнение noshare до конца урока)
_scr = []; _p = SHARE[1]
for a, b in ns + [[DUR + 20, DUR + 20]]:
    if a - _p > 0.3: _scr.append([_p, a])
    _p = b
for a, b in _scr: card(f'ns{a:.0f}', a - 0.5, b - a + 1.0, None, png='gfx/nsbox2.png')   # 0,5 с запаса: проявление идёт поверх полноэкранной камеры лектора
print('screen-cover', len(_scr), round(sum(b - a for a, b in _scr)), 's; cam-fix', len(_bad), '; noshare-fix', len(_badV))
L.append({'out': W + 'gfx/end2.png', 'spec': {'type': 'end', 'num': NUM, 'topic': TOPIC, 'title': 'До встречи на следующем уроке',
          'text': 'Домашнего задания на этом уроке не было. Текстовая версия урока, шпаргалка и файл для нейросети — на странице урока.'}})
G.update({'intro_mp4': 'gfx/intro2.mp4', 'intro': 'gfx/end2.png', 'end': 'gfx/end2.png'})
json.dump(L, open(W + 'list.json', 'w'), ensure_ascii=False)
json.dump(G, open(W + 'gfx.json', 'w'), ensure_ascii=False, indent=1)
print(len(L), 'кадров;', len(G['cards']), 'плашек;', len(G['qside']), 'вопросов; noshare', [[round(a,1), round(b,1)] for a, b in G['noshare']])
