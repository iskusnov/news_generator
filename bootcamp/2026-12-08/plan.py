# План графики урока 15 (08.12.2026, «Landscape инструментов AI native разработчика» по анонсу; первая версия — «16 · Практикум: Pi Agent Engineering», Николай Барышников) — время исходника → list.json + gfx.json (nation_base.py)
# Раскладка frame3 (NB_SY=117): экран 1504×846 + колонка справа с живой камерой лектора (avo).
# Экран Zoom 2560×1440 (16:9, без кропа): рабочий стол лектора целиком. Демонстрации идут кусками (лектор, потом участники),
# между ними Zoom пишет на экран активного спикера: камеру лектора (→ полноэкранная камера, noshare) или плитку участника с именем
# (→ окно экрана закрыто карточкой лектора speakerbox через G['slides'], без мигания).
# Имена студентов в демонстрации закрыты плашками (G['slides'], png 1920×1080 с прозрачным фоном):
#  плавающее окно Zoom с плиткой участника (детект по чёрной шапке окна на прокси, panel.json), уведомление «… raised hand» (toast.json),
#  окно Zoom с галереей (лектор случайно показывал Zoom, 6289–6387 → speakerbox), имя пользователя в заголовке окна у участников.
import json, base64, bisect
import numpy as np
W = '/home/claude/work/b1208/'
CH = json.load(open(W + 'chapters_src.json'))
LECT = 'Николай Барышников'; ORG = 'AI-архитектор · ex-Yandex Cloud'; NUM = '15'; ROLE = 'dev'; TOP = 117
TOPIC = 'Landscape инструментов AI native разработчика'
PHOTO = 'data:image/jpeg;base64,' + base64.b64encode(open(W + 'photo.jpg', 'rb').read()).decode()
T0 = 1379.8; DUR = 9321.8
PSHORT = ['Новый формат: кукбук', 'Карта стека Pi', 'Модели: где взять и запустить', 'Роутинг и Pi как harness', 'Как выбрать модель', 'Langfuse и MCP']
PARTS = {c['part']: f"Часть {c['part'][6]} · {PSHORT[int(c['part'][6]) - 1]}" for c in CH}
SC = 1504 / 2560; SX, SY = 32, TOP
def box(x0, y0, x1, y1):  # координаты экрана 2560×1440 → кадр 1920×1080
    return dict(x=round(SX + x0 * SC), y=round(SY + y0 * SC), w=round((x1 - x0) * SC), h=round((y1 - y0) * SC))

L = []; G = {'frames': [], 'cards': [], 'qside': [], 'noshare': [], 'slides': []}
for i, c in enumerate(CH):
    a = 0 if i == 0 else c['t']; b = CH[i + 1]['t'] if i + 1 < len(CH) else DUR + 20
    f = f'gfx/fr_{c["n"].replace(".", "_")}.png'
    L.append({'out': W + f, 'spec': {'type': 'frame3', 'top': TOP, 'photo': PHOTO, 'lector': LECT, 'org': ORG, 'role': ROLE,
              'part': PARTS[c['part']], 'ch': c['n'], 'chTitle': c['title'], 'progress': round(max(0, c['t'] - T0) / (DUR - T0), 3)}})
    G['frames'].append([a, b, f])
L.append({'out': W + 'gfx/qside.png', 'alpha': 1, 'spec': {'type': 'qside3', 'top': TOP, 'label': 'Из зала', 'sub': 'Участник потока'}})
G['qside_png'] = 'gfx/qside.png'
L.append({'out': W + 'gfx/camoff.png', 'alpha': 1, 'spec': {'type': 'camph', 'top': TOP, 'photo': PHOTO, 'role': ROLE}})
G['camoff_png'] = 'gfx/camoff.png'

def card(cid, t, dur, spec, alpha=1, kind='overlay', png=None):
    f = png or f'gfx/{cid}.png'
    if not png: L.append({'out': W + f, 'alpha': alpha, 'spec': spec})
    G['cards'].append({'id': cid, 'from': t, 'to': t + dur, 'png': f, 'kind': kind})

def runs(ts, gap=2, pad=0.5):
    R = []
    for t in sorted(ts):
        if R and t - R[-1][1] <= gap: R[-1][1] = t + 1
        else: R.append([t, t + 1])
    return [[a - pad, b + pad] for a, b in R]
def merge(iv, gap=0.0):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1] + gap: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
def sub(iv, cut):
    res = []
    for a, b in iv:
        cur = [[a, b]]
        for x, y in cut:
            nxt = []
            for c, d in cur:
                if y <= c or x >= d: nxt.append([c, d]); continue
                if x > c: nxt.append([c, x])
                if y < d: nxt.append([y, d])
            cur = nxt
        res += cur
    return res
inn = lambda t, iv: any(a <= t < b for a, b in iv)

