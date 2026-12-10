#!/bin/bash
# шортсы урока 6 (03.11): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1103s/shorts; cd /Users/anton/PokaTySpal/jobs/b1103s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_rocket s02_api s03_markdown s04_context s05_errors s06_stateless s07_harness s08_frameworks s09_guardrails s10_creds s11_mike s12_json}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1103s/shorts/b1103s_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
