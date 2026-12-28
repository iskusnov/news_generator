# субтитры: слова готового звука (fw.json) + правки распознавания (fixes.txt: «было → стало»)
import json,re
W=[dict(w=w['word'].strip(),t=w['start'],e=w['end']) for w in json.load(open('../fw.json'))]
for i in range(1,len(W)):
    if W[i]['w'] in('-','–','—'): W[i-1]['w']=W[i-1]['w'].rstrip(',')+' —';W[i]['w']=''
W=[x for x in W if x['w']]
n=lambda s:re.sub(r'[^а-яa-z0-9]','',s.lower().replace('ё','е'))
def rep(a,b):
    global W
    A=[n(x) for x in a.split() if n(x)];c=0;i=0
    while i<=len(W)-len(A):
        if [n(x['w']) for x in W[i:i+len(A)]]==A:
            B=b.split();t0,t1=W[i]['t'],W[i+len(A)-1]['e'];tail=re.search(r'[,.?!…]*$',W[i+len(A)-1]['w'])[0]
            N=[dict(w=x,t=t0+(t1-t0)*k/len(B),e=t0+(t1-t0)*(k+1)/len(B)) for k,x in enumerate(B)]
            if N and not re.search(r'[,.?!…]$',N[-1]['w']): N[-1]['w']+=tail
            if not N and tail in('.','?','!') and i and not re.search(r'[.?!]$',W[i-1]['w']): W[i-1]['w']=W[i-1]['w'].rstrip(',')+tail
            W[i:i+len(A)]=N;i+=len(N);c+=1
        else:i+=1
    return c
for l in open('fixes.txt'):
    if '→' in l:
        a,b=[x.strip() for x in l.split('→')];c=rep(a,b)
        if not c: print('нет:',a)
W=[x for x in W if n(x['w'])]
for i in range(1,len(W)):
    a,b=W[i-1],W[i]
    if not re.search(r'[.?!:«»]$',a['w']) and re.match(r'[А-ЯЁ]',b['w']):
        b['w']=b['w'][0].lower()+b['w'][1:]
        if a['w'][-1]!=',' and a['w'][-1]!='—' and n(b['w']) in('но','а','что','чтобы','потому','который','которые','когда','куда'): a['w']+=','
for i,x in enumerate(W):
    if i and re.search(r'[.?!]$',W[i-1]['w']): x['w']=x['w'][0].upper()+x['w'][1:]
def T(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}"
out=[];cur=[]
for i,x in enumerate(W):
    cur.append(x);s=' '.join(c['w'] for c in cur);nx=W[i+1] if i+1<len(W) else None
    if nx is None or len(s)+len(nx['w'])>78 or (len(s)>24 and re.search(r'[.?!]$',s)) or (len(s)>52 and s[-1]==',') or nx['t']-x['e']>.9:
        if len(s)>42:
            k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        out.append([cur[0]['t'],min(x['e']+.35,nx['t'] if nx else 1e9),s]);cur=[]
open('job/lesson.srt','w').write('\n'.join(f"{i+1}\n{T(a)} --> {T(b)}\n{s}\n" for i,(a,b,s) in enumerate(out)))
open('/tmp/sub.txt','w').write('\n'.join(s.replace('\n',' ') for _,_,s in out));print(len(out))
