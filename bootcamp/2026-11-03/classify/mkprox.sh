for n in 1 2 3 4 5 6; do
ffmpeg -v error -y -i p$n.mp4 -an -filter_complex "fps=1,split[a][b];[a]scale=656:386[o1];[b]crop=286:180:2307:0[o2]" -map "[o1]" -c:v libx264 -preset veryfast -crf 28 px$n.mp4 -map "[o2]" -c:v libx264 -preset veryfast -crf 24 th$n.mp4
done
echo DONE
