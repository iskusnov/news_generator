cd /home/user/m1222/mo; rm -f /tmp/l.txt; i=0; A=(); for a in "$@"; do for f in $(ls st/${a}_*.jpg|sort -t_ -k2 -V); do A+=(-i $f); i=$((i+1)); done; done
C=${COLS:-6}; f=""; for ((k=0;k<i;k++)); do f+="[$k]scale=640:432:force_original_aspect_ratio=decrease,pad=644:436:0:0:red[v$k];"; done; l=""; for ((k=0;k<i;k++)); do f+="[v$k]"; l+="$(( (k%C)*644 ))_$(( (k/C)*436 ))|"; done
ffmpeg -v error -y "${A[@]}" -filter_complex "${f}xstack=inputs=$i:layout=${l%|}:fill=gray" -q:v 3 ${OUT:-/tmp/s.jpg}
