#!/bin/bash
# сценарии рендера на Mac: 1110 v2 (шаблон после 03.12, плотный моушн); имена выхода b1110v2_* → ~/vrtmp/b1110v2_*
cd /home/claude/work/b1110/shorts; mkdir -p mac
I=/Users/anton/PokaTySpal/in/b1110; J=/Users/anton/PokaTySpal/jobs/b1110/shorts; O=/Users/anton/PokaTySpal/out/b1110/shorts
IDS="s01_zachem_multiagenty s02_plan_bomba s03_agenty_boltayut_tekstom s04_ne_pishi_testy s05_agent_nochyu s06_chto_takoe_guardrail s07_proverki_v_promptah s08_500_agentov s09_eskalaciya_v_telegram s10_na_chto_tratit_dengi"
for s in $IDS; do
  LESSON=1 MOTION=1 CAMY=260 BGC=0xF6F5F1 CAM=$I/GMT20261110-155828_Recording_avo_640x360.mp4 AUD=$I/GMT20261110-155828_Recording.m4a \
  python3 /home/claude/news_generator/pipeline/vertical_render.py $s.edl.json $s.spec.json $I/GMT20261110-155828_Recording_1920x1080.mp4 $J/ovm_$s.webm $J $O/b1110v2_$s.mp4 > mac/rm_$s.sh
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
for s in \${ONLY:-$IDS}; do echo "== \$s \$(date +%T)"; bash rm_\$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 $O/b1110v2_\$s.mp4 || echo "FAIL3 \$s"; done
echo FINAL_OK
EOF
