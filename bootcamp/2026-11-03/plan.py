# План графики урока 6 (03.11.2026, «Разработка агентов»; часть 1 — разбор ДЗ, Михаил Овчинников; дальше — Николай Барышников)
# Вход — 6 частей записи с платформы (экран Zoom 2628×1544 с окошком камеры ведущего справа сверху), склеены в один таймлайн (src_list.txt,
# у 4-й части отрезан повтор 29,59 с). Экран → 16:9 (y 33..1511) → окно frame3 (NB_SY=117); окошко камеры → cam.mp4 (150×150, без подписи Zoom).
# Классы секунд (cls.json по прокси 1 к/с): SL — демонстрация, в окошке ведущий; SX — в окошке другой человек; T — плитка участника с именем;
# CM/CN — камера Михаила/Николая на весь кадр (noshare); CX — камера участника на весь кадр (→ карточка ведущего); V — экран без окошка.
import json, base64, re
W = '/home/claude/work/b1103/w/'
CH = json.load(open(W + 'chapters_src.json')); CL = json.load(open(W + '../cls.json'))
NUM = '06'; ROLE = 'dev'; TOP = 117; TOPIC = 'Разработка агентов'
LN = ('Николай Барышников', 'AI-архитектор · ex-Yandex Cloud'); LM = ('Михаил Овчинников', 'Staff-инженер, Google')
PH = {k: 'data:image/jpeg;base64,' + base64.b64encode(open(W + f'photo_{k}.jpg', 'rb').read()).decode() for k in 'nm'}
DUR = 13984.5; T1 = 2270.0   # до T1 ведёт Михаил
PSHORT = ['Разбор ДЗ', 'Анатомия агента', 'Практика', '12 факторов', 'Фреймворки и SDK', 'Защита схем']
PARTS = {c['part']: f"Часть {c['part'][6]} · {PSHORT[int(c['part'][6]) - 1]}" for c in CH}
L = []; G = {'frames': [], 'cards': [], 'qside': [], 'noshare': [], 'slides': []}
for i, c in enumerate(CH):
    a = 0 if i == 0 else c['t']; b = CH[i + 1]['t'] if i + 1 < len(CH) else DUR + 20
    who = LM if a < T1 else LN; ph = PH['m'] if a < T1 else PH['n']
    f = f'gfx/fr_{c["n"].replace(".", "_")}.png'
    L.append({'out': W + f, 'spec': {'type': 'frame3', 'top': TOP, 'photo': ph, 'lector': who[0], 'org': who[1], 'role': ROLE,
              'part': PARTS[c['part']], 'ch': c['n'], 'chTitle': c['title'], 'progress': round(c['t'] / DUR, 3)}})
    G['frames'].append([a, b, f])
L.append({'out': W + 'gfx/qside.png', 'alpha': 1, 'spec': {'type': 'qside3', 'top': TOP, 'label': 'Из зала', 'sub': 'Участник потока'}})
G['qside_png'] = 'gfx/qside.png'
L.append({'out': W + 'gfx/camoff_n.png', 'alpha': 1, 'spec': {'type': 'camph', 'top': TOP, 'photo': PH['n'], 'role': ROLE}}); G['camoff_png'] = 'gfx/camoff_n.png'
L.append({'out': W + 'gfx/camoff_m.png', 'alpha': 1, 'spec': {'type': 'camph', 'top': TOP, 'photo': PH['m'], 'role': ROLE}}); G['camdemo_png'] = 'gfx/camoff_m.png'
def runs(ts, gap=2, pad=0.0, minlen=0):
    R = []
    for t in sorted(ts):
        if R and t - R[-1][1] <= gap: R[-1][1] = t + 1
        else: R.append([t, t + 1])
    return [[max(0, a - pad), b + pad] for a, b in R if b - a >= minlen]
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
def clip(iv, a, b): return [[max(x, a), min(y, b)] for x, y in iv if min(y, b) > max(x, a)]
sec = lambda lbls: [t for t, c in enumerate(CL) if c in lbls]
NS = runs(sec({'CM', 'CN'}), gap=1, minlen=3); G['noshare'] = [[float(a), float(b)] for a, b in NS]
BOX = runs(sec({'T', 'CX'}), gap=2, pad=0.5, minlen=1); BOX = sub(BOX, NS)
SH = runs(sec({'SL', 'SX'}), gap=4, minlen=1)
LIVE = runs(sec({'SL'}), gap=1, minlen=8)           # в окошке ведущий — живая камера в колонке
OFF = sub([[0, DUR + 20]], LIVE + NS)               # иначе — фото ведущего
for k, (nm, ln) in enumerate([('m', LM), ('n', LN)]):
    L.append({'out': W + f'gfx/nsbox_{nm}.png', 'alpha': 1, 'spec': {'type': 'speakerbox', 'top': TOP, 'photo': PH[nm], 'lector': ln[0], 'org': ln[1], 'role': ROLE, 'num': NUM, 'title': TOPIC}})
