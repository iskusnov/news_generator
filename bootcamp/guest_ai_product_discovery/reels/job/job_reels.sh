#!/bin/bash
# рилсы «AI Product Discovery»: шаги 1–3 на каждый ролик (куски → склейка → оверлей + концовка + звук −14 LUFS)
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
FREE=$(df -g "$HOME" | awk 'NR==2{print $4}'); echo "free ${FREE}G"; [ "$FREE" -ge 5 ] || { echo "LOW_DISK ${FREE}G"; exit 9; }
mkdir -p /Users/anton/PokaTySpal/out/pdr; cd /Users/anton/PokaTySpal/jobs/pdr/reels
for s in ${ONLY:-r01_ideya r02_odin_prompt r03_signal r04_tysyacha r05_segment r06_bol r07_sim_interview r08_jtbd r09_rice r10_million r11_risk r12_zamenitel}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/pdr/$s.mp4 || echo "FAIL3 $s"; rm -rf $HOME/vrtmp/$s; done
df -h $HOME | tail -1
echo REELS_OK
