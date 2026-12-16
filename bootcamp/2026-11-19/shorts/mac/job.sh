#!/bin/bash
# шортсы урока 11 (19.11): шаги 1–3 (куски, склейка, оверлей+звук). ONLY="id ..." — выборочно
caffeinate -dimsu -w $$ &
export PATH=/opt/homebrew/bin:$PATH
mkdir -p /Users/anton/PokaTySpal/out/b1119s/shorts; cd /Users/anton/PokaTySpal/jobs/b1119s/shorts
df -h $HOME | tail -1
for s in ${ONLY:-s01_skills s02_spec s03_antipatterns s04_worktree s05_goal s06_loadtest s07_reviewers s08_conveyor s09_flash s10_heavy s11_tests s12_codestyle}; do echo "== $s $(date +%T)"; bash rm_$s.sh 1 || bash rm_$s.sh 1 || echo "FAIL1 $s"; bash rm_$s.sh 2 || echo "FAIL2 $s"; bash rm_$s.sh 3 && ffprobe -v error -show_entries format=duration -of csv=p=0 /Users/anton/PokaTySpal/out/b1119s/shorts/b1119s_$s.mp4 || echo "FAIL3 $s"; done
df -h $HOME | tail -1
echo FINAL_OK
