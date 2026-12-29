import json,re
n=lambda s:re.sub(r'[^а-яa-z0-9]','',s.lower().replace('ё','е'))
A=[dict(word=w['word'].strip(),start=w['start'],end=w['end']) for w in json.load(open('fw.json'))]
B=[dict(word=w['w'],start=w['t'],end=w['e']) for w in json.load(open('fin2.json'))]
R=[]  # участки, где берём первую расшифровку: [(от, до), …] в секундах готового ролика
def joint(t):
    best=None
    for i,a in enumerate(A):
        if abs(a['start']-t)>5: continue
        for j,b in enumerate(B):
            if abs(b['start']-a['start'])<1 and n(a['word'])==n(b['word']) and i+1<len(A) and j+1<len(B) and n(A[i+1]['word'])==n(B[j+1]['word']):
                d=abs(a['start']-t)
                if best is None or d<best[0]: best=(d,i,j)
    return best
out=[];p=0
for a,b in R:
    x=joint(a);y=joint(b)
    if not x or not y: print('нет стыка',a,b);continue
    out+=A[p:x[1]]+B[x[2]:y[2]];p=y[1]
out+=A[p:]
for u,v in zip(out,out[1:]):
    if v['start']<u['start']: v['start']=u['start']+.02
    v['end']=max(v['end'],v['start']+.05)
    u['end']=min(u['end'],v['start']) if u['end']>v['start'] else u['end']
json.dump(out,open('sub.json','w'),ensure_ascii=False);print(len(out))
