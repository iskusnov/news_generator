#!/bin/bash
# сценарии рендера на Mac: 24.11 v2 (шаблон после 03.12, плотный моушн); имена выхода b1124v2_* → ~/vrtmp/b1124v2_*
cd /home/claude/work/b1124/shorts; mkdir -p mac
I=/Users/anton/PokaTySpal/in/b1124; J=/Users/anton/PokaTySpal/jobs/b1124/shorts; O=/Users/anton/PokaTySpal/out/b1124/shorts
IDS="s01_chetyre_dollara s02_odna_iz_sta s03_gitlab_bot s04_eto_ne_zadacha s05_spec_pri_ustanovke s06_logika_chelovecheskim s07_pervyi_prompt s08_otvetstvennost s09_openhands s10_bezopasnost s11_vosem_chasov s12_chelovek_ili_ii s13_testy_v_otryve"
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$I/GMT20261124-155749_Recording_avo_1280x720.mp4 AUD=$I/GMT20261124-155749_Recording.m4a \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $I/GMT20261124-155749_Recording_2560x1440.mp4 $J/ovm_$s.webm $J $O/b1124v2_$s.mp4 > mac/rm_$s.sh
done
cat > mac/job_base.sh <<EOF
#!/bin/bash
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
cd $J
for s in \${ONLY:-$IDS}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 1 || bash rm_\$s.sh 1 || echo "FAIL1 \$s"; bash rm_\$s.sh 2 || echo "FAIL2 \$s"; done
df -h \$HOME | tail -1; echo BASE_OK
EOF
cat > mac/job_final.sh <<EOF
#!/bin/bash
caffeinate -dimsu -w \$\$ &
export PATH=/opt/homebrew/bin:\$PATH
mkdir -p $O; cd $J
for s in \${ONLY:-$IDS}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1124v2_\$s.mp4 || echo "FAIL3 \$s"; done
echo FINAL_OK
EOF
