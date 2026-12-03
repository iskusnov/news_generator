#!/bin/bash
# шортсы урока 20.10: шаг 3 (оверлей + звук)
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1020/shorts; cd /Users/anton/PokaTySpal/jobs/b1020/shorts
for s in ${ONLY:-s01_16k s02_izolyaciya s03_zolotoe s04_parallel s05_tokeny s06_net_api s07_skill s08_modeli s09_pd s10_fon s11_mcp s12_login}; do echo "== $s $(date +%T)"; bash rm_$s.sh 3 && /opt/homebrew/bin/ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1020/shorts/b1020_$s.mp4 || echo "FAIL3 $s"; done
echo FINAL_OK
