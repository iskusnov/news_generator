#!/bin/bash
# сценарии рендера на Mac (vertical_render.py): урок 07 (05.11, RAG). Камера — avo Николая 640×360 (CAMCROP: на всю ширину окна 1080×608); моушн-оверлей; выход b1105s_*.
cd /home/claude/work/b1105s/shorts; mkdir -p mac
J=/Users/anton/PokaTySpal/jobs/b1105s/shorts; O=/Users/anton/PokaTySpal/out/b1105s/shorts; I=/Users/anton/PokaTySpal/in/b1105s
V=$I/GMT20261105-160859_Recording_avo_640x360.mp4; A=$I/GMT20261105-160859_Recording.m4a
IDS=${*:-$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")}
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$V AUD=$A CAMCROP='640:360:0:0,scale=1080:608:flags=lanczos,hqdn3d=1.2:1.2:2:2,unsharp=5:5:0.5' \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $V $J/ovm_$s.webm $J $O/b1105s_$s.mp4 > mac/rm_$s.sh
done
ALL=$(python3 -c "import json;print(' '.join(p['id'] for p in json.load(open('planf.json'))))")
cat > mac/job.sh <<EOJ
#!/bin/bash
# шортсы урока 07 (05.11): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
mkdir -p $O; cd $J
df -h \$HOME | tail -1
for s in \${ONLY:-$ALL}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || echo "FAIL1 \$s"; bash rm_\$s.sh 2 || echo "FAIL2 \$s"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1105s_\$s.mp4 || echo "FAIL3 \$s"; done
df -h \$HOME | tail -1
echo FINAL_OK
EOJ
