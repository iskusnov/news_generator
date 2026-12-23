# План кадра: шоты камеры + сцены → shots.json, ext.json (докуда рендерить сцену), sfx.json
import json,os,numpy as np,bisect
E=json.load(open('../edl2.json'));S=json.load(open('scenes.json'));F=np.array(json.load(open('../face.json')))[:,:5]
W=json.load(open('../words.json'))['words'];ws=np.array([w['start'] for w in W]);we=np.array([w['end'] for w in W])
sn=lambda x:round(round(x*25)/25,2)
END=E[-1]['rec']+E[-1]['nf']/25
gaps=[(sn(e['rec']),sn(e['rec']+e['nf']/25)) for e in E if e.get('gap')]
S.sort(key=lambda s:s['t0'])
# ручные правки плана после просмотра финала (overrides.json, необязательный):
# tm_drop — события, где меняется только заголовок: ради них панель не держим; tm_add — события внутри рамок, план их сам не видит;
# t0/t1 — другое начало или конец сцены; changed — сцены, перерисованные после рендера: планы с ними получают новые имена
OV=json.load(open('overrides.json')) if os.path.exists('overrides.json') else {}
R4=set(OV.get('changed',[]))
for s in S:
    i=s['id']
    if i in OV.get('t1',{}): s['t1']=OV['t1'][i]
    if i in OV.get('t0',{}): s['clipt']=s['t0'];s['t0']=OV['t0'][i];s['tm']=[x for x in s['tm'] if x>s['t0']-.76]
    s['tm']=sorted({x for x in s['tm'] if not any(abs(x-h)<.06 for h in OV.get('tm_drop',{}).get(i,()))}|set(OV.get('tm_add',{}).get(i,())))
B=[s for s in S if s['L']!='O'];O=[s for s in S if s['L']=='O']
# «дышащий» разворот: если на панели ничего не происходит, Саша возвращается на весь кадр, к следующему слову панель выезжает снова
NB=[]
for s in B:
    if s['L']!='S': NB.append(s);continue
    ev=[x for x in s['tm'] if x<s['t1']-.3] or [s['t0']]
    st=s['t0'];part=0
    if len(ev)>1 and ev[1]-ev[0]>3.6 and not any(abs(o['t1']-s['t0'])<1.7 for o in B if o is not s): # заголовок без содержимого держать на экране незачем
        st=sn(ev[1]-1.5);ev=ev[1:]
    for x,y in zip(ev,ev[1:]):
        if y-x>10.5 and x+5.5-st>5:
            q=dict(s);q.update(t0=st,t1=sn(x+5.5),clip0=s.get('clipt',s['t0']),ev=[v for v in s['ev'] if st<=v[1]<x+5.5]);NB.append(q);st=sn(y-.9)
    q=dict(s);q.update(t0=st,clip0=s.get('clipt',s['t0']),ev=[v for v in s['ev'] if st<=v[1]])
    if s['t1']-ev[-1]>9.5: q['t1']=sn(ev[-1]+7.5)
    NB.append(q)
B=NB
for i_ in [s for s in B if s['L']=='I']: # вставка внутри разворота делит его на две части
    for s in list(B):
        if s['L']=='S' and s['t0']<i_['t0']-.5 and s['t1']>i_['t1']+.5:
            q=dict(s);q.update(t0=i_['t1'],ev=[v for v in s['ev'] if v[1]>=i_['t1']]);s['t1']=i_['t0'];B.append(q)
B.sort(key=lambda s:s['t0'])
# главы не пересекать
for s in B+O:
    if s['ch']<99:
        for a,b in gaps:
            if s['t0']<a<s['t1']: s['t1']=a
            if a<=s['t0']<b: s['t0']=b; print('сдвиг старта',s['id'])
for i,s in enumerate(B):
    s['si']=True;s['so']=True
for p,q in zip(B,B[1:]):
    d=q['t0']-p['t1']
    lim=1.6 if p['L']=='S' else .9
    if d<lim: 
        if d<-.02: print('наезд',p['id'],q['id'],round(d,2))
        p['t1']=q['t0'];p['so']=False;q['si']=False
