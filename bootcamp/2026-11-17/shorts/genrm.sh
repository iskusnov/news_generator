#!/bin/bash
# сценарии рендера на Mac (vertical_render.py): урок 10 (17.11). Камера лектора выключена весь урок: в окне лица — официальное фото Михаила
# с ai-nation.ru (mike_photo169.jpg 1920×1080, поля — размытый край) с медленным наездом (camimg у каждого куска edl, CAMIMG); моушн-оверлей; выход b1117s_*.
cd /home/claude/work/b1117s/shorts; mkdir -p mac
J=/Users/anton/PokaTySpal/jobs/b1117s/shorts; O=/Users/anton/PokaTySpal/out/b1117s/shorts; I=/Users/anton/PokaTySpal/in/b1117s
V=$I/GMT20261117-145806_Recording_avo_640x360.mp4; A=$I/GMT20261117-145806_Recording.m4a
IDS=${*:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}
python3 -c "
import json,sys
for s in sys.argv[1:]:
    f=s+'.edl.json'; D=json.load(open(f))
    for e in D['edl']: e['camimg']=True
    json.dump(D,open(f,'w'),indent=1)" $IDS
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$V CAMIMG=$J/mike_photo169.jpg AUD=$A \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $V $J/ovm_$s.webm $J $O/b1117s_$s.mp4 > mac/rm_$s.sh
done
ALL=$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")
cat > mac/job.sh <<EOJ
#!/bin/bash
# шортсы урока 10 (17.11): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
mkdir -p $O; cd $J
df -h \$HOME | tail -1
for s in \${ONLY:-$ALL}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || echo "FAIL1 \$s"; bash rm_\$s.sh 2 || echo "FAIL2 \$s"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1117s_\$s.mp4 || echo "FAIL3 \$s"; done
df -h \$HOME | tail -1
echo FINAL_OK
EOJ
