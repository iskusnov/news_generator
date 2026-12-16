#!/bin/bash
# шортсы урока 07 (05.11): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1105s/shorts; cd /Users/anton/PokaTySpal/jobs/b1105s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_llm s02_vector s03_refund s04_dupes s05_chunk s06_embed s07_reindex s08_noanswer s09_newmodel s10_golden}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1105s/shorts/b1105s_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