for s in O:
    for b in B:
        if b['t0']<s['t1'] and b['t1']>s['t0']:
            if b['t0']>s['t0']: s['t1']=min(s['t1'],b['t0'])
            else: s['t0']=max(s['t0'],b['t1']+.4 if b['so'] else b['t1'])
            print('подпись поджата',s['id'],b['id'],round(s['t1']-s['t0'],1))
TR=.52
ext={}
for s in O+B: ext[s['id']]=max(ext.get(s['id'],0),s['t1']+(TR if s['L']=='S' and s['so'] else 0)+.08)
_={s['id']:s['t1']+(TR if s['L']=='S' and s['so'] else 0)+.08 for s in O+B}
json.dump(ext,open('ext.json','w'))
# режим: где вид «split»
def on(s): # (вход, выход) перехода камеры
    return (s['t0'],s['si'],s['t1'],s['so'])
# S-цепочки: непрерывные группы S; I внутри — камера не видна
ramps=[] # (t, +1/-1, dur)
for i,s in enumerate(B):
    if s['L']!='S':continue
    prev=B[i-1] if i else None;nxt=B[i+1] if i+1<len(B) else None
    pS=prev and prev['t1']==s['t0'] and prev['L']=='S';nS=nxt and nxt['t0']==s['t1'] and nxt['L']=='S'
    if not pS: ramps.append((s['t0'],1,TR if s['si'] else 0))
    if not nS: ramps.append((s['t1'],-1,TR if s['so'] else 0))
ramps.sort()
# шоты
I=[(s['t0'],s['t1'],s['id']) for s in B if s['L']=='I']
shots=[];z=0;prevsrc=None
def face(a,b):
    q=F[(F[:,0]>=a-.3)&(F[:,0]<=b+.3)&(F[:,4]>0)]
    if len(q)<1: return None
    return float(np.median(q[:,1]+q[:,3]/2)),float(np.median(q[:,2]+q[:,4]/2)),float(np.median(q[:,4]))
last=(650,332,350)
G8=np.array(json.load(open('../face.json')));PP=[] # тон фона холоднее, чем у ведущего → в кадре участник
for r in G8[(G8[:,5]-G8[:,7]>3)&(G8[:,0]>1000)]:
    if PP and r[0]-PP[-1][1]<1.2: PP[-1][1]=r[0]
    else: PP.append([r[0],r[0]])
PP=[(a-.35,b+.35) for a,b in PP]
# проверено глазами по 5 кадрам/с (id/): остальные окна участников
PP+=[(a-.28,b+.28) for a,b in json.load(open('people.json'))]
PP.sort();q_=[list(PP[0])]
for a,b in PP[1:]:
    if a<=q_[-1][1]+.6: q_[-1][1]=max(q_[-1][1],b)
    else: q_.append([a,b])
PP=[tuple(x) for x in q_]
for e in E:
    a=sn(e['rec']);b=sn(e['rec']+e['nf']/25)
    cuts=[a]
    if not e.get('gap'):
        # длинный кусок: сменить крупность на паузе
        x=a
        while b-x>15:
            best=None
            for i in range(len(W)-1):
                t=(we[i]+ws[i+1])/2-e['src_in']+a
                if x+7.5<t<min(x+15,b-4):
                    g=ws[i+1]-we[i];sc=g*3-abs(t-x-10.5)*.05
                    if best is None or sc>best[0]:best=(sc,t)
            if not best:break
            x=sn(best[1]);cuts.append(x)
    cuts.append(b)
    for u,v in zip(cuts,cuts[1:]):
        # резать по границам полных вставок
        pts=sorted({u,v,*[p for i in I for p in i[:2] if u<p<v]})
        zz=z
        for m,n in zip(pts,pts[1:]):
            ins=next((i for i in I if i[0]<=m+.001 and i[1]>=n-.001),None)
            nf=round((n-m)*25)
            if nf<=0:continue
            if ins: shots.append(dict(t=m,nf=nf,ins=ins[2]));continue
            if e.get('gap'): raise SystemExit(('дыра в заставке',m,n))
            sa=e['src_in']+m-a
            cc=sorted({m,n,*[sn(m+q-sa) for w_ in PP for q in w_ if sa+.1<q<sa+(n-m)-.1]})
            for m2,n2 in zip(cc,cc[1:]):
                s2=sa+m2-m;hid=any(w_[0]<s2+(n2-m2)/2<w_[1] for w_ in PP);nf=round((n2-m2)*25)
                f=(None if hid else face(s2,s2+n2-m2)) or last;last=f
                shots.append(dict(t=m2,nf=nf,src=round(s2,3),f=[round(q) for q in f],z=zz,ch=e['ch'],**({'hid':1} if hid else {})))
        z^=1
