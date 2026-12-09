# План графики урока 05 (29.10.2026, «Урок 5. Управление контекстом», Николай Барышников) — время исходника → list.json + gfx.json
# Записи экрана нет: галерея Zoom (gvo 1280×720) → cam.mp4 (плитка лектора). Презентацию прислал Антон (slides.pdf, 39 слайдов):
# раскладка frame3 (NB_SY=117) — слайды в окне экрана 1504×846 (slides_map.json: слайд ↔ момент речи), камера лектора в колонке 320×320.
# Свои плашки — только то, чего нет на слайдах (термины-ответы, цитаты); схемы, повторяющие слайды, убраны. Реплики участников — «Из зала».
import json, base64
W = '/home/claude/work/b1029/'
CH = json.load(open(W + 'chapters_src.json'))
LECT = 'Николай Барышников'; ORG = 'AI-архитектор · ex-Yandex Cloud'; NUM = '05'; ROLE = 'dev'; TOP = 117
TOPIC = 'Управление контекстом'
PHOTO = 'data:image/jpeg;base64,' + base64.b64encode(open(W + 'photo.jpg', 'rb').read()).decode()
DUR = 10640.3; T0 = 0.0
PSHORT = ['Знакомство', 'Базовые термины', 'Агент и контекст', 'Агентный цикл', 'Тупая зона', 'Четыре стратегии', 'Большие проекты']
PARTS = {c['part']: f"Часть {c['part'][6]} · {PSHORT[int(c['part'][6]) - 1]}" for c in CH}
L = []; G = {'frames': [], 'cards': [], 'qside': [], 'noshare': [], 'slides': []}
SM = json.load(open(W + 'slides_map.json'))
for i, m in enumerate(SM):
    b = SM[i + 1]['t'] if i + 1 < len(SM) else DUR + 20
    G['slides'].append([m['t'], b, f"gfx/sl_{m['slide']:02d}.png"])
for i, c in enumerate(CH):
    a = 0 if i == 0 else c['t']; b = CH[i + 1]['t'] if i + 1 < len(CH) else DUR + 20
    f = f'gfx/fr_{c["n"].replace(".", "_")}.png'
    L.append({'out': W + f, 'spec': {'type': 'frame3', 'top': TOP, 'photo': PHOTO, 'lector': LECT, 'org': ORG, 'role': ROLE,
              'part': PARTS[c['part']], 'ch': c['n'], 'chTitle': c['title'], 'progress': round(max(0, c['t'] - T0) / (DUR - T0), 3)}})
    G['frames'].append([a, b, f])
L.append({'out': W + 'gfx/qside.png', 'alpha': 1, 'spec': {'type': 'qside3', 'top': TOP, 'label': 'Из зала', 'sub': 'Участник потока'}})
G['qside_png'] = 'gfx/qside.png'
def card(cid, t, dur, spec, alpha=1, kind='overlay'):
    f = f'gfx/{cid}.png'; L.append({'out': W + f, 'alpha': alpha, 'spec': spec})
    G['cards'].append({'id': cid, 'from': t, 'to': t + dur, 'png': f, 'kind': kind})
def merge(iv, gap=0.0):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1] + gap: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
# реплики участников — по расшифровке Zoom, выровненной по словам Whisper (zoom_aligned.vtt)
import re
def ts(s): return sum(float(x) * m for x, m in zip(s.split(':'), (3600, 60, 1)))
cues = []; cur = None
for l in open(W + 'zoom_aligned.vtt', encoding='utf-8'):
    m = re.match(r'(\d\d:\d\d:\d\d\.\d+) --> (\d\d:\d\d:\d\d\.\d+)', l)
    if m: cur = (ts(m[1]), ts(m[2])); continue
    m = re.match(r'^([^:]{1,60}): ', l)
    if cur and m: cues.append((cur[0], cur[1], m[1])); cur = None
