import json,re
W=json.load(open('../fin2.json'));W=W if isinstance(W,list) else W['words']
def T(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}"
print(W[0],W[1]);out=[];cur=[]
for i,x in enumerate(W):
    cur.append(x);s=' '.join(c['w'] for c in cur);nx=W[i+1] if i+1<len(W) else None
    if nx is None or len(s)>58 or (len(s)>22 and re.search(r'[.?!]$',s)) or nx['t']-x.get('e',x['t']+.3)>.9:
        out.append((cur[0]['t'],min(x.get('e',x['t']+.5)+.25,nx['t'] if nx else 1e9),s));cur=[]
open('job/lesson.srt','w').write('\n'.join(f"{i+1}\n{T(a)} --> {T(b)}\n{s}\n" for i,(a,b,s) in enumerate(out)));print(len(out),out[:3])
