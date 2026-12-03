#!/bin/bash
# урок 20.10: камера лектора из галереи Zoom (плитка 640x360 меняет место) -> cam.mp4 1080x608, общий таймлайн
set -e
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
J=/Users/anton/PokaTySpal/jobs/b1020; I=/Users/anton/PokaTySpal/in/b1020; cd $J
ffmpeg -v error -y -i $I/GMT20261020-153944_Recording_gvo_1280x720.mp4 -filter_script:v $J/cam_filter.txt -an -c:v h264_videotoolbox -b:v 8M -g 25 $I/cam.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $I/cam.mp4
echo CAM_OK
