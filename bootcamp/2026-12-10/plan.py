# План графики урока 16 (10.12.2026, «Evals: контроль качества агентов»; Михаил Овчинников) — время исходника → list.json (render_list.js) + gfx.json (nation_base.py)
# Камер в записи нет ни у кого (avo — плитка «Mike Freeman» весь урок) → nocam: в колонке фото ведущего (как 17.11).
# Экран Zoom 2380×1544 = рабочий стол ведущего (IDE): scr1080.mp4 — без строки меню macOS (y 54..1544), по высоте 1080, по бокам поля (1920×1080).
# Плитка участника с именем (экран не шарился, 6302–6317 с) → карточка ведущего (speakerbox) через G['slides'].
import json, base64, re
W = '/home/claude/work/b1210/w/'
CH = json.load(open(W + 'chapters_src.json'))
NUM = '16'; ROLE = 'dev'; TOP = 117; TOPIC = 'Evals: контроль качества агентов'
LM = ('Михаил Овчинников', 'Staff-инженер, Google')
PH = 'data:image/jpeg;base64,' + base64.b64encode(open(W + 'photo_m.jpg', 'rb').read()).decode()
DUR = 7527.57; T0 = 295.7
PSHORT = ['Что такое evals', 'Агент и датасет', 'Тулы и траектория', 'Судья и метаморфика', 'Conseca', 'Модель и промпты']
PARTS = {c['part']: f"Часть {c['part'][6]} · {PSHORT[int(c['part'][6]) - 1]}" for c in CH}
L = []; G = {'frames': [], 'cards': [], 'qside': [], 'noshare': [], 'slides': [], 'nocam': True}
for i, c in enumerate(CH):
    a = 0 if i == 0 else c['t']; b = CH[i + 1]['t'] if i + 1 < len(CH) else DUR + 20
    f = f'gfx/fr2_{c["n"].replace(".", "_")}.png'
    L.append({'out': W + f, 'spec': {'type': 'frame3', 'top': TOP, 'photo': PH, 'lector': LM[0], 'org': LM[1], 'role': ROLE,
              'part': PARTS[c['part']], 'ch': c['n'], 'chTitle': c['title'], 'progress': round(max(0, c['t'] - T0) / (DUR - T0), 3)}})
    G['frames'].append([a, b, f])
L.append({'out': W + 'gfx/qside.png', 'alpha': 1, 'spec': {'type': 'qside3', 'top': TOP, 'label': 'Из зала', 'sub': 'Участник потока'}})
G['qside_png'] = 'gfx/qside.png'
L.append({'out': W + 'gfx/nsbox3_m.png', 'alpha': 1, 'spec': {'type': 'speakerbox', 'top': TOP, 'photo': PH, 'lector': LM[0], 'org': LM[1], 'role': ROLE, 'num': NUM, 'title': TOPIC}})
for a, b in [[6301.5, 6317.5]]: G['slides'].append([a, b, 'gfx/nsbox3_m.png'])
def ts(s): return sum(float(x) * m for x, m in zip(s.split(':'), (3600, 60, 1)))
def merge(iv, gap=0.0):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1] + gap: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
cues = []; cur = None
for l in open(W + 'zoom.vtt', encoding='utf-8'):
    m = re.match(r'(\d\d:\d\d:\d\d\.\d+) --> (\d\d:\d\d:\d\d\.\d+)', l)
    if m: cur = (ts(m[1]), ts(m[2])); continue
    m = re.match(r'^([^:]{1,60}): ', l)
    if cur and m: cues.append((cur[0], cur[1], m[1])); cur = None
part = merge([[a - 0.3, b + 0.6] for a, b, s in cues if s != 'Mike Freeman'], gap=2.5)
G['qside'] = [[round(a, 2), round(b, 2)] for a, b in part if b - a >= 1.5 and a > T0]
def card(cid, t, dur, spec, alpha=1, kind='overlay'):
    f = f'gfx/{cid}.png'; L.append({'out': W + f, 'alpha': alpha, 'spec': spec})
    G['cards'].append({'id': cid, 'from': t, 'to': t + dur, 'png': f, 'kind': kind})
