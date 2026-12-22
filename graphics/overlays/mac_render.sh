#!/bin/bash
# моушн-оверлеи на Mac: mac_render.sh <specs_motion.json> <outdir> <id...> — по одному процессу Chrome на ролик (параллельно P), затем VP9-alpha
export PATH=/opt/homebrew/bin:$PATH
G=$HOME/PokaTySpal/gfx/graphics/overlays; SP=$1; OUT=$2; shift 2; P=${P:-5}
export HYPERFRAMES_BROWSER_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd $G
run(){ id=$1; ONLY=$id TPL=nation_motion.html node render_vertical.js $SP $OUT/pngm && ffmpeg -nostdin -v error -y -framerate 25 -i $OUT/pngm/$id/f%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -auto-alt-ref 0 -b:v 3M -deadline realtime -cpu-used 8 $OUT/ovm_$id.webm && echo "webm $id" && rm -rf $OUT/pngm/$id; }
for id in "$@"; do while [ $(jobs -r | wc -l) -ge $P ]; do sleep 2; done; run $id & done; wait; echo ALLDONE
