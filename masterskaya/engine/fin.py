import json
W=json.load(open('words.json'))['words'];E=json.load(open('edl.json'))
out=[]
for k,e in enumerate(E):
    for w in W:
        m=(w['start']+w['end'])/2
        if e['src_in']-.02<=m<=e['src_out']+.02: out.append(dict(w=w['word'].strip(),t=round(e['rec']+max(0,w['start']-e['src_in']),2),e=round(e['rec']+max(0,w['end']-e['src_in']),2),ch=e['ch'],k=k))
json.dump(out,open('fin.json','w'),ensure_ascii=False)
line='';t0=None;ch=None
for a,b in zip(out,out[1:]+[None]):
    if a['ch']!=ch: ch=a['ch'];print('## ch',ch)
    if not line:t0=a['t']
    line+=a['w']+' '
    if b is None or b['ch']!=ch or len(line)>150 or (a['w'][-1] in '.?!' and len(line)>60): print(round(t0,1),line);line=''