# --- состояние экрана по прокси (1 к/с): L — камера лектора на весь экран, T — плитка участника, S — демонстрация
F = json.load(open(W + 'feat.json')); CL = json.load(open(W + 'cls.json'))
AM = [f[4] for f in F]
SHARE = merge([[a, b] for a, b, c in [(t, t + 1, CL[t]) for t in range(len(CL))] if c == 'S'], gap=3)
SHARE = [[a, b] for a, b in SHARE if b - a >= 4]
# полноэкранная камера: L и камера лектора не тёмная, отрезки ≥ 6 с
Lsec = [t for t in range(int(T0), int(DUR) + 1) if CL[t] == 'L' and AM[t] >= 40 and not inn(t, SHARE)]
NS = [iv for iv in runs(Lsec, gap=1, pad=0.0) if iv[1] - iv[0] >= 6]
G['noshare'] = [[round(a, 1), round(b, 1)] for a, b in NS]
# нет демонстрации и нет полноэкранной камеры → окно экрана закрыто карточкой лектора
NOSH = sub([[T0 - 5, DUR + 20]], SHARE)
BOX = [iv for iv in sub(NOSH, NS) if iv[1] - iv[0] > 0.3]
ZOOMWIN = [[6288.5, 6387.0]]   # лектор показывал окно Zoom с галереей участников
L.append({'out': W + 'gfx/nsbox2.png', 'alpha': 1, 'spec': {'type': 'speakerbox', 'top': TOP, 'photo': PHOTO, 'lector': LECT, 'org': ORG, 'role': ROLE, 'num': NUM, 'title': TOPIC}})
for a, b in merge(BOX + ZOOMWIN, gap=0.2): G['slides'].append([round(a, 2), round(b, 2), 'gfx/nsbox2.png'])

# --- плашки поверх имён в демонстрации
P = json.load(open(W + 'panel.json'))
pan = {}
for t, v in P.items():
    x, y = v[0][:2]; key = 'pan_top' if y < 90 else 'pan_mid'; pan.setdefault(key, []).append(int(t))
PANBOX = {'pan_top': box(2236, 186, 2552, 418), 'pan_mid': box(2216, 724, 2548, 960)}
for key, ts in pan.items():
    L.append({'out': W + f'gfx/{key}.png', 'alpha': 1, 'spec': dict(type='plate', **PANBOX[key])})
    for a, b in runs(ts, gap=4, pad=1.5): G['slides'].append([a, b, f'gfx/{key}.png'])
TS = [int(t) for t, v in json.load(open(W + 'toast.json')).items() if v[0][1] < 40]
L.append({'out': W + 'gfx/toast.png', 'alpha': 1, 'spec': dict(type='plate', text=False, **box(1030, 136, 1516, 248))})
for a, b in runs(TS, gap=3, pad=1.0): G['slides'].append([a, b, 'gfx/toast.png'])
# демонстрация участника 2: имя пользователя в заголовке окна терминала (слева сверху)
L.append({'out': W + 'gfx/user_m.png', 'alpha': 1, 'spec': dict(type='plate', text=False, bg='#F7F4EE', **box(56, 4, 600, 64))})
G['slides'].append([8771.0, 9092.5, 'gfx/user_m.png'])
# демонстрация участника 1: вкладка терминала «mc [логин@хост]» (только когда на экране терминал — тёмный кадр)
DK = [t for t in range(7435, 8747) if F[t][2] < 60]
L.append({'out': W + 'gfx/user_a.png', 'alpha': 1, 'spec': dict(type='plate', text=False, dark=True, r=4, **box(1880, 110, 2190, 152))})
for a, b in runs(DK, gap=3, pad=0.8): G['slides'].append([a, b, 'gfx/user_a.png'])

# --- колонка: реплики участников (по .vtt) → «Из зала»; камера лектора выключена, говорит лектор → его фото
import re
def ts(s): return sum(float(x) * m for x, m in zip(s.split(':'), (3600, 60, 1)))
cues = []; cur = None
for l in open(W + 'GMT20261208-154642_Recording.transcript.vtt', encoding='utf-8'):
    m = re.match(r'(\d\d:\d\d:\d\d\.\d+) --> (\d\d:\d\d:\d\d\.\d+)', l)
    if m: cur = (ts(m[1]), ts(m[2])); continue
    m = re.match(r'^([^:]{1,60}): ', l)
    if cur and m: cues.append((cur[0], cur[1], m[1])); cur = None
LEC = {'Nikolay Baryshnikov', 'Барышников Николай', 'Николай'}
part = merge([[a - 0.3, b + 0.6] for a, b, s in cues if s not in LEC], gap=2.5)
part = [iv for iv in part if iv[1] - iv[0] >= 1.2]
lect = merge([[a, b] for a, b, s in cues if s in LEC], gap=1.5)
dark = [t for t in range(int(T0), int(DUR) + 1) if AM[t] < 40]
camoff = [iv for iv in runs([t for t in dark if not inn(t + 0.5, part)], gap=3, pad=0.6)]
qdark = [iv for iv in runs([t for t in dark if inn(t + 0.5, part) or not inn(t + 0.5, lect)], gap=3, pad=0.6)]
G['qside'] = [[round(a, 2), round(b, 2)] for a, b in merge(part + qdark, gap=0.5)]
G['camoff'] = [[round(a, 2), round(b, 2)] for a, b in sub(camoff, G['qside'])]

