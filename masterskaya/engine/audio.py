# звук: куски из src.wav по edl2 (склейки с фейдом 12 мс) + музыка заставок + звуки графики → mix.wav
import json,numpy as np,wave,sys
R=48000;E=json.load(open('edl2.json'));FX=json.load(open('sfx.json'))
N=sum(e['nf'] for e in E)*R//25
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)
w=wave.open('src.wav');off=44
src=np.memmap('src.wav',dtype='<i2',mode='r',offset=int(open('src.wav','rb').read(4096).find(b'data'))+8)
o=np.zeros(N,np.float32);p=0
for e in E:
    n=e['nf']*R//25
    if e.get('gap'):
        x=rd({99:'snd/intro.wav',120:'snd/outro.wav'}.get(e['ch'],'snd/chap.wav'))[:n]*.55;o[p:p+len(x)]+=x
    else:
        a=int(round(e['src_in']*R));m=min(n,int(round((e['src_out']-e['src_in'])*R)));x=src[a:a+m].astype(np.float32);f=min(576,m//3)
        x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);o[p:p+m]+=x
    p+=n
S={k:rd(f'snd/{k}.wav') for k in('whoosh','thump','pop','slide')};G=dict(whoosh=.5,thump=.42,pop=.4,slide=.4);last={}
for k,t in FX:
    if t-last.get(k,-9)<.25: continue
    last[k]=t;i=int(max(0,t)*R);x=S[k]*G[k];e=min(N,i+len(x));o[i:e]+=x[:e-i]
np.clip(o,-32000,32000,out=o)
v=wave.open('mix.wav','wb');v.setnchannels(1);v.setsampwidth(2);v.setframerate(R)
for i in range(0,N,R*60): v.writeframes(o[i:i+R*60].astype('<i2').tobytes())
v.close();print(N/R/60)
