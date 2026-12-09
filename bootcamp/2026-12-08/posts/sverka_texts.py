# Сверка цифр и цитат постов с words.json (урок 16, 08.12): каждое число текста должно встречаться в речи урока
# (цифрами или словами), жирные цитаты — нечётко (≥ 60 % слов цитаты подряд-ближе в окне речи). Отчёт — сверка_постов.txt
import json, re, sys
W = json.load(open('/home/claude/work/b1208/words.json'))['words']
speech = (' '.join(w['word'] for w in W) + ' ' + open('/home/claude/work/b1208/GMT20261208-154642_RecordingnewChat.txt').read()).lower().replace('ё', 'е')
WORDNUM = {'40': '40%', '30': '30-40', '4': '4', '2': 'два', '16': '16'}
SLIDE = set()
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
D = json.load(open('/home/claude/work/b1208s/posts_build/data.json'))
for i, p in enumerate(D['posts'], 1):
    t = p['h'] + ' ' + p['lead'] + ' ' + ' '.join(v if isinstance(v, str) else ' '.join(v) for _, v in p['b'])
    R += check(f'Пост {i:02d}. {p["h"]}', t)
open('/home/claude/work/b1208s/posts_build/сверка_постов.txt', 'w').write('\n'.join(R) + '\n')
print('\n'.join(l for l in R if l.startswith('##') or 'НЕТ' in l or ('цитата' in l and int(re.search(r'(\d+)%', l)[1]) < 70)))
