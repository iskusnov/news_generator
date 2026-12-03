#!/bin/bash
# шортсы урока 14 (03.12): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1203s/shorts; cd /Users/anton/PokaTySpal/jobs/b1203s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_10k s02_300 s03_otec s04_kod s05_akos s06_sdk s07_graf s08_opros s09_prichiny s10_deepseek s11_strah s12_antimetriki}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1203s/shorts/b1203s_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
