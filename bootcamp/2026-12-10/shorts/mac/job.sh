#!/bin/bash
# шортсы урока 17 (10.12): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1210s/shorts; cd /Users/anton/PokaTySpal/jobs/b1210s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_evals s02_trust s03_layers s04_mistakes s05_code s06_rules s07_judge s08_meta s09_recruiter s10_conseca s11_leak s12_collective}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1210s/shorts/b1210s2_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
