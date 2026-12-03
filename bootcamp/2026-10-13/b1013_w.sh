#!/bin/bash
set -e
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
J=/Users/anton/PokaTySpal/jobs/b1013; I=/Users/anton/PokaTySpal/in/b1013; cd $J
A=$I/GMT20261013-145232_Recording.m4a
ffmpeg -v error -y -i $A -vn -ac 1 -ar 16000 -c:a aac -b:a 48k audio.m4a
python3 signals.py audio.m4a silence.json
python3 signals.py audio.m4a silence_cut.json -35 1.2
K=$HOME/Downloads/transcribe/.groq_key_claude; [ -r "$K" ] || K=$HOME/PokaTySpal/.groq_key_claude
python3 groq_words.py audio.m4a silence.json 0 words.json --key "$K"
ffprobe -v error -show_entries format=duration -of csv=p=0 $A > dur.txt
echo WORDS_OK
ffmpeg -v error -y -i $I/GMT20261013-145232_Recording_2782x1322.mp4 -vf fps=1,scale=640:-2 -an -c:v libx264 -preset veryfast -crf 28 proxy_screen.mp4
ffmpeg -v error -y -i $A -vn -ac 1 -ar 8000 -f s16le aud8k.raw
echo PROXY_OK
