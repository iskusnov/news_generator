#!/bin/bash
# шортсы урока 5 (29.10): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1029s/shorts; cd /Users/anton/PokaTySpal/jobs/b1029s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_kontekst s02_komnata s03_pamyat s05_tsikl s06_privet s07_tupaya s08_kaps s09_angl s10_200strok s11_musorka s12_health s13_doobuchenie}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1029s/shorts/b1029s_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
