import json,re,glob
nz=lambda x: re.sub(r'[^\wё-]','',x.lower().replace('ё','е'))
CX=540
class L:
    def __init__(s,d='.'):
        s.d=d; s.S={x['id']:x for x in json.load(open(d+'/specs_motion.json'))}
    def W(s,sid): return [w for c in s.S[sid]['chunks'] for w in c['words']]
    def t(s,sid,ph,after=0):
        Wd=s.W(sid); p=[nz(x) for x in ph.split()]
        for i in range(len(Wd)):
            if Wd[i]['s']>=after and all(i+k<len(Wd) and nz(Wd[i+k]['t'])==p[k] for k in range(len(p))): return Wd[i]['s']
        raise ValueError(f'{sid}: нет «{ph}» после {after}')
    def words(s,sid,a,b): return ' '.join(f"{w['t']}[{w['s']:.1f}]" for w in s.W(sid) if a<=w['s']<b)
    def add(s,sid,i,*actors):
        x=s.S[sid]['scenes'][i]; key='actors' if x['kind']=='stage' else 'items' if x['kind']=='steps' else 'lines'
        x[key]+=list(actors)
    def split(s,sid,at,*actors,out=None):
        import copy
        sc=s.S[sid]['scenes']; key=lambda x:'actors' if x['kind']=='stage' else 'items' if x['kind']=='steps' else 'lines'
        i=max(k for k,x in enumerate(sc) if x['at']<=at+0.01); x=sc[i]
        if out is None: out=x['out']
        assert out<=x['out']+0.01,(sid,'out за пределами сцены',out,x['out'])
        els=x.get(key(x)) or []
        mid=[e for e in els if at-0.2<=e['at']<out]
        assert not mid,(sid,'элементы внутри вставки',[(e.get('t'),e['at']) for e in mid])
        new={'kind':'stage','at':at,'out':out,'actors':list(actors)}
        pre=[e for e in els if e['at']<at-0.2]; post=[e for e in els if e['at']>=out]
        parts=[]
        if at-x['at']>0.3: x1=copy.deepcopy(x); x1['out']=at; x1[key(x)]=pre; parts.append(x1)
        else: assert not pre
        parts.append(new)
        if x['out']-out>0.3: x2=copy.deepcopy(x); x2['at']=out; x2[key(x)]=post; parts.append(x2)
        else: assert not post,(sid,'хвост без места',post)
        sc[i:i+1]=parts
    def cut(s,sid,at):
        import copy
        sc=s.S[sid]['scenes']; i=max(k for k,x in enumerate(sc) if x['at']<=at+0.01); x=sc[i]
        key='actors' if x['kind']=='stage' else 'items' if x['kind']=='steps' else 'lines'
        x2=copy.deepcopy(x); x2['at']=at; x2[key]=[e for e in x[key] if e['at']>=at-0.05]; x[key]=[e for e in x[key] if e['at']<at-0.05]; x['out']=at
        sc.insert(i+1,x2); return i
    def setpos(s,sid,i,t,**kw):
        for e in (s.S[sid]['scenes'][i].get('actors') or []):
            if e.get('t')==t: e.update(kw); return
        raise KeyError(t)
    def save(s):
        for sid,x in s.S.items():
            sc=x['scenes']
            for a,b in zip(sc,sc[1:]): assert a['at']<a['out']<=b['at']+0.01,(sid,a['at'],a['out'],b['at'])
            for y in sc:
                for e in (y.get('actors') or y.get('items') or []):
                    if not (y['at']-0.01<=e['at']<=y['out']-0.3): print('WARN',sid,e.get('t'),round(e['at'],2),y['at'],y['out'])
            x['pv']=[1.0]+[round((y['at']+y['out'])/2,2) for y in sc[1:]]+[round(x['dur']-0.8,2)]
            json.dump(x,open(f"{s.d}/{sid}.spec.json",'w'),ensure_ascii=False,indent=1)
        json.dump(list(s.S.values()),open(s.d+'/specs_motion.json','w'),ensure_ascii=False)
def A(k,**kw): kw['k']=k; return kw
def I(t,i,at,mark=None):
    d={'t':t,'i':i,'at':at}
    if mark: d['mark']=mark
    return d
