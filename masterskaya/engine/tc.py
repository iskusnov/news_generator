# таймкоды полной записи → таймкоды ролика
import json,re,sys
E=[e for e in json.load(open('../edl2.json')) if not e.get('gap') and e['ch']>0]
def m(s,tol=75):
    for e in E:
        if e['src_in']-.5<=s<=e['src_out']+.5: return e['rec']+max(0,s-e['src_in'])
    b=min(E,key=lambda e:min(abs(e['src_in']-s),abs(e['src_out']-s)));d=min(abs(b['src_in']-s),abs(b['src_out']-s))
    return b['rec']+(0 if abs(b['src_in']-s)<=abs(b['src_out']-s) else b['nf']/25) if d<=tol else None
f=lambda t:f"{int(t//60):02d}:{int(t%60):02d}"
