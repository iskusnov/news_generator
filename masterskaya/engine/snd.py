import numpy as np,wave
R=48000;rng=np.random.default_rng(3)
def save(n,x,g=1):
    x=np.clip(x*g,-1,1);w=wave.open(f'snd/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
def lp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/(1+(f/fc)**4)**.5,len(x))
def bar(f,d=1.4,v=1):  # маримба
    t=np.arange(int(R*d))/R
    return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.2)+.28*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*13)+.08*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*30))*np.minimum(1,t*700)
def bass(f,d=.5): 
    t=np.arange(int(R*d))/R;return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t*300)
def brush():
    t=np.arange(int(R*.12))/R;x=rng.normal(size=len(t));return (x-lp(x,4000))*np.exp(-t*45)
def room(x):
    n=int(R*1.1);h=rng.normal(size=n)*np.exp(-np.arange(n)/R*5.5);h=lp(h,3500);h/=np.sqrt((h**2).sum())
    N=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)[:len(x)];return x+.16*y
m=lambda n:440*2**((n-69)/12)
def mel(T,ev,bs,step,br=True):
    x=np.zeros(int(R*T)+R*2)
    def put(y,t,g): i=int(t*R);x[i:i+len(y)]+=y[:len(x)-i]*g
    for t,n in ev: 
        for k in(n if isinstance(n,tuple) else(n,)): put(bar(m(k)),t*step,.30)
    for t,n in bs: put(bass(m(n)),t*step,.34)
    if br:
        i=1
        while i*step<T-1.6: put(brush(),i*step,.06 if i%2 else .02);i+=1
    x=room(x)[:int(R*T)];f=int(R*.5);x[-f:]*=np.linspace(1,0,f)**1.5;return x
s=.25
A=[(0,72),(1.5,76),(3,79),(4,81),(5.5,79),(7,76),(8,74),(9.5,77),(11,81),(12,79),(13.5,76),(15,74),(16,72),(17.5,76),(19,79),(20,84),(22,83),(23,79),(24,(72,76,84))]
save('intro',mel(8.4,A,[(0,48),(4,55),(8,50),(12,55),(16,48),(20,53),(22,55),(24,48)],s),.8)
save('chap',mel(3.2,[(0,79),(1,76),(2,79),(4,(72,76,84))],[(0,55),(4,48)],s,False),.75)
save('outro',mel(10,A[:12]+[(16,72),(18,76),(20,79),(22,81),(24,79),(28,(72,76,84))],[(0,48),(4,55),(8,50),(12,55),(16,48),(20,53),(24,55),(28,48)],s),.8)
t=np.arange(int(R*.5))/R;x=rng.normal(size=len(t));y=lp(x,2600)-lp(x,500);e=np.sin(np.pi*np.clip(t/.42,0,1))**2;save('whoosh',y*e,.32)
t=np.arange(int(R*.35))/R;save('thump',np.sin(2*np.pi*(62*t+22*(1-np.exp(-t*30))/30*4))*np.exp(-t*16)*.8+lp(rng.normal(size=len(t)),1800)*np.exp(-t*70)*.5,.6)
t=np.arange(int(R*.12))/R;save('pop',np.sin(2*np.pi*(520*t+900*t*t))*np.exp(-t*42)*np.minimum(1,t*900),.28)
t=np.arange(int(R*.28))/R;x=rng.normal(size=len(t));y=lp(x,3800)-lp(x,1200);save('slide',y*np.sin(np.pi*np.clip(t/.24,0,1))**2,.16)
