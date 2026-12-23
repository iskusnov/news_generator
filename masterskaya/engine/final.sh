#!/bin/bash
export PATH=/opt/homebrew/bin:$PATH
cd $HOME/PokaTySpal/jobs/m1222; OUT="Урок 1 — Готово, это когда виден результат.mp4"
rm -f f.txt; while read n; do echo "file 'P/$n.mp4'" >> f.txt; done < all.txt
M=$(ffmpeg -hide_banner -nostdin -i mix.wav -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | tail -16)
g(){ echo "$M" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
AF="loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.84,aresample=48000"
echo "$AF"
ffmpeg -hide_banner -nostdin -v error -y -f concat -safe 0 -i f.txt -i mix.wav -i chapters.ffmeta -map 0:v -map 1:a -map_metadata 2 -map_chapters 2 -c:v copy -af "$AF" -c:a aac -b:a 160k -movflags +faststart final.mp4
ls -la final.mp4; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv final.mp4