part = merge([[a - 0.3, b + 0.6] for a, b, s in cues if s != 'Nikolay Baryshnikov'], gap=2.5)
G['qside'] = [[round(a, 2), round(b, 2)] for a, b in part if b - a >= 1.5]
PT = {}
for c in CH: PT.setdefault(c['part'], c['t'])
SUBS = ['Опыт участников и почему контекст — главное', 'RAG, MCP, скиллы и guardrail', 'Человек в тёмной комнате: промпт, действия, память',
        'Агент — это цикл, и вокруг него инженерия', '«Привет» стоит 2%, умная зона — 40%', 'Разгрузка, уменьшение, извлечение, изоляция',
        'Сессии, сквозные фичи и индекс проекта']
for i, (p, t) in enumerate(PT.items()):
    card(f'part{i + 1}', t + (2.0 if i == 0 else 0.0), 4.6, {'type': 'chapter', 'n': i + 1, 'total': len(PT), 'title': p.split('. ', 1)[1], 'sub': SUBS[i]}, alpha=0, kind='chapter')
# Плашки — словами лектора; где то же есть на слайде (схемы, названия стратегий, тупая зона, дерево проекта) — не дублируем
SIDE = [
 ('t_rag', 980.0, 'Термин', 'RAG', 'Retrieve — получение информации, augment — добавление её в промпт, generation — ответ модели на основе этих данных.'),
 ('t_mcp', 1106.0, 'Термин', 'MCP', 'Способ интеграции вашей модельки с внешними источниками — дотянуться руками до чего-то внешнего.'),
 ('t_skill', 1545.5, 'Термин', 'Скилл', 'Просто файл с текстом, в котором написана инструкция о том, как что-то делать.'),
 ('t_guard', 1695.5, 'Термин', 'Guardrail', 'Промпт, обычно системный, который вставляется в каждый запрос, когда вы работаете с агентом.'),
 ('t_agent', 1754.5, 'Образ', 'Агент', 'Слепой немой человек в тёмной комнате: чтобы выполнить задачу, ему нужно объяснить, где он и что может.'),
 ('t_ctx', 1845.0, 'Термин', 'Контекст', 'Всё, что находится в промпте: промпты, скиллы, история обращений, память, документы.'),
 ('t_kv', 2290.0, 'Термин', 'KV-кеш', 'Способ не генерировать заново неизменяемую часть, которую ты уже спрашивал, а начать с хвоста.'),
 ('t_loop', 4094.0, 'Термин', 'Агент — цикл', 'Ответ агента в цикле возвращается обратно и добавляется в контекст.'),
]
QUO = [
 ('q_90', 638.0, '90% проблем, которые есть с агентом, есть с моделькой — это проблема контекста'),
 ('q_gold', 1925.5, 'Чем меньше контекста, тем больше качества и быстрее получаешь результат'),
 ('q_mem', 2491.0, 'Память, она должна быть маленькая'),
 ('q_ru', 6850.5, 'Общайся со мной на русском, размышляя, выполняя задачу на английском'),
 ('q_feat', 8917.0, 'Чем меньше фича, тем меньше у нас изменений изначального плана в процессе, тем лучше'),
]
for cid, t, kind, term, text in SIDE: card(cid, t, 10, {'type': 'side', 'kind': kind, 'term': term, 'text': text})
for cid, t, text in QUO: card(cid, t, 8, {'type': 'side', 'kind': 'Цитата', 'text': text, 'who': LECT})
L.append({'out': W + 'gfx/end.png', 'spec': {'type': 'end', 'num': NUM, 'topic': TOPIC, 'title': 'До встречи на следующем уроке',
          'text': 'Подумайте дома: какие правила и какой контекст нужны на каждом уровне проекта — от приложения до объекта. Текстовая версия урока, шпаргалка и файл для нейросети — на странице урока.'}})
G.update({'intro_mp4': 'gfx/intro.mp4', 'intro': 'gfx/end.png', 'end': 'gfx/end.png'})
json.dump(L, open(W + 'list.json', 'w'), ensure_ascii=False)
json.dump(G, open(W + 'gfx.json', 'w'), ensure_ascii=False, indent=1)
print(len(L), 'кадров;', len(G['cards']), 'плашек;', len(G['qside']), 'вопросов')
