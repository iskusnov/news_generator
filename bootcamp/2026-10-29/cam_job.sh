#!/bin/bash
set -e
export PATH=/opt/homebrew/bin:$PATH
cd /Users/anton/PokaTySpal/jobs/b1029
FREE=$(df -g "$HOME" | awk 'NR==2{print $4}'); echo "free ${FREE}G"
VF=$(cat cam_filter.txt)
ffmpeg -nostdin -v error -y -i /Users/anton/PokaTySpal/in/b1029/GMT20261029-160511_Recording_gvo_1280x720.mp4 -filter_complex "$VF" -map "[v]" -an -c:v h264_videotoolbox -b:v 5M -g 25 -fps_mode passthrough -movflags +faststart cam.tmp.mp4 && mv cam.tmp.mp4 cam.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 cam.mp4
ffmpeg -v error -y -i cam.mp4 -vf fps=1,scale=320:-2 -an -c:v libx264 -preset veryfast -crf 30 proxy_cam.mp4
echo CAM_OK
