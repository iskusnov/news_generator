import json,sys
E=json.load(open('/home/claude/work/b1029/edl.json'))['edl']
def v2s(v):
    v-=6
    for e in E:
        if e['rec']<=v<e['rec']+(e['src_out']-e['src_in']): return e['src_in']+v-e['rec']
def p(s): h,m,x=map(int,s.split(':')); return h*3600+m*60+x
if __name__=='__main__':
    from wtools import show
    for a in sys.argv[1:]:
        v,d=a.split('+'); s=v2s(p(v)); show(round(s,1),round(s+float(d),1))
