# edl.json → edl2.json: паузы под заставки глав; SH — сдвиг старого времени по главам; fin2.json — слова в готовом времени
import json
E=json.load(open('edl.json'));out=[];rec=0;SH={};G={1:8.4,**{i:3.2 for i in range(2,12)}};last=None
def add(e):
    global rec
    e['rec']=round(rec,3);rec=round(rec+e['nf']/25,3);out.append(e)
for e in E:
    if e['ch']!=last:
        last=e['ch']
        if last in G:
            k=99 if last==1 else 100+last; SH[k]=round(rec,3); add(dict(gap=1,ch=k,nf=round(G[last]*25)))
        SH[last]=round(rec-e['rec'],3)
    add(dict(e))
SH[120]=round(rec,3);add(dict(gap=1,ch=120,nf=250))
json.dump(out,open('edl2.json','w'));
F=json.load(open('fin.json'))
for w in F:w['t']=round(w['t']+SH[w['ch']],2);w['e']=round(w['e']+SH[w['ch']],2)
json.dump(F,open('fin2.json','w'),ensure_ascii=False);json.dump({str(k):v for k,v in SH.items()},open('sh.json','w'));print(rec/60,SH)
