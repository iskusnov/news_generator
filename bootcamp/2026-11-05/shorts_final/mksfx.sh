#!/bin/bash
# sfx_pop.wav / sfx_whoosh.wav для хук-кинетики (в репозитории их нет — *.wav в .gitignore): синтез ffmpeg, пик −3 / −6,5 дБ
ffmpeg -v error -y -f lavfi -i "sine=f=880:d=0.09:sample_rate=48000" -af "volume=0.9,afade=t=in:d=0.004,afade=t=out:st=0.01:d=0.08:curve=exp,aecho=0.6:0.3:12:0.2,volume=34dB" -ac 2 sfx_pop.wav
ffmpeg -v error -y -f lavfi -i "anoisesrc=d=0.45:c=pink:a=0.6:r=48000" -af "bandpass=f=1800:w=1600,afade=t=in:d=0.2:curve=qsin,afade=t=out:st=0.22:d=0.23:curve=qsin,volume=1.4,volume=49dB" -ac 2 sfx_whoosh.wav
