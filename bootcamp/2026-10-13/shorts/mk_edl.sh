#!/bin/bash
# planf.py → takes → cut.py → review → fixedl.py (урок 13.10)
cd /home/claude/work/b1013/shorts
python3 planf.py > plan.log
for s in $(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))"); do
  CUT_GAP=0.22 CUT_PAD=0.07 python3 /home/claude/news_generator/pipeline/cut.py $s.takes.json ../words.json ../silence.json - $s.edl.json > /dev/null
done
python3 fixedl.py s*.edl.json
for s in s*.edl.json; do echo "## $s"; python3 /home/claude/news_generator/pipeline/review.py $s ../words.json ../silence.json 2>&1 | grep -E "ПОВТОР|ОБРЫВ"; done > review.txt
