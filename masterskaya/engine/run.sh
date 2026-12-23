#!/bin/bash
# run.sh <файл со списком имён> [потоков] — рендер планов; готовые пропускает
export PATH=/opt/homebrew/bin:$PATH
cd $HOME/PokaTySpal/jobs/m1222; mkdir -p P c
L=$1; J=${2:-3}
one(){ n=$1; [ -s P/$n.mp4 ] && exit 0
 IFS=$'\t' read -r _ nf cmd < <(grep "^$n	" shots.txt)
 cmd="${cmd//-i A/-i ../../in/m1222/avo.mp4}"
 echo "ffmpeg -hide_banner -nostdin -v error -y $cmd P/$n.tmp.mp4" > c/$n.sh
 for k in 1 2 3; do bash c/$n.sh && got=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 P/$n.tmp.mp4 | tr -d ',') && [ "$got" = "$nf" ] && mv P/$n.tmp.mp4 P/$n.mp4 && exit 0; sleep 1; done
 echo "FAIL $n $got/$nf"; }
export -f one
xargs -P $J -I{} bash -c 'one {}' < $L
echo "готово: $(ls P/*.mp4 | wc -l)"
