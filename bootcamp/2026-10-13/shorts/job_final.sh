#!/bin/bash
# шортсы урока 13.10: шаг 3 (оверлей + звук)
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1013/shorts; cd /Users/anton/PokaTySpal/jobs/b1013/shorts
for s in ${ONLY:-s01_magiya s02_motivaciya s03_mesyac s04_kod s05_arhitektura s06_oncall s07_segodnya s08_dzhuny s09_menedzher s10_prod s11_logi s12_magiya_agentov }; do echo "== $s $(date +%T)"; bash rm_$s.sh 3 && /opt/homebrew/bin/ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1013/shorts/b1013_$s.mp4 || echo "FAIL3 $s"; done
echo FINAL_OK
