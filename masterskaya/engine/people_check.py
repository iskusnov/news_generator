import numpy as np,json
from PIL import Image
A=np.fromfile('id/all.raw',np.uint8).reshape(-1,18,32,3)
S=json.load(open('id/shots.json'));print(A.shape)
ref=A[[int(5*s['src'])+3 for s in S if 'src' in s and not s.get('hid')]].astype(np.int16)
med=np.median(ref,0);print(len(ref))
# сегменты по резким сменам
f=A.astype(np.int16);d=np.abs(f[1:]-f[:-1]).mean((1,2,3));cut=[0]+[i+1 for i in np.where(d>14)[0]]+[len(A)]
used=np.zeros(len(A),bool);ft=np.full(len(A),-1.)
for s in S:
    if 'src' in s and not s.get('hid'):
        a=int(np.floor(s['src']*5));b=int(np.ceil((s['src']+s['nf']/25)*5));used[a:b+1]=1;ft[a:b+1]=s['t']+(np.arange(a,b+1)[:len(ft[a:b+1])]/5-s['src'])
# внешний вид стен: верхние углы и края
def sig(x): return np.concatenate([x[...,:5,:6,:].mean((-3,-2)),x[...,:5,-6:,:].mean((-3,-2))],-1)
m=sig(med.astype(float));res=[]
for a,b in zip(cut,cut[1:]):
    u=[i for i in range(a,b) if used[i]]
    if not u: continue
    g=sig(f[u].astype(float)).mean(0);res.append((np.abs(g-m).max(),a,b,u[0],len(u),ft[u[0]]))
res.sort(reverse=True);print(len(res),m)
for r in res[:70]: print([round(float(x),1) for x in r])
im=Image.new('RGB',(16*128,10*76))
for k,r in enumerate(res[:160]): im.paste(Image.fromarray(A[(r[3]+min(r[4]//2,3))]).resize((126,72)),(k%16*128,k//16*76))
im.save('id/id.png')
