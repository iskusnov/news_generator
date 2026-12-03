# Отдельный проход сверки экранных текстов шортсов с words.json (урок 20.10):
# 1) каждое число в сценах/заголовке должно звучать в этом ролике (по словам субтитров, а они — из words.json);
# 2) оговорки лектора, которые относятся к цифрам ролика, должны остаться в звуке (субтитрах).
import json, re
SP = {s['id']: s for s in json.load(open('specs_motion.json'))}
W = json.load(open('/home/claude/work/b1020/words.json'))['words']
NUMW = {'сорока': '40', 'пятеро': '5', 'двое': '2', 'два': '2', 'двух': '2', 'три': '3', 'трех': '3', 'пяти': '5', 'года': '1', 'сотни': '100', 'тысяч': '000'}
CAVEATS = {
 's01_16k': ['по-моему', 'примерно в 4 раза'],
 's04_parallel': ['максимум минут'],
 's05_tokeny': ['Невероятное количество'],
 's08_modeli': ['не могу утверждать', 'Не пробовал', 'в данном случае я бы не делил'],
 's09_pd': ['я не помню, какая версия'],
 's11_mcp': ['с соблюдением законодательства'],
 's12_login': ['с очень высокой вероятностью'],
}
out = []
for sid, s in SP.items():
    sub = ' '.join(w['t'] for c in s['chunks'] for w in c['words'])
    nums_said = set(re.findall(r'\d+', sub)) | {v for k, v in NUMW.items() if re.search(r'\b' + k + r'\b', sub.lower())}
    texts = [re.sub(r'<[^>]+>', '', s['title'])]
    for sc in s['scenes']:
        texts += [l['t'] for l in sc.get('lines', [])] + [it['t'] for it in sc.get('items', [])] + [a.get('t', '') for a in sc.get('actors', [])] + [sc.get('hd', '')]
    out.append(f'## {sid}')
    for tx in texts:
        if not tx: continue
        miss = [n for n in re.findall(r'\d+', tx) if n not in nums_said]
        out.append(('  ЧИСЛО НЕ ЗВУЧИТ ' + str(miss) + ' — ' if miss else '  ok  ') + tx)
    for cv in CAVEATS.get(sid, []):
        out.append(('  оговорка на месте: ' if cv.lower() in sub.lower() else '  ОГОВОРКА ПОТЕРЯНА: ') + cv)
open('сверка_экранных_текстов.txt', 'w').write('\n'.join(out) + '\n')
print('\n'.join(l for l in out if 'НЕ ЗВУЧИТ' in l or 'ПОТЕРЯНА' in l or l.startswith('##')))
