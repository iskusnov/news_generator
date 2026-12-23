import json,re,bisect
W=json.load(open('words.json'))['words']; SIL=json.load(open('silence.json'))
n=lambda s:re.sub(r'[^а-яёa-z0-9-]','',s.lower().replace('ё','е'))
N=[n(w['word']) for w in W]
def find(t,ph,end=False):
    p=[n(x) for x in ph.split() if n(x)]; best=None
    for i in range(len(W)-len(p)+1):
        if abs(W[i]['start']-t)<14 and N[i:i+len(p)]==p:
            k=i+len(p)-1 if end else i; d=abs(W[k]['start']-t)
            if best is None or d<best[0]: best=(d,k)
    return best and best[1]
CUTS=[]  # (сек от, 'первые слова', сек до, 'последние слова') — вырезки внутри фраз: имена, оговорки
cutr=[]
for a,pa,b,pb in CUTS:
    i,j=find(a,pa),find(b,pb,True); assert i is not None and j is not None,(pa,i,j)
    cutr.append((W[i-1]['end']+.02 if W[i]['start']-W[i-1]['end']<.1 else W[i]['start']-.05, W[j+1]['start']-.03)); print('cut',pa,cutr[-1])
PAD_I,PAD_O=.10,.16; MAXP,KEEP=.85,.42
segs=[];bad=0
for l in open('keep.txt'):
    if l[0]=='#' or not l.strip(): continue
    ch,a,pa,b,pb=l.rstrip('\n').split('|')
    i,j=find(float(a),pa),find(float(b),pb,True)
    if i is None or j is None or j<i: print('MISS',l.strip(),i,j);bad+=1;continue
    segs.append((int(ch),i,j))
json.dump(segs,open('segs_idx.json','w'))
edl=[];rec=0
for gi,(ch,i,j) in enumerate(segs):
    s=W[i]['start']-min(PAD_I,max(.02,(W[i]['start']-W[i-1]['end'])/2)); 
    e=W[j]['end']+min(PAD_O,max(.03,(W[j+1]['start']-W[j]['end'])/2)) if j+1<len(W) else W[j]['end']
    # внутри: паузы по звуку и по словам
    cur=s
    ev=[(x,y,0) for x,y in SIL]+[(x,y,1) for x,y in cutr if x>s and y<e]
    for x,y,hard in sorted(ev):
        if y<=cur or x>=e: continue
        if hard:
            edl.append(dict(ch=ch,g=gi,src_in=round(cur,3),src_out=round(x,3)));cur=y;continue
        if y-x>MAXP and x>cur+.05 and y<e-.05:
            a2,b2=x+KEEP/2,y-KEEP/2
            if any(w['start']>=a2 and w['end']<=b2 for w in W[max(0,i-1):j+2]): continue
            edl.append(dict(ch=ch,g=gi,src_in=round(cur,3),src_out=round(a2,3)));cur=b2
    edl.append(dict(ch=ch,g=gi,src_in=round(cur,3),src_out=round(e,3)))
F=25
edl=[e for e in edl if e['src_out']-e['src_in']>=.12]
for e in edl:
    nf=max(1,round((e['src_out']-e['src_in'])*F)); e['nf']=nf; e['rec']=rec; rec=round(rec+nf/F,3)
json.dump(edl,open('edl.json','w'))
import collections
c=collections.OrderedDict()
for e in edl:c[e['ch']]=c.get(e['ch'],0)+e['nf']/F
print('bad',bad,'кусков',len(edl),'итого',round(rec/60,1),{k:round(v/60,1) for k,v in c.items()})