i=1
while i<len(shots)-1: # чужое окно на долю секунды рядом со вставкой: вставка просто длиннее
    s=shots[i]
    if s.get('hid') and s['nf']<=14 and not any(b['L']=='S' and b['t0']<=s['t']+.01 and b['t1']>=s['t']+s['nf']/25-.01 for b in B):
        if 'ins' in shots[i-1]: shots[i-1]['nf']+=s['nf'];shots.pop(i);continue
        if 'ins' in shots[i+1]: shots[i+1]['nf']+=s['nf'];shots[i+1]['t']=s['t'];shots.pop(i);continue
    i+=1
D=700
Z=[1.0,1.11]
for i,s in enumerate(shots):
    if 'ins' in s: s['name']=f"i{'4' if s['ins'] in R4 else ''}_{s['ins']}_{round((s['t']-next(x['t0'] for x in B if x['id']==s['ins']))*25)}_{s['nf']}";continue
    t0,t1=s['t'],s['t']+s['nf']/25
    k=1920*Z[s['z']]/1216;fx,fy,_=s['f']
    if s['f'][2]>470: k=1920/1216
    H=720*k;Wd=1280*k
    y=min(max(fy*k-(430 if s['z'] else 470),0),684*k-1080);y=max(y,0)
    q_=F[(F[:,0]>=s['src']-.3)&(F[:,0]<=s['src']+s['nf']/25+.3)&(F[:,4]>0)] # макушка в кадре на всём плане
    if len(q_)>2 and not s.get('hid'):
        top_=np.percentile(q_[:,2]-.12*q_[:,4],12)
        if (top_*k-y)<20 and k>1920/1216: k=1920/1216;H=720*k;Wd=1280*k;full=0;y=min(max(fy*k-430,0),684*k-1080)
        y=max(0,min(y,top_*k-30))
    full=min(0,max(960-fx*k,1920-Wd)); split=min(1200,max(1560-fx*k,1920-Wd))
    def path(kind):
        q=F[(F[:,0]>=s['src']-.6)&(F[:,0]<=s['src']+s['nf']/25+.6)&(F[:,4]>0)] if not s.get('hid') else []
        cl=lambda v:min(0,max(960-v*k,1920-Wd)) if kind=='f' else min(1200,max(1560-v*k,1920-Wd))
        if len(q)<4: return None
        c=q[:,1]+q[:,3]/2;tt=q[:,0]-s['src'];n_=len(c)
        hw=2;c=np.array([np.median(c[max(0,i-hw):i+hw+1]) for i in range(n_)])
        h=[];cur=np.median(c[:4]);db=45 if kind=='s' else 90
        for v in c:
            if v>cur+db: cur=v-db*.35
            elif v<cur-db: cur=v+db*.35
            h.append(cur)
        g=np.arange(0,s['nf']/25+.9,.8);h=np.array(h)
        w=np.exp(-((g[:,None]-tt[None,:]+.25)/(.8 if hw else .35))**2)+1e-9;y_=(w*h).sum(1)/w.sum(1)
        v=[round(cl(a)) for a in y_]
        v0=round(cl(fx));raw=[cl(a) for a,t_ in zip(c,tt) if -.1<t_<s['nf']/25+.1]
        if not raw or max(abs(a-v0) for a in raw)<(105 if kind=='s' else 230): return None
        ex_=str(v[-1])
        for i_ in range(len(g)-2,-1,-1):
            if v[i_]==v[i_+1] and ex_==str(v[i_+1]): continue
            ex_=f"if(lt(t,{g[i_+1]:.1f}),{v[i_]}+{v[i_+1]-v[i_]}*(t-{g[i_]:.1f})/0.8,{ex_})"
        return ex_
    # состояние
    st=sum(r[1] for r in ramps if r[0]+r[2]<=t0+.001);ex=str(st)
    for t,sg,d in ramps:
        if d and t<t1 and t+d>t0+.001: ex+=f"{'+' if sg>0 else '-'}(st(0,clip((t-{round(t-t0,3)})/{d},0,1))*0+ld(0)*ld(0)*(3-2*ld(0)))"
        elif not d and t0+.001<t<t1-.001: ex+=f"{'+' if sg>0 else '-'}gte(t,{round(t-t0-.01,3)})"
    s.update(k=round(k,4),W=int(Wd/2)*2,H=int(H/2)*2,y=int(y),x=(f"{D}-({pt})" if (pt:=path('s') if ex=='1' else path('f') if ex=='0' else None) else f"{D}-({round(full,1)}+({round(split-full,1)})*({ex}))"))
    ov=[]
    for q in B:
        if q['L']=='S':
            e1=q['t1']+(TR if q['so'] else 0)
            if q['t0']<t1-.001 and e1>t0+.001:
                a=q['t0']-t0;px='0'
                if q['si'] and a+TR>0: px=f"-1200*pow(1-clip((t-{round(a,3)})/{TR},0,1),3)"
                if q['so'] and q['t1']<t1+.0: px+=f"-1200*pow(clip((t-{round(q['t1']-t0,3)})/{TR},0,1),2)"
                ov.append(dict(id=q['id'],L='S',off=round(q['t0']-q['clip0'],2),a=round(a,3),b=round(e1-t0,3),x=px))
    for q in O:
        if q['t0']<t1-.001 and q['t1']>t0+.001 and q['t1']-q['t0']>1: ov.append(dict(id=q['id'],L='O',a=round(q['t0']-t0,3),b=round(q['t1']-t0,3),oy=q.get('oy',0)))
    if s.get('hid'):
        if ov and all(o['L']=='S' for o in ov):
            s['mid']=1
            for o in ov[1:]: o['x']='360'
            ov[0]['x']='360*(1-pow(1-clip(t/0.45,0,1),3))' if not (i and shots[i-1].get('mid')) else '360'
        else:
            g0=6056.6+(0 if not(i and shots[i-1].get('hid')) else s['t']-shots[i-1]['t']);s['src']=round(g0,3);print('подмена на слушающего ведущего',s['t'],[o['id'] for o in ov])
    s['ov']=ov
    import hashlib
    s['name']='c_'+hashlib.md5(json.dumps([s['src'],s['nf'],s['x'],s['y'],s['W'],ov]+(['mid2'] if s.get('mid') else [])+(['r4'] if any(o['id'] in R4 for o in ov) else [])).encode()).hexdigest()[:12]