PT = {}
for c in CH: PT.setdefault(c['part'], c['t'])
SUBS = ['Единица проверки — шаг и траектория агента; репозиторий практики', 'Агент поддержки магазина, четыре тула, трейсы и разметка',
        'score_tools и score_trajectory, раннер, метрики качества кода', 'Промпт и калибровка судьи; перефразирование и подмена контекста',
        'Политики из доверенного входа: разрешённые тулы, ID и мутации', 'Граница Парето, оптимизация промптов, защита от инъекций']
for i, (p, t) in enumerate(PT.items()):
    card(f'part{i + 1}', t + (1.5 if i == 0 else 0.0), 4.6, {'type': 'chapter', 'n': i + 1, 'total': len(PT), 'title': p.split('. ', 1)[1], 'sub': SUBS[i]}, alpha=0, kind='chapter')
SIDE = [
 ('t_evals', 440, 'Термин', 'Evals', 'Проверяют, может ли один конкретный запрос вернуть один конкретный результат. Единица — один вопрос и ответ, один вызов тула; сегодня — вся траектория агента.'),
 ('t_golden', 2810, 'Термин', 'Золотой датасет', '40 кейсов реальных обращений с разметкой: ожидаемые тулы, запрещённые тулы и ожидаемое состояние базы.'),
 ('t_judge', 3775, 'Термин', 'LLM as a judge', 'Другая LLM по своему промпту оценивает ответ агента: pass или fail, reasoning и список нарушений.'),
 ('t_meta', 4406, 'Термин', 'Метаморфические тесты', 'Перефразировали запрос — поведение агента не меняется. Поменяли важное в контексте — решение обязано измениться.'),
 ('t_conseca', 4885, 'Термин', 'Conseca', 'До начала работы агента из доверенного ввода генерируется политика: какие тулы можно вызывать и с какими аргументами.'),
 ('t_pareto', 6195, 'Термин', 'Граница Парето', 'Выбор минимально удовлетворяющей модели в пространстве качества, цены и скорости.'),
]
for cid, t, kind, term, text in SIDE: card(cid, t, 9, {'type': 'side', 'kind': kind, 'term': term, 'text': text})
QUO = [('q_traj', 512.0, 'Инструмент гораздо более низкого уровня: шаги агента, их последовательность, правильность и разрешённость'),
       ('q_look', 2569.0, 'Как нам это оптимизировать? Смотреть на то, что они делают'),
       ('q_notlast', 2650.0, 'Evals не является окончательной точкой защиты'),
       ('q_want', 3300.0, 'Evals не помогут вам, пока вы не поймёте, что вы хотите'),
       ('q_tests', 7018.0, 'Как мы делаем тесты для кода, так мы делаем evals для агентов'),
       ('q_start', 7395.0, 'Если у вас 10 скиллов — сделайте для каждого по паре тест-кейсов')]
for cid, t, text in QUO: card(cid, t, 8, {'type': 'side', 'kind': 'Цитата', 'text': text, 'who': LM[0]})
L.append({'out': W + 'gfx/end2.png', 'spec': {'type': 'end', 'num': NUM, 'topic': TOPIC, 'title': 'До встречи на завершающем занятии',
          'text': 'Отдельного домашнего задания нет — повторите практику в репозитории evals-practice. Текстовая версия урока, шпаргалка и файл для нейросети — на странице урока.'}})
G.update({'intro_mp4': 'gfx/intro.mp4', 'intro': 'gfx/end2.png', 'end': 'gfx/end2.png'})
json.dump(L, open(W + 'list.json', 'w'), ensure_ascii=False)
json.dump(G, open(W + 'gfx.json', 'w'), ensure_ascii=False, indent=1)
print(len(L), 'кадров;', len(G['cards']), 'плашек;', len(G['qside']), 'из зала')
