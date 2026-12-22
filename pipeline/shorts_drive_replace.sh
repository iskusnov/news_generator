#!/bin/bash
# drive_replace.sh "<папка урока на Drive>" <outdir> <prefix> — новые поверх старых (тот же файл → ссылки Drive сохраняются; старая версия — в истории версий Drive);
# если старый файл скачан локально — копия ещё и в 05_готово/_to_delete/шортсы_старый_шаблон
D="$HOME/mnt/News_generator/$1/05_готово"; O=$HOME/mnt/PokaTySpal/$2; P=$3
B="$D/_to_delete/шортсы_старый_шаблон"; mkdir -p "$B"
for f in $O/${P}_s*.mp4; do
  id=$(basename $f .mp4); id=${id#${P}_}; nn=${id:1:2}
  dst=$(ls "$D/шортсы_финал/" | grep "^$nn .*\.mp4$" | head -1)
  [ -z "$dst" ] && { echo "NO TARGET $id"; continue; }
  bk=""; [ -s "$B/$dst" ] && bk=had || { cp "$D/шортсы_финал/$dst" "$B/$dst" 2>/dev/null && bk=copied || { rm -f "$B/$dst" 2>/dev/null; bk=cloud; }; }
  cat $f > "$D/шортсы_финал/$dst" && echo "OK $nn $bk $(stat -c %s "$D/шортсы_финал/$dst")=$(stat -c %s $f)" || echo "WRITEFAIL $dst"
done
