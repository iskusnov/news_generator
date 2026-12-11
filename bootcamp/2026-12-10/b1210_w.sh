#!/bin/bash
set -e
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
J=/Users/anton/PokaTySpal/jobs/b1210; I=/Users/anton/PokaTySpal/in/b1210; mkdir -p $J; cd $J
cp /Users/anton/PokaTySpal/keep/groq_words.py /Users/anton/PokaTySpal/keep/signals.py .
FREE=$(df -g "$HOME" | awk 'NR==2{print $4}'); echo "free ${FREE}G"
ffmpeg -v error -y -i $I/audio.m4a -vn -ac 1 -ar 16000 -c:a aac -b:a 48k audio.m4a
python3 signals.py audio.m4a silence.json
python3 signals.py audio.m4a silence_cut.json -35 1.2
K=$HOME/Downloads/transcribe/.groq_key_claude; [ -r "$K" ] || K=$HOME/PokaTySpal/.groq_key_claude
python3 groq_words.py audio.m4a silence.json 0 words.json --key "$K"
for f in audio scr avo; do ffprobe -v error -show_entries format=duration -of csv=p=0 $I/$f.*; done > dur.txt
echo WORDS_OK
# прокси для взгляда: экран 1 к/с 640 по ширине, камера 1 к/с 320
ffmpeg -v error -y -i $I/scr.mp4 -an -vf "fps=1,scale=640:-2" -c:v libx264 -preset veryfast -crf 28 -g 10 px_scr.mp4
ffmpeg -v error -y -i $I/avo.mp4 -an -vf "fps=1,scale=320:-2" -c:v libx264 -preset veryfast -crf 26 -g 10 px_avo.mp4
echo PROXY_OK
