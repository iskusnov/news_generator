# Сверка цифр и цитат постов и статьи с words.json (урок 13): каждое число текста должно встречаться в речи урока
# (цифрами или словами), жирные цитаты — нечётко (≥ 60 % слов цитаты подряд-ближе в окне речи). Отчёт — сверка_постов_и_статьи.txt
import json, re, sys
W = json.load(open('/home/claude/work/b1201/words.json'))['words']
speech = ' '.join(w['word'] for w in W).lower().replace('ё', 'е')
WORDNUM = {'2': 'два двух двумя', '3': 'три трех трое троих', '4': 'четыре четырех', '5': 'пяти пять', '6': 'шести', '1': 'года одного одному', '10': '10 десяток десятку',
           '100': 'сотни сотню 100', '1,5': 'полутора', '20': '20', '2021': '2021 21', '2022': '2022 22', '2025': '2025', '2026': '2026', '2024': '24', '2023': '23',
           '2030': '2030', '2008': '2008', '2001': '2001', '2014': '2014', '2020': '2020', '50': '50', '12': '12', '85': '85'}
SLIDE = {'1,5', '2014', '2030'}  # цифры со слайдов лектора (таблица грейдов, график HH, отчёт ВЭФ)
def check(name, text):
    out = []
    for n in sorted(set(re.findall(r'\d+(?:,\d+)?', text))):
        alts = [n] + WORDNUM.get(n, '').split()
        ok = any(re.search(r'(?<![\d])' + re.escape(a) + r'(?![\d])', speech) for a in alts)
        out.append(('  ok   ' if ok else ('  слайд ' if n in SLIDE else '  НЕТ В РЕЧИ ')) + n)
    nz = lambda s: re.sub(r'[^\wё ]', '', s.lower().replace('ё', 'е'))
    sp = nz(speech).split()
    for q in re.findall(r'\*\*(.+?)\*\*', text):
        qs = [x for x in nz(q).split() if len(x) > 3]
        best = 0
        for i in range(0, len(sp) - 30):
            win = set(sp[i:i + len(qs) * 3 + 10]); best = max(best, sum(1 for x in qs if x in win) / max(1, len(qs)))
            if best > 0.99: break
        out.append(f'  цитата {best:.0%} ' + q[:90])
    return [f'## {name}'] + out
R = []
D = json.load(open('data.json'))
for i, p in enumerate(D['posts'], 1):
    t = p['h'] + ' ' + p['lead'] + ' ' + ' '.join(v if isinstance(v, str) else ' '.join(v) for _, v in p['b'])
    R += check(f'Пост {i:02d}. {p["h"]}', t)
R += check('Статья Хабр', open('habr_body.py').read())
open('/home/claude/work/b1201/posts_build/сверка_постов_и_статьи.txt', 'w').write('\n'.join(R) + '\n')
print('\n'.join(l for l in R if l.startswith('##') or 'НЕТ' in l or ('цитата' in l and int(re.search(r'(\d+)%', l)[1]) < 70)))
