import subprocess,numpy as np,json
OFF=[0,2511.68,5456.768,6588.096,8994.581,11349.056]; LIM=[None,None,None,2406,None,None]
def stream(f,w,h):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    n=w*h*3
    while True:
        b=p.stdout.read(n)
        if len(b)<n: break
        yield np.frombuffer(b,np.uint8).reshape(h,w,3)
FE=[]; SM=[]; TH=[]
for n in range(1,7):
    k=0
    for P,T in zip(stream(f'px{n}.mp4',656,386),stream(f'th{n}.mp4',286,180)):
        if LIM[n-1] and k>=LIM[n-1]: break
        p=P.astype(np.int16); t=T.astype(np.int16); g=p.mean(2)
        edge=np.abs(p[2:40,574]-p[2:40,578]).mean()
        FE.append(dict(t=round(OFF[n-1]+k,2),part=n,edge=float(edge),mean=float(g.mean()),std=float(g.std()),tmean=float(t.mean()),tstd=float(t.mean(2).std())))
        SM.append(P[::4,::4].copy()); TH.append(T[::2,::2].copy()); k+=1
json.dump(FE,open('feat.json','w'))
np.save('small.npy',np.array(SM)); np.save('thumbs.npy',np.array(TH))
print(len(FE))
