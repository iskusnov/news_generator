#!/bin/bash
# сценарии рендера шортсов урока 13.10 на Mac (vertical_render.py, LESSON+MOTION; один файл Zoom 2782×1322: кроп лектора / кроп слайда с миниатюрой)
cd /home/claude/work/b1013/shorts
for s in $(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))"); do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=/Users/anton/PokaTySpal/in/b1013/GMT20261013-145232_Recording_2782x1322.mp4 AUD=/Users/anton/PokaTySpal/in/b1013/GMT20261013-145232_Recording.m4a \
  CAMCROP=2292:1290:244:0 SCRCROP=2524:1322:246:0,pad=2524:1420:0:49:black \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json /Users/anton/PokaTySpal/in/b1013/GMT20261013-145232_Recording_2782x1322.mp4 /Users/anton/PokaTySpal/jobs/b1013/shorts/ovm_$s.webm /Users/anton/PokaTySpal/jobs/b1013/shorts /Users/anton/PokaTySpal/out/b1013/shorts/b1013_$s.mp4 > rm_$s.sh
done
