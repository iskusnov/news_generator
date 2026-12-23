# шоурил: куски готового урока + заставки. запуск в VM: python3 sr.py → sr/list.sh, sr/mix.wav
import json,numpy as np,wave
R=48000
SEG=[('c',18.56,27.24),('s','sa',3.8),('c',95.72,105.04),('c',112.0,115.24),('c',124.3,131.0),('c',685.68,702.0),('c',1793.4,1802.88),('c',640.4,647.24),('c',3118.04,3125.12),('s','sb',6.4),('c',3473.16,3483.72),('c',3925.88,3927.8),('s','sc',7.0)]
rd=lambda p,a=0,n=-1:(lambda w:(w.setpos(a),np.frombuffer(w.readframes(n if n>0 else w.getnframes()-a),'<i2').astype(np.float32))[1])(wave.open(p))
V=[];A=[];env=[];sh=['#!/bin/bash','export PATH=/opt/homebrew/bin:$PATH','cd $HOME/PokaTySpal/jobs/m1222']
E='-an -c:v h264_videotoolbox -b:v 9000k -maxrate 16000k -bufsize 16000k -profile:v high -bf 0 -g 50 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -video_track_timescale 12800'
for i,s in enumerate(SEG):
    if s[0]=='c':
        a=round(s[1]*25);n=round(s[2]*25)-a;x=rd('mix.wav',a*1920,n*1920).copy();f=700;x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);A.append(x);env.append(np.full(n*1920,.16))
        sh.append(f"ffmpeg -v error -nostdin -y -ss {a/25:.3f} -i final.mp4 -vf fps=25,setpts=PTS-STARTPTS -frames:v {n} {E} sr/p{i:02d}.mp4")
    else:
        n=round(s[2]*25);x=np.zeros(n*1920,np.float32);w=rd('snd/whoosh.wav')*.4;x[:len(w)]+=w;A.append(x);env.append(np.full(n*1920,.62))
        sh.append(f"ffmpeg -v error -nostdin -y -i M/{s[1]}.mp4 -vf fps=25,tpad=stop_mode=clone:stop_duration=2 -frames:v {n} {E} sr/p{i:02d}.mp4")
    V.append(n)
x=np.concatenate(A);e=np.concatenate(env);k=R//3;c=np.cumsum(np.concatenate([np.full(k,e[0]),e]));e=(c[k:]-c[:-k])/k
m=rd('snd/srbed.wav')[:len(x)].copy();m[-R*2:]*=np.linspace(1,0,R*2);m=np.pad(m,(0,len(x)-len(m)))
y=np.clip(x+m*e,-32000,32000).astype('<i2');w=wave.open('sr/mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes(y.tobytes());w.close()
open('sr/f.txt','w').write(''.join(f"file 'p{i:02d}.mp4'\n" for i in range(len(SEG))))
sh.append("ffmpeg -v error -nostdin -y -f concat -safe 0 -i sr/f.txt -i sr/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000 -c:a aac -b:a 192k -movflags +faststart sr/shouril.mp4; ffprobe -v error -show_entries stream=duration,nb_frames -of csv sr/shouril.mp4")
open('sr/sr.sh','w').write('\n'.join(sh)+'\n');print(sum(V)/25,sum(V))
