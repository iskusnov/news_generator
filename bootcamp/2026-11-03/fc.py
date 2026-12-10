# Проверка на выдумки (отдельный проход): цитаты «…» в текстах ищутся в словах Whisper;
# таймкоды ▶ сверяются с местом цитаты (видео-время = исходник через edl + 6 с заставки).
import json,re,sys,difflib
W='/home/claude/work/b1103/w/'
words=json.load(open(W+'words.json'))['words']
E=json.load(open(W+'edl.json'))['edl']
norm=lambda s: re.sub(r'[^а-яёa-z0-9 ]','',s.lower().replace('ё','е'))
toks=[norm(w['word']).strip() for w in words]
def s2v(t):
    for e in E:
        if e['src_in']-0.3<=t<=e['src_out']+0.3: return e['rec']+max(0,t-e['src_in'])+6
    return None
def find(q):
    qt=norm(q).split()
    if len(qt)<3: return None,1
    n=len(qt);best=(0,None)
    first=qt[0]
    for i,t in enumerate(toks):
        if t!=first and difflib.SequenceMatcher(None,t,first).ratio()<0.7: continue
        seg=toks[i:i+n+2]
        r=difflib.SequenceMatcher(None,' '.join(qt),' '.join(seg[:n])).ratio()
        if r>best[0]: best=(r,i)
    if best[0]<0.6:  # второй проход: любые окна
        for i in range(0,len(toks)-n,2):
            r=difflib.SequenceMatcher(None,' '.join(qt),' '.join(toks[i:i+n])).quick_ratio()
            if r>best[0]+0.15:
                r=difflib.SequenceMatcher(None,' '.join(qt),' '.join(toks[i:i+n])).ratio()
                if r>best[0]: best=(r,i)
    return best[1],best[0]
def hms(v): v=int(v); return f'{v//3600:02d}:{v%3600//60:02d}:{v%60:02d}'
rep=[]
for f in ['lecture.md','ai.md','hw.md']:
    txt=open(W+f).read()
    for m in re.finditer(r'«([^«»]{12,})»',txt):
        q=m.group(1)
        i,r=find(q)
        after=txt[m.end():m.end()+400]; before=txt[:m.start()]
        tcs=re.findall(r'▶ (\d\d:\d\d:\d\d)',before)
        tc=tcs[-1] if tcs else None
        v=s2v(words[i]['start']) if i is not None else None
        st='OK' if r>=0.75 else ('НЕТОЧНО' if r>=0.6 else 'НЕ НАЙДЕНО')
        rep.append((f,st,round(r,2),q[:90],tc,hms(v) if v else '-'))
ok=sum(1 for x in rep if x[1]=='OK')
print(f'цитат: {len(rep)}, дословно (≥0,75): {ok}')
for x in rep:
    if x[1]!='OK': print(*x,sep=' | ')
