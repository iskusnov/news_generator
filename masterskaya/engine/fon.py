# чёрный виртуальный фон Zoom → светлый, пересвет мягче. python3 fon.py вход t0 dur выход
import cv2,numpy as np,subprocess,sys
src,t0,d,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
W,H=1280,720;n=W*H*3
p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-i',src,'-t',str(d),'-vf','fps=25','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-g','25','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=1-.16*(((xx-640)/900)**2+((yy-330)/700)**2)
BG=np.stack([v*205,v*214,v*221],2).astype(np.float32) # BGR, тёплый серо-бежевый
x=np.arange(256)/255.;lut=np.clip((x**1.25*.93)*255,0,255).astype(np.uint8)
k5=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))
while True:
    b=p.stdout.read(n)
    if len(b)<n: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    if f[:200,60:120].max()>40 or f[60:300,1100:1240].max()>40: q.stdin.write(f.tobytes());continue # не чёрный фон: другой человек
    g=cv2.GaussianBlur(f.max(2),(3,3),0);g[684:]=g[683]
    m=(g<9).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,k5)
    N,L,S,_=cv2.connectedComponentsWithStats(m,connectivity=4)
    bg=np.zeros((H,W),np.uint8)
    for i in range(1,N):
        x0,y0,w,h,a=S[i]
        if a>15000 and (x0==0 or y0==0 or x0+w==W): bg[L==i]=255
    N2,L2,S2,ce=cv2.connectedComponentsWithStats(m,connectivity=8)
    for i in range(1,N2):
        if 600<S2[i][4]<=60000 and ce[i][0]<460 and ce[i][1]>380: bg[L2==i]=255 # просвет между рукой и головой
    if f[600:684,1180:1205].max()<12: bg[640:,1200:]=255
    bg=cv2.dilate(bg,k5);al=cv2.GaussianBlur(bg,(7,7),0).astype(np.float32)[...,None]/255
    fg=lut[f].astype(np.float32)*np.array([.93,.98,1.0],np.float32)
    q.stdin.write(np.clip(fg*(1-al)+BG*al,0,255).astype(np.uint8).tobytes())
q.stdin.close();q.wait()
