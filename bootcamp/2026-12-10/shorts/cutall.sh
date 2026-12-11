#!/bin/bash
# takes → edl (cut.py) → щели внутри фразы обратно (mergegaps/mergesmall) → края в провал огибающей (fixedl.py, edgefix.py) → ручные края (edges.py)
cd /home/claude/work/b1210s/shorts
IDS=${@:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}
for s in $IDS; do
  CUT_GAP=0.22 CUT_PAD=0.07 python3 /home/claude/news_generator/pipeline/cut.py $s.takes.json /home/claude/work/b1210/w/words.json /home/claude/work/b1210/w/silence.json - $s.edl.json > /dev/null 2>&1 || echo FAIL $s
  python3 fixedl.py $s.edl.json > /dev/null; python3 mergegaps.py $s
done
python3 mergesmall.py $IDS; python3 edgefix.py $IDS; python3 edges.py
