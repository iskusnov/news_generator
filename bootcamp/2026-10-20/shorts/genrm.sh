#!/bin/bash
# сценарии рендера на Mac (vertical_render.py, раскладка урока: камера лектора из галереи + моушн-оверлей); имена выхода b1020_* → ~/vrtmp/b1020_*
cd /home/claude/work/b1020/shorts; mkdir -p mac
I=/Users/anton/PokaTySpal/in/b1020; J=/Users/anton/PokaTySpal/jobs/b1020/shorts; O=/Users/anton/PokaTySpal/out/b1020/shorts
for s in $(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))"); do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$I/cam.mp4 AUD=$I/GMT20261020-153944_Recording.m4a \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $I/orig.mp4 $J/ovm_$s.webm $J $O/b1020_$s.mp4 > mac/rm_$s.sh
done
IDS=$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")
cat > mac/job_base.sh <<EOS
#!/bin/bash
# шортсы урока 20.10: шаги 1–2 (куски + склейка) для всех роликов
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
cd $J
for s in \${ONLY:-$IDS}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || echo "FAIL1 \$s"; bash rm_\$s.sh 2 || echo "FAIL2 \$s"; ls -la \$HOME/vrtmp/b1020_\$s/base.mov; done
df -h \$HOME | tail -1
echo BASE_OK
EOS
cat > mac/job_final.sh <<EOS
#!/bin/bash
# шортсы урока 20.10: шаг 3 (оверлей + звук)
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
mkdir -p $O; cd $J
for s in \${ONLY:-$IDS}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 3 && /opt/homebrew/bin/ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1020_\$s.mp4 || echo "FAIL3 \$s"; done
echo FINAL_OK
EOS
