#!/bin/bash
# сценарии рендера на Mac (vertical_render.py): урок 16 (10.12). Камер в записи нет: в окне лица — фото Михаила
# (официальное фото с ai-nation.ru, mike_photo169.jpg 1920×1080, поля дорисованы размытием края) с медленным наездом (camimg в edl, CAMIMG); моушн-оверлей; выход b1210s_*.
cd /home/claude/work/b1210s/shorts; mkdir -p mac
J=/Users/anton/PokaTySpal/jobs/b1210s/shorts; O=/Users/anton/PokaTySpal/out/b1210s/shorts; B=/Users/anton/PokaTySpal/jobs/b1210
IDS=${*:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$B/scr1080.mp4 CAMIMG=$J/mike_photo169.jpg AUD=$B/full.m4a \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $B/scr1080.mp4 $J/ovm_$s.webm $J $O/b1210s2_$s.mp4 > mac/rm_$s.sh
done
ALL=$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")
cat > mac/job.sh <<EOS
#!/bin/bash
# шортсы урока 17 (10.12): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
mkdir -p $O; cd $J
df -h \$HOME | tail -1
for s in \${ONLY:-$ALL}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || echo "FAIL1 \$s"; bash rm_\$s.sh 2 || echo "FAIL2 \$s"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1210s2_\$s.mp4 || echo "FAIL3 \$s"; done
df -h \$HOME | tail -1
echo FINAL_OK
EOS
