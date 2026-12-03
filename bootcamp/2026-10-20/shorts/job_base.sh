#!/bin/bash
# шортсы урока 20.10: шаги 1–2 (куски + склейка) для всех роликов
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
cd /Users/anton/PokaTySpal/jobs/b1020/shorts
for s in ${ONLY:-s01_16k s02_izolyaciya s03_zolotoe s04_parallel s05_tokeny s06_net_api s07_skill s08_modeli s09_pd s10_fon s11_mcp s12_login}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; ls -la $HOME/vrtmp/b1020_$s/base.mov; done
df -h $HOME | tail -1
echo BASE_OK
