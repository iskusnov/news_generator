#!/usr/bin/env python3
"""Порядок публикации шортсов с балансом.

Вход: каталог шортсов (json-список: lesson, date, i, title, author, topic, tier),
tier: A — цепляющий, B — по программе, C — узкий, R — резерв под набор (не в общем потоке).

Правила (меняются параметрами):
  * старт: первые START_DAYS дней доля цепляющих START_SHARE;
  * дальше цепляющие распределены равномерно до конца потока (каждый N-й);
  * два шортса одного ведущего подряд не идут, один урок — не чаще раза в LESSON_GAP слотов;
  * обычные идут по кругу по урокам в порядке курса;
  * узкие (C) — в самом конце (или выкинуть: --drop-narrow);
  * резерв (R) — отдельным списком, вставляется под старт набора (--reserve-day N ставит его блоком с этого дня).

Запуск: python3 pipeline/shorts_order.py catalog.json order.json [--per-day 2] [--start-days 10]
        [--start-share 0.6] [--reserve-day N] [--drop-narrow]
"""
import json, sys, argparse

p = argparse.ArgumentParser()
p.add_argument('catalog'); p.add_argument('out')
p.add_argument('--per-day', type=int, default=2)
p.add_argument('--start-days', type=int, default=10)
p.add_argument('--start-share', type=float, default=0.6)
p.add_argument('--lesson-gap', type=int, default=3)
p.add_argument('--reserve-day', type=int, default=None)
p.add_argument('--drop-narrow', action='store_true')
a = p.parse_args()

cat = json.load(open(a.catalog))
who = lambda x: x['author'].split()[0]

def lesson_rr(items):
    """По кругу по урокам (в порядке курса), внутри урока — по номеру."""
    g = {}
    for x in sorted(items, key=lambda x: (x['lesson'], x['i'])): g.setdefault(x['lesson'], []).append(x)
    q = [g[k] for k in sorted(g)]; out = []
    while any(q):
        for l in q:
            if l: out.append(l.pop(0))
    return out

A = lesson_rr([x for x in cat if x['tier'] == 'A'])
B = lesson_rr([x for x in cat if x['tier'] == 'B'])
C = [] if a.drop_narrow else lesson_rr([x for x in cat if x['tier'] == 'C'])
R = lesson_rr([x for x in cat if x['tier'] == 'R'])

flow_n = len(A) + len(B)
start_slots = a.start_days * a.per_day
start_A = min(len(A), round(start_slots * a.start_share))
rest_A = len(A) - start_A
rest_slots = flow_n - start_slots

def target_A(k):
    """Сколько цепляющих должно быть выпущено к слоту k (0-based, включительно)."""
    if k < start_slots: return (k + 1) * start_A / start_slots
    return start_A + (k + 1 - start_slots) * rest_A / max(1, rest_slots)

def ok(x, seq):
    if seq and who(seq[-1]) == who(x): return False
    if any(y['lesson'] == x['lesson'] for y in seq[-a.lesson_gap:]): return False
    return True

def take(pool, seq):
    for j, x in enumerate(pool):
        if ok(x, seq): return pool.pop(j)
    for j, x in enumerate(pool):  # ослабляем: только автор
        if not seq or who(seq[-1]) != who(x): return pool.pop(j)
    return pool.pop(0) if pool else None

seq, nA = [], 0
for k in range(flow_n):
    want_A = nA < target_A(k) - 0.5 or not B
    first, second = (A, B) if want_A and A else (B, A)
    x = take(first, seq) or take(second, seq)
    if x['tier'] == 'A': nA += 1
    seq.append(x)
while C:
    seq.append(take(C, seq))

if a.reserve_day:
    pos = min(len(seq), (a.reserve_day - 1) * a.per_day)
    seq = seq[:pos] + R + seq[pos:]
    R_left = []
else:
    R_left = R

res = [dict(x, slot=k + 1, day=k // a.per_day + 1) for k, x in enumerate(seq)]
json.dump({'order': res, 'reserve': R_left, 'params': vars(a)}, open(a.out, 'w'), ensure_ascii=False, indent=0)
print(f'в потоке {len(res)}, цепляющих в старте {start_A}/{start_slots} слотов, дальше {rest_A} на {rest_slots}; резерв отдельно {len(R_left)}')
