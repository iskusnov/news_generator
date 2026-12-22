#!/bin/bash
# сценарии рендера на Mac: 01.12 v2 (шаблон после 03.12, плотный моушн); имена выхода b1201v2_* → ~/vrtmp/b1201v2_*
cd /home/claude/work/b1201/shorts; mkdir -p mac
I=/Users/anton/PokaTySpal/in/b1201; J=/Users/anton/PokaTySpal/jobs/b1201/shorts; O=/Users/anton/PokaTySpal/out/b1201/shorts
IDS="s01_grejdy s02_rynok_rf s03_ssha s04_otkliki_dzhun s05_deficit s06_krugozor s07_kontekst s08_parallel s09_produkt s10_sobes s11_tysyacha s12_puzyr"
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$I/GMT20261201-155816_Recording_avo_1280x720.mp4 AUD=$I/GMT20261201-155816_Recording.m4a \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $I/GMT20261201-155816_Recording_1760x900.mp4 $J/ovm_$s.webm $J $O/b1201v2_$s.mp4 > mac/rm_$s.sh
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
for s in \${ONLY:-$IDS}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1201v2_\$s.mp4 || echo "FAIL3 \$s"; done
echo FINAL_OK
EOF
