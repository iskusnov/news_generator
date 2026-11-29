#!/bin/bash
# план → takes → edl (cut.py) → края (fixedl.py, edges.py) → сверка review.py. Запуск из рабочей папки рилсов.
R=/home/claude/news_generator/bootcamp/guest_ai_product_discovery/reels; P=/home/claude/news_generator/pipeline
rm -f r*.edl.json r*.takes.json; python3 $R/planf.py > plan.log
for f in r*.takes.json; do id=${f%.takes.json}; CUT_GAP=0.22 CUT_PAD=0.07 python3 $P/cut.py $f ../words.json /home/claude/work/pd/silence.json - $id.edl.json > /dev/null; done
python3 $R/fixedl.py r*.edl.json > fixedl.log; python3 $R/edges.py r*.edl.json
for f in r*.edl.json; do python3 $P/review.py $f ../words.json /home/claude/work/pd/silence.json > ${f%.edl.json}.review.txt; done
