#!/bin/bash
# сценарии рендера на Mac (vertical_render.py): урок 14 (03.12), камера лектора — Zoom avo 1280×720 на всю ширину окна 1080×608 (лёгкое шумоподавление/резкость),
# моушн-оверлей; имена выхода b1203s_* → куски в ~/vrtmp/b1203s_*. Слайдов/экрана в кадре нет (scr не используется).
cd /home/claude/work/b1203s/shorts; mkdir -p mac
I=/Users/anton/PokaTySpal/in/b1203s; J=/Users/anton/PokaTySpal/jobs/b1203s/shorts; O=/Users/anton/PokaTySpal/out/b1203s/shorts
V=$I/GMT20261203-155524_Recording_avo_1280x720.mp4
IDS=${*:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$V AUD=$I/GMT20261203-155524_Recording.m4a \
  CAMCROP=1280:720:0:0,scale=1080:608:flags=lanczos,hqdn3d=1:1:2:2,unsharp=5:5:0.4 \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $V $J/ovm_$s.webm $J $O/b1203s_$s.mp4 > mac/rm_$s.sh
done
ALL=$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")
cat > mac/job.sh <<EOS
#!/bin/bash
# шортсы урока 14 (03.12): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
mkdir -p $O; cd $J
df -h \$HOME | tail -1
for s in \${ONLY:-$ALL}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || echo "FAIL1 \$s"; bash rm_\$s.sh 2 || echo "FAIL2 \$s"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1203s_\$s.mp4 || echo "FAIL3 \$s"; done
df -h \$HOME | tail -1
echo FINAL_OK
EOS
