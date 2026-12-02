#!/bin/bash
# шортсы урока 13: шаги 1–2 (куски + склейка) для всех роликов
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
cd /Users/anton/PokaTySpal/jobs/b1201/shorts
for s in ${ONLY:-s01_grejdy s02_rynok_rf s03_ssha s04_otkliki_dzhun s05_deficit s06_krugozor s07_kontekst s08_parallel s09_produkt s10_sobes s11_tysyacha s12_puzyr }; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; ls -la $HOME/vrtmp/$s/base.mov; done
df -h $HOME | tail -1
echo BASE_OK