# --- 08.12 (перемонтаж): в демонстрации видно Zoom-окошко камеры лектора (правый верхний угол экрана) — «двойной Николай».
# Детект по прокси 1 к/с (camdemo_raw.json): шаблон окошка (NCC > 0,45) или NCC угла с кадром avo > 0,6; в демонстрации лектора — ещё
# тёмная плитка его выключенной камеры; дырки < 2 с закрыты, отрезки < 2 с выброшены. Там большая камера колонки → плашка «Демонстрация».
G['camdemo'] = [[float(a), float(b)] for a, b in json.load(open(W + 'camdemo_raw.json'))]
L.append({'out': W + 'gfx/camdemo.png', 'alpha': 1, 'spec': {'type': 'camdemo', 'top': TOP, 'role': ROLE}})
G['camdemo_png'] = 'gfx/camdemo.png'

# --- шторки частей
PT = {}
for c in CH: PT.setdefault(c['part'], c['t'])
SUBS = ['Архив с кукбуком: агент сам ставит окружение, шаг за шагом',
        'Восемь функциональных слоёв, в центре — Pi Coding Agent',
        'Установка Pi, веса моделей, vLLM, память и поиск',
        'Decision-модель и LiteLLM, расширения и сабагенты Pi',
        'Лидерборды, карточка модели и llmfit',
        'Трейсинг, промпты и MCP — на экранах участников']
for i, (p, t) in enumerate(PT.items()):
    card(f'part{i + 1}', t, 4.6, {'type': 'chapter', 'n': i + 1, 'total': len(PT), 'title': p.split('. ', 1)[1], 'sub': SUBS[i]}, alpha=0, kind='chapter')
SIDE = [
 ('t_cook', 2419.0, 'Термин', 'Кукбук', 'Наш основной документ, с которым мы работаем: этапы, скрипты, конфиги. Агенту можно сказать: прочитай кукбук, дай следующий этап.'),
 ('t_okf', 2669.0, 'Термин', 'OKF', 'Знание по всем технологиям урока: можно отдельно пройти и почитать, что это за инструмент и как он ставится.'),
 ('t_dec', 2999.5, 'Термин', 'Decision-модель', 'Маленькая моделька, которая работает как классификатор: какую модель вызвать под каждый запрос.'),
 ('t_fit', 3649.0, 'Термин', 'llmfit', 'Список моделей, которые доступны под ваши ресурсы: можно выбрать подходящие и отсортировать по памяти.'),
 ('t_lite', 3722.5, 'Термин', 'LiteLLM', 'Небольшой прокси: отправляет запрос либо в локальную модель, либо в облако.'),
 ('t_lang', 3800.5, 'Термин', 'Langfuse', 'Система для Eval’а, чтобы можно было смотреть трейсинги.'),
 ('t_ext', 6397.5, 'Термин', 'Расширения Pi', 'Это вот эти команды, которые мы видим, когда в Pi заходим. Расширение может обращаться к SDK Pi и что-то переписывать.'),
 ('t_quant', 6930.5, 'Термин', 'Квантование', 'Чтобы запустить модель, недостаточно просто её запустить: нужно найти правильное квантование, чтобы она влезла.'),
]
QUO = [
 ('q_search', 4166.0, 'Поиск должен всегда быть суперский'),
 ('q_proc', 4309.0, 'Мы строим вот этот эффективный процесс. Он состоит из нескольких компонентов'),
 ('q_40', 6040.0, 'Это дало 40% прироста просто за счёт того, что мы этот роутинг добавили'),
 ('q_top', 6992.0, 'Если не заморачиваться, то можно просто брать самую верхнюю и запускать'),
 ('q_rec', 9164.5, 'Очень рекомендую брать конкретные разделы и их прорабатывать'),
]
for cid, t, kind, term, text in SIDE: card(cid, t, 9, {'type': 'side', 'kind': kind, 'term': term, 'text': text})
for cid, t, text in QUO: card(cid, t, 8, {'type': 'side', 'kind': 'Цитата', 'text': text, 'who': LECT})
L.append({'out': W + 'gfx/end.png', 'spec': {'type': 'end', 'num': NUM, 'topic': TOPIC, 'title': 'До встречи на следующем уроке',
          'text': 'Отдельного домашнего задания не было: практика — дома по кукбуку, раздел за разделом. Текстовая версия урока, шпаргалка и файл для нейросети — на странице урока.'}})
G.update({'intro_mp4': 'gfx/intro.mp4', 'intro': 'gfx/end.png', 'end': 'gfx/end.png'})
json.dump(L, open(W + 'list.json', 'w'), ensure_ascii=False)
json.dump(G, open(W + 'gfx.json', 'w'), ensure_ascii=False, indent=1)
print(len(L), 'кадров;', len(G['cards']), 'плашек;', len(G['qside']), 'вопросов;', len(G['camoff']), 'камера выкл.;',
      len(G['noshare']), 'noshare;', len(G['slides']), 'slides; share', [[a, b] for a, b in SHARE])
