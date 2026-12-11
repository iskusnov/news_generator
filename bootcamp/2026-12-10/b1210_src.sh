#!/bin/bash
set -e
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
J=/Users/anton/PokaTySpal/jobs/b1210; I=/Users/anton/PokaTySpal/in/b1210; cd $J
FREE=$(df -g "$HOME" | awk 'NR==2{print $4}'); echo "free ${FREE}G"
cp $I/avo.mp4 cam.mp4
ffmpeg -nostdin -v error -y -i $I/audio.m4a -vn -c:a aac -b:a 160k -ar 48000 full.m4a
# экран: без строки меню macOS (y 54..1544), по высоте 1080, поля по бокам; 25 к/с, ключевой кадр каждую секунду
ffmpeg -nostdin -v error -y -i $I/scr.mp4 -an -vf "crop=2380:1490:0:54,scale=-2:1080:flags=lanczos,pad=1920:1080:(ow-iw)/2:0:black,fps=25,setsar=1" -c:v h264_videotoolbox -b:v 8M -g 25 -fps_mode cfr scr.tmp.mp4 && mv scr.tmp.mp4 scr1080.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 scr1080.mp4
echo SRC_OK
