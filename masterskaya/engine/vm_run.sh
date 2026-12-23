#!/bin/bash
# рендер планов в VM порциями: bash vr.sh <секунд>
cd $HOME/mnt/PokaTySpal/jobs/m1222; mkdir -p P2; END=$(( $(date +%s) + $1 )); export END
one(){ n=$1; [ -s P2/$n.mp4 ] && exit 0; [ $(date +%s) -gt $END ] && exit 0
 IFS=$'\t' read -r _ nf cmd < <(grep "^$n	" shots2.txt); cmd="${cmd//-i A/-i ../../in/m1222/avo.mp4}"
 echo "ffmpeg -hide_banner -nostdin -v error -y $cmd P2/$n.tmp" | sed 's#P2/\([^ ]*\).tmp$#-f mp4 P2/\1.tmp#' > c/$n.sh
 bash c/$n.sh && got=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 P2/$n.tmp | tr -d ',') && [ "$got" = "$nf" ] && mv P2/$n.tmp P2/$n.mp4 || echo "FAIL $n $got/$nf"; }
export -f one
xargs -P 4 -I{} bash -c 'one {}' < all4.txt
echo "готово $(ls P2/*.mp4 | wc -l) из $(sort -u all4.txt | wc -l)"
