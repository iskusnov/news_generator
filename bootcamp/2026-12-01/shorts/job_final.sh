#!/bin/bash
# шортсы урока 13: шаг 3 (оверлей + звук) и уборка кусков
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1201/shorts; cd /Users/anton/PokaTySpal/jobs/b1201/shorts
for s in ${ONLY:-s01_grejdy s02_rynok_rf s03_ssha s04_otkliki_dzhun s05_deficit s06_krugozor s07_kontekst s08_parallel s09_produkt s10_sobes s11_tysyacha s12_puzyr }; do echo "== $s $(date +%T)"; bash rm_$s.sh 3 && /opt/homebrew/bin/ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1201/shorts/$s.mp4 || echo "FAIL3 $s"; done
echo FINAL_OK
