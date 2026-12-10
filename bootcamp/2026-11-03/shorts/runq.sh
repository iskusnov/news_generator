#!/bin/bash
# очередь рендера оверлеев: N воркеров по списку роликов (каждый ролик: PNG → VP9-alpha → удалить PNG)
cd /home/claude/news_generator/graphics/overlays; export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
D=/home/claude/work/b1103s/shorts
one(){ id=$1; ONLY=$id TPL=nation_motion.html node render_vertical.js $D/specs_motion.json $D/pngm >> $D/renderm.log 2>&1 && \
  ffmpeg -v error -y -framerate 25 -i $D/pngm/$id/f%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -auto-alt-ref 0 -b:v 3M -deadline realtime -cpu-used 8 $D/ovm_$id.webm && echo "webm $id" >> $D/renderm.log && rm -rf $D/pngm/$id; }
export -f one; export D
printf '%s\n' "$@" | xargs -P ${NP:-2} -I{} bash -c 'one {}'
echo QDONE >> $D/renderm.log
