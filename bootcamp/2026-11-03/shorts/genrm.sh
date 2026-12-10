#!/bin/bash
# сценарии рендера на Mac (vertical_render.py): урок 6 (03.11). Камера лектора — окошко self-view Zoom в правом верхнем углу записи
# (thumb.mp4 256×144 на общем таймлайне, b1103_a_thumb.sh) на всю ширину окна 1080×608; s11 — полноэкранная камера Михаила (scr1080.mp4, кроп вокруг лица).
# Моушн-оверлей; имена выхода b1103s_* → куски в ~/vrtmp/b1103s_*. Слайдов/экрана в кадре нет (правило Антона 03.12: в шортсах лицо).
cd /home/claude/work/b1103s/shorts; mkdir -p mac
J=/Users/anton/PokaTySpal/jobs/b1103s/shorts; O=/Users/anton/PokaTySpal/out/b1103s/shorts; B=/Users/anton/PokaTySpal/jobs/b1103
IDS=${*:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}
for s in $IDS; do
  if [ $s = s11_mike ]; then V=$B/scr1080.mp4; CC=1280:720:301:160,scale=1080:608:flags=lanczos,unsharp=5:5:0.3
  else V=$B/thumb.mp4; CC=256:144:0:0,scale=1080:608:flags=lanczos,hqdn3d=2:2:3:3,unsharp=5:5:0.6; fi
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$V AUD=$B/full.m4a CAMCROP=$CC \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $V $J/ovm_$s.webm $J $O/b1103s_$s.mp4 > mac/rm_$s.sh
done
ALL=$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")
cat > mac/job.sh <<EOS
#!/bin/bash
# шортсы урока 6 (03.11): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
mkdir -p $O; cd $J
df -h \$HOME | tail -1
for s in \${ONLY:-$ALL}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || echo "FAIL1 \$s"; bash rm_\$s.sh 2 || echo "FAIL2 \$s"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1103s_\$s.mp4 || echo "FAIL3 \$s"; done
df -h \$HOME | tail -1
echo FINAL_OK
EOS
