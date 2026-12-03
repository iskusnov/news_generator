#!/bin/bash
# takes → edl (cut.py) → края в провал огибающей (fixedl.py) → ручные края (edges.py)
cd /home/claude/work/b1203s/shorts
for s in ${@:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}; do
  CUT_GAP=0.22 CUT_PAD=0.07 python3 /home/claude/news_generator/pipeline/cut.py $s.takes.json /home/claude/work/b1203/words.json /home/claude/work/b1203/silence.json - $s.edl.json > /dev/null 2>&1 || echo FAIL $s
  python3 fixedl.py $s.edl.json > /dev/null; python3 mergegaps.py $s
done
python3 edges.py
