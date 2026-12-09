import subprocess,os
W='/home/claude/work/b1029/'
J='/Users/anton/PokaTySpal/jobs/b1029'
env=dict(os.environ,NB_SY='117',NB_FASTPNG='1',VENC='-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p')
base=subprocess.run(['python3','/home/claude/news_generator/bootcamp/nation_base.py','base',W+'edl.json',W+'gfx.json',J+'/cam.mp4',J+'/cam.mp4','/Users/anton/PokaTySpal/in/b1029/GMT20261029-160511_Recording.m4a',J],env=env,capture_output=True,text=True,check=True).stdout
open(W+'base.sh','w').write(base)
L=base.split('\n')
parts=[l for l in L if l.startswith('ok parts/p_')]
pre=['#!/bin/bash','export PATH=/opt/homebrew/bin:$PATH','ok(){ ffprobe -v error -show_entries format=duration -of csv=p=0 "$1" >/dev/null 2>&1; }','cd '+J]
open(W+'wA.sh','w').write('\n'.join(pre+[l.replace('parts/tmp.mov','parts/tmpA.mov') for l in parts])+'\necho WA_DONE\n')
open(W+'wB.sh','w').write('\n'.join(pre+[l.replace('parts/tmp.mov','parts/tmpB.mov') for l in reversed(parts)])+'\necho WB_DONE\n')
head=['#!/bin/bash','caffeinate -dimsu -w $$ &','export MINFREE=8']+L[1:5]+['JD='+J+'; mkdir -p "$JD/parts"; cd "$JD"','echo "start $(date +%T)"',
 'FREE=$(df -g "$HOME" | awk \'NR==2{print $4}\'); echo "free ${FREE}G"; [ "$FREE" -ge 12 ] || { echo "LOW_DISK ${FREE}G"; exit 9; }',
 'ok cam.mp4 || { echo NO_CAM; exit 5; }',
 'bash wA.sh > wA.log 2>&1 & PA=$!','bash wB.sh > wB.log 2>&1 & PB=$!','wait $PA $PB','echo "workers done $(date +%T)"']
rest=[l for l in L if l.startswith('for f in') or l.startswith('printf')]
V='-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p'; A='-c:a pcm_s16le -ar 48000 -ac 2'
tail=[f'ffmpeg -v error -y -i gfx/intro.mp4 -f lavfi -t 6.0 -i anullsrc=r=48000:cl=stereo -vf "scale=1920:1080,fps=25,format=yuv420p,fade=t=out:st=5.6:d=0.4" -t 6.0 {V} {A} pre.mov',
f'ffmpeg -v error -y -loop 1 -framerate 25 -t 6.0 -i gfx/end.png -f lavfi -t 6.0 -i anullsrc=r=48000:cl=stereo -vf "format=yuv420p,fade=t=in:d=0.45,fade=t=out:st=5.55:d=0.45" -shortest {V} {A} end.mov',
'''{ echo "file 'pre.mov'"; sed "s#^file '#file 'parts/#" parts/list.txt; echo "file 'end.mov'"; } > final_list.txt; wc -l final_list.txt''',
'FREE=$(df -g "$HOME" | awk \'NR==2{print $4}\'); echo "free before final ${FREE}G"; [ "$FREE" -ge 4 ] || { echo "LOW_DISK_FINAL ${FREE}G"; exit 9; }',
'mkdir -p /Users/anton/PokaTySpal/out/b1029','O=/Users/anton/PokaTySpal/out/b1029/урок_2026-10-29_FINAL.mp4',
'ffmpeg -v error -y -fflags +genpts -f concat -safe 0 -i final_list.txt -af highpass=f=70,afftdn=nf=-30,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$O.tmp.mp4" && mv "$O.tmp.mp4" "$O"',
'ffprobe -v error -show_entries format=duration -of csv=p=0 "$O"; echo "FINAL_OK $(date +%T)"',
'cd /Users/anton/PokaTySpal/out/b1029; mkdir -p qa',
'ffmpeg -nostdin -i "$O" -vf "scale=192:108,blackdetect=d=0.02:pix_th=0.06:pic_th=0.97" -af "silencedetect=n=-45dB:d=3.5,ebur128" -f null - 2>&1 | tr \'\\r\' \'\\n\' | grep -E "black_start|silence_end| I: " > qa/scan.txt || true',
'ffmpeg -nostdin -v error -y -i "$O" -vf scale=48:27,format=gray -f rawvideo qa/scan48.gray','echo QA_OK $(date +%T)']
open(W+'lesson.sh','w').write('\n'.join(head+parts+rest+tail)+'\n'); print(len(parts),'parts')
