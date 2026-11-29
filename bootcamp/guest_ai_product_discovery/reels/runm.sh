#!/bin/bash
# оверлеи рилсов: по процессу на ролик (ONLY), по 2 одновременно (2 ядра), затем VP9-alpha; PNG удаляются сразу (место). Концовка — отдельный webm.
cd /home/claude/news_generator/graphics/overlays
D=${D:-/home/claude/work/pdr/shorts}
IDS=${1:-$(python3 -c "import json;print(' '.join(s['id'] for s in json.load(open('$D/specs_motion.json'))))")}
one(){ local id=$1 sp=$2
  ONLY=$id TPL=nation_motion.html node render_vertical.js $sp $D/pngm >> $D/renderm.log 2>&1 && \
  ffmpeg -v error -y -framerate 25 -i $D/pngm/$id/f%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -auto-alt-ref 0 -b:v 3M -deadline realtime -cpu-used 8 $D/ovm_$id.webm && echo "webm $id" >> $D/renderm.log && rm -rf $D/pngm/$id; }
[ -s $D/ovm_end_nation.webm ] || one end_nation $D/specs_end.json
n=0; for id in $IDS; do one $id $D/specs_motion.json & n=$((n+1)); [ $((n % 2)) = 0 ] && wait; done
wait; echo ALLDONE >> $D/renderm.log