tot=sum(s['nf'] for s in shots);print('шотов',len(shots),'кадров',tot,'надо',round(END*25))
t=0
for s in shots: assert abs(s['t']-t)<.021,(s['t'],t); t+=s['nf']/25
json.dump(shots,open('shots.json','w'),ensure_ascii=False)
fx=[]
T={s['id']:s for s in S}
for s in B:
    if s['L']=='S' and s['si']: fx.append(('whoosh',s['t0']))
    if s['L']=='I' and s['ch']<99: fx.append(('whoosh',s['t0']))
    for n,t in s['ev']:
        if s['t0']-.01<=t<s['t1']-.2: fx.append((n,round(t,2)))
json.dump(sorted(fx,key=lambda q:q[1]),open('sfx.json','w'))
sp=sum(s['t1']-s['t0'] for s in B if s['L']=='S');ii=sum(s['t1']-s['t0'] for s in B if s['L']=='I');print('split',round(sp/60,1),'insert',round(ii/60,1),'всего',round(END/60,1))
G=np.array(json.load(open('../face.json')))
med=np.array([153,175,180])
for s in shots:
    if 'ins' in s: continue
    n=s['nf']/25
    q=G[(G[:,0]>=s['src']-.2)&(G[:,0]<=s['src']+n+.2)]
    bad=[r[0] for r in q if (r[5:8].mean()<75 or r[5:8].mean()>215 or r[3]==0)]
    if bad and not(s['ch']==1 and s['t']>148): print('ГЛАЗАМИ',s['t'],s['ch'],[round(s['t']+x-s['src'],1) for x in bad],'src',bad[:3],q[0][5:8])
