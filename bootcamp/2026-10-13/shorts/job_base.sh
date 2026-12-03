#!/bin/bash
# шортсы урока 13.10: шаги 1–2 (куски + склейка) для всех роликов
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
cd /Users/anton/PokaTySpal/jobs/b1013/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_magiya s02_motivaciya s03_mesyac s04_kod s05_arhitektura s06_oncall s07_segodnya s08_dzhuny s09_menedzher s10_prod s11_logi s12_magiya_agentov }; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; ls -la $HOME/vrtmp/b1013_$s/base.mov; done
df -h $HOME | tail -1
echo BASE_OK
