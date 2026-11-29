#!/bin/bash
# кадры готового ролика: хук (0.5, 2.5), середина, перед концовкой, концовка → контрольный лист
f=$1; out=$2; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); T=$(mktemp -d)
i=0; for t in 0.4 2.5 $(python3 -c "print(round($d*0.45,2), round($d*0.7,2), round($d-2.4,2), round($d-0.5,2))"); do ffmpeg -v error -y -ss $t -i "$f" -frames:v 1 -vf scale=360:-2 $T/$i.png; i=$((i+1)); done
python3 -c "
from PIL import Image; import glob
ims=[Image.open(f) for f in sorted(glob.glob('$T/*.png'))]; o=Image.new('RGB',(370*len(ims),ims[0].height),'white')
for k,im in enumerate(ims): o.paste(im,(k*370,0))
o.save('$out',quality=82)"
rm -rf $T
