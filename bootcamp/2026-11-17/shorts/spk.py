import re,bisect
P=[]
cur=None
for p in open('/home/claude/news_generator/bootcamp/2026-11-17/transcript_2026-11-17.md').read().split('\n\n'):
    m=re.match(r'`(\d\d):(\d\d):(\d\d)` (?:\*\*([^*]+):\*\*)?',p)
    if not m: continue
    t=int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3))
    if m.group(4): cur=m.group(4)
    P.append((t,cur))
T=[x[0] for x in P]
def spk(t):
    i=bisect.bisect_right(T,t+0.5)-1; return P[max(i,0)][1]
def others(a,b):
    return sorted({s for t,s in P if a-1<=t<=b and s and not any(x in s for x in ('Барышников','Овчинников','Михаил','Николай'))})
