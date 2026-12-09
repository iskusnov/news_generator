#!/bin/bash
# шортсы урока 15 (03.12): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1208s/shorts; cd /Users/anton/PokaTySpal/jobs/b1208s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_zhelezo s02_decision s03_routing s04_dynamo s05_pereproshit s06_subagenty s07_poisk s08_vybor s09_vektory s10_kukbuk s12_vesa}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1208s/shorts/b1208s_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
