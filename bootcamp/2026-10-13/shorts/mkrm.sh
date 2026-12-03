#!/bin/bash
# сценарии рендера шортсов урока 13.10 на Mac (vertical_render.py, LESSON+MOTION). v2 (03.12, правка Антона): в окне — только лицо лектора.
# Один файл Zoom 2782×1322: до демонстрации — кроп лектора (CAMCROP); во время демонстрации (scr=1) — миниатюра камеры из угла
# (212×119 по лицу, без подписи Zoom), увеличенная на всю ширину: lanczos + hqdn3d + unsharp (SCRCROP). Слайдов в кадре нет.
# ./mkrm.sh [id ...]  OUT=<папка выхода на Mac> (по умолчанию out/b1013/shorts), имя выхода b1013g_<id>.mp4 → куски ~/vrtmp/b1013g_<id>
cd /home/claude/work/b1013/shorts
V=/Users/anton/PokaTySpal/in/b1013/GMT20261013-145232_Recording_2782x1322.mp4
IDS=${*:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$V AUD=/Users/anton/PokaTySpal/in/b1013/GMT20261013-145232_Recording.m4a \
  CAMCROP=2292:1290:244:0 SCRCROP=212:119:2500:34,scale=1080:608:flags=lanczos,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.6 \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $V /Users/anton/PokaTySpal/jobs/b1013/shorts/ovm_g_$s.webm /Users/anton/PokaTySpal/jobs/b1013/shorts ${OUT:-/Users/anton/PokaTySpal/out/b1013/shorts}/b1013g_$s.mp4 > rm_$s.sh
done
