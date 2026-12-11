#!/bin/bash
set -e
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
J=/Users/anton/PokaTySpal/jobs/b1210; cd $J; mkdir -p gap
K=$HOME/Downloads/transcribe/.groq_key_claude; [ -r "$K" ] || K=$HOME/PokaTySpal/.groq_key_claude
for g in "1715.1 19.7" "5304.4 19.0" "5532.2 30.5" "7505.9 21.6"; do set -- $g
  ffmpeg -v error -y -ss $1 -t $2 -i audio.m4a -c:a aac -b:a 48k gap/g_$1.m4a
  python3 signals.py gap/g_$1.m4a gap/s_$1.json
  python3 groq_words.py gap/g_$1.m4a gap/s_$1.json $1 gap/w_$1.json --key "$K" || echo "FAIL $1"
done
echo GAP_OK