for a, b in clip(BOX, 0, T1): G['slides'].append([round(a, 2), round(b, 2), 'gfx/nsbox_m.png'])
for a, b in clip(BOX, T1, DUR + 20): G['slides'].append([round(a, 2), round(b, 2), 'gfx/nsbox_n.png'])
# окошко камеры Zoom в демонстрации (справа сверху) — белая плашка «Нэйшн» (в колонке уже есть живая камера)
SC = 1504 / 2628
L.append({'out': W + 'gfx/zplate.png', 'alpha': 1, 'spec': dict(type='plate', x=round(32 + 2303 * SC), y=TOP, w=round(296 * SC), h=round(150 * SC))})
for a, b in SH: G['slides'].append([float(a), float(b), 'gfx/zplate.png'])
G['camoff'] = [[round(a, 2), round(b, 2)] for a, b in clip(OFF, T1, DUR + 20)]
G['camdemo'] = [[round(a, 2), round(b, 2)] for a, b in clip(OFF, 0, T1)]
# реплики участников → «Из зала»
def ts(s): return sum(float(x) * m for x, m in zip(s.split(':'), (3600, 60, 1)))
cues = []; cur = None
for l in open(W + 'zoom_aligned.vtt', encoding='utf-8'):
    m = re.match(r'(\d\d:\d\d:\d\d\.\d+) --> (\d\d:\d\d:\d\d\.\d+)', l)
    if m: cur = (ts(m[1]), ts(m[2])); continue
    m = re.match(r'^([^:]{1,60}): ', l)
    if cur and m: cues.append((cur[0], cur[1], m[1])); cur = None
LEC = {'Nikolay Baryshnikov', 'Mike Freeman'}
part = merge([[a - 0.3, b + 0.6] for a, b, s in cues if s not in LEC], gap=2.5)
G['qside'] = [[round(a, 2), round(b, 2)] for a, b in part if b - a >= 1.5]
def card(cid, t, dur, spec, alpha=1, kind='overlay'):
    f = f'gfx/{cid}.png'; L.append({'out': W + f, 'alpha': alpha, 'spec': spec})
    G['cards'].append({'id': cid, 'from': t, 'to': t + dur, 'png': f, 'kind': kind})
PT = {}
for c in CH: PT.setdefault(c['part'], c['t'])
SUBS = ['Что должно быть в хорошей спецификации и как её делать с агентом', 'Агент поддержки: события, контекст, память, действия, метрики, окружение',
        'Рисуем HLD своего агента поддержки', 'Структурированный вывод, вызов тулов, состояние, stateless',
        'LangGraph, CrewAI, Google ADK, OpenAI SDK; MCP и скиллы в коде', 'Две схемы агента поддержки и домашнее задание']
for i, (p, t) in enumerate(PT.items()):
    card(f'part{i + 1}', t + (2.0 if i == 0 else 0.0), 4.6, {'type': 'chapter', 'n': i + 1, 'total': len(PT), 'title': p.split('. ', 1)[1], 'sub': SUBS[i]}, alpha=0, kind='chapter')
QUO = [('q_short', 2001.0, 'Ответь одним предложением, ответь одним абзацем или ответь одной страницей', LM[0]),
       ('q_ctx', 2049.0, 'Важен просто чистый контекст', LM[0]),
       ('q_api', 4932.5, 'Агент внутри вообще сам по себе — это просто вызов API', LN[0]),
       ('q_err', 8500.0, 'Не сразу же выкидывайте exception, а отправьте в модельку запрос вместе с этой ошибкой', LN[0]),
       ('q_small', 8524.0, 'Чем меньше агент, тем меньше у него контекста, тем выше качество', LN[0]),
       ('q_struct', 11162.0, 'Надо с моделькой общаться структурированно', LN[0]),
       ('q_guard', 13853.0, 'Так все делают, но это считается ненадёжным', LN[0])]
for cid, t, text, who in QUO: card(cid, t, 8, {'type': 'side', 'kind': 'Цитата', 'text': text, 'who': who})
L.append({'out': W + 'gfx/end.png', 'spec': {'type': 'end', 'num': NUM, 'topic': TOPIC, 'title': 'До встречи на следующем уроке',
          'text': 'Домашнее задание: напишите своего агента поддержки по своей схеме — на SDK, через Responses API. Текстовая версия урока, шпаргалка и файл для нейросети — на странице урока.'}})
G.update({'intro_mp4': 'gfx/intro.mp4', 'intro': 'gfx/end.png', 'end': 'gfx/end.png'})
json.dump(L, open(W + 'list.json', 'w'), ensure_ascii=False)
json.dump(G, open(W + 'gfx.json', 'w'), ensure_ascii=False, indent=1)
print(len(L), 'кадров;', len(G['cards']), 'плашек;', len(G['qside']), 'из зала;', len(G['noshare']), 'камера;', len(BOX), 'карточка;', len(SH), 'плашка окошка;', len(G['camoff']) + len(G['camdemo']), 'фото')
