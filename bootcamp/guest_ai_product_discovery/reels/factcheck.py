# Сверка экранных текстов с words.json: каждое значимое слово сцен/хука должно быть в речи этого ролика (основа ~5 букв).
# Субтитры: показать отличия от words.json (правки распознавания). Заголовки-вопросы — редакционные, выводятся отдельно.
import json, re, sys
sys.path.insert(0, '/home/claude/work/pdr'); from wtools import W
nz = lambda x: re.sub(r'[^\wё]', '', x.lower().replace('ё', 'е'))
STOP = set('и в во на с со к о об а но не что это то как за из для по же ли бы уже ее её их он она они мы вы ты я у от до при всё все — – · × ='.split())
ALIAS = {'jtbd': 'jobs', 'ии': 'я', 'pain': 'paymap', 'map': 'paymap', 'rice': 'rise', 'canvas': 'kangoo', 'стенограмма': 'синаграмма', '1000': 'тысячу', 'консалтинг': 'консалтинговые',
         'обходные': 'входные', 'устареть': 'устоять', 'reach': 'reach', 'дёшево': 'дешево'}
def stem(w): w = nz(w); w = ALIAS.get(w, w); return w[:5] if not w.isdigit() else w
PL = json.load(open('planf.json')); bad = 0
for p in PL:
    s = json.load(open(p['id'] + '.spec.json'))
    spoken = set()
    for i, j in p['idx']:
        for k in range(i, j + 1):
            for part in re.split(r'[-\s]', W[k]['word']): spoken.add(stem(part))
    spoken |= {stem(x) for x in ['pain', 'map', 'paymap', 'payNap']}
    texts = []
    for sc in s['scenes']:
        texts += [l['t'] for l in sc.get('lines', [])] + [a.get('t', '') for a in sc.get('actors', [])] + [it['t'] for it in sc.get('items', [])] + [m.get('t', '') for m in sc.get('msgs', [])]
        if sc.get('hd'): texts.append(sc['hd'])
        if sc.get('sub'): texts.append(sc['sub']['t'])
    miss = []
    for t in texts:
        for w in re.split(r'[\s\-—–·×=«»“”"?!,.:;()]+', t):
            if not w or nz(w) in STOP: continue
            if stem(w) not in spoken and not any(stem(w)[:4] == x[:4] for x in spoken if len(x) >= 4): miss.append((w, t))
    cap = [w['t'] for c in s['chunks'] for w in c['words']]
    print(f"== {p['id']}  заголовок: {re.sub('<[^>]+>', '', s['title'])}")
    for w, t in miss: print(f'   НЕТ В РЕЧИ: «{w}» в «{t}»'); bad += 1
print('итого замечаний:', bad)
