#!/bin/bash
# шортсы урока 10 (17.11): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1117s/shorts; cd /Users/anton/PokaTySpal/jobs/b1117s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_report s02_deepwiki s03_details s04_types s05_canary s06_specs s07_minimal s08_trust s09_notclear s10_top3 s11_adr s12_models}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1117s/shorts/b1117s_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
