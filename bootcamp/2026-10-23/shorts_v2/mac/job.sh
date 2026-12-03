#!/bin/bash
# шортсы урока 23.10: шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1023/shorts; cd /Users/anton/PokaTySpal/jobs/b1023/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_pravila s02_tokeny s03_speka s04_cuj s05_readme s06_slon s07_adr s08_exception s09_flash s10_grounding s11_temperatura s12_intellekt}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1023/shorts/b1023_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
