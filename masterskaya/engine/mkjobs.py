# shots.json → sh-файл на каждый план (Mac, ffmpeg VideoToolbox)
import json,os,sys
S=json.load(open('shots.json'));SC={s['id']:s for s in json.load(open('scenes.json'))}
import json as j
E='-an -c:v libx264 -preset veryfast -crf 19 -profile:v high -bf 0 -g 50 -threads 2 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -video_track_timescale 12800'
out=[]
B0={}
for s in S:
    if 'ins' in s: B0.setdefault(s['ins'],None)
plan_t0={}
for s in json.load(open('scenes.json')): plan_t0[s['id']]=s['t0']
for s in S:
    n=s['nf']
    if 'ins' in s:
        ss=max(0,s['t']-plan_t0[s['ins']])
        out.append((s['name'],f"-ss {ss:.3f} -i M/{s['ins']}.mp4 -vf fps=25,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2 -frames:v {n} {E}"));continue
    inp=f"-ss {max(0,s['src']):.3f} -i A"
    f=f"[0:v]fps=25,setpts=PTS-STARTPTS,crop=1280:684:0:0,hqdn3d=1:1:2.5:2.5,colorbalance=rm=-0.022:gm=-0.012:rh=-0.012:gh=-0.006,selectivecolor=correction_method=relative:reds='0.18 -0.45 -0.05 0':magentas='0 -1 0.2 0':blues='-0.3 -0.9 0.5 0',eq=contrast=1.05:saturation=1.0:gamma=1.03,scale={s['W']}:{int(round(684*s['k']/2))*2}:flags=lanczos,unsharp=5:5:0.6:3:3:0,pad=iw+700:ih:700:0:0xE7E4DC,crop=1920:1080:x='{s['x']}':y={s['y']}:exact=1,format=yuv420p[v0]"
    if s.get('mid'): inp=f"-f lavfi -i color=c=0xF6F5F1:s=1920x1080:r=25";f="[0:v]format=yuv420p,scale=out_color_matrix=bt709:out_range=tv[v0]"
    k=1;last='v0'
    for o in s['ov']:
        a=o['a'];sk=max(0,-a)+o.get('off',0);d=max(0,a)
        inp+=f" -ss {sk:.3f} -i M/{o['id']}.mp4"
        if o['L']=='S': f+=f";[{k}:v]fps=25,setpts=PTS-STARTPTS+{d}/TB{',crop=1190:1080:0:0' if s.get('mid') else ''}[p{k}];[{last}][p{k}]overlay=x='{o['x']}':y=0:eof_action=repeat:enable='between(t,{d-.01:.3f},{o['b']-.01:.3f})'[v{k}]"
        else: f+=f";[{k}:v]fps=25,setpts=PTS-STARTPTS+{d}/TB,split[a{k}][b{k}];[a{k}]crop=960:480:0:0[c{k}];[b{k}]crop=960:480:0:480,format=gray,lutyuv=y='clip((val-16)*255/219,0,255)'[m{k}];[c{k}][m{k}]alphamerge[p{k}];[{last}][p{k}]overlay=x=0:y={o['oy']}:eof_action=repeat:enable='between(t,{d-.01:.3f},{o['b']-.01:.3f})'[v{k}]"
        last=f'v{k}';k+=1
    out.append((s['name'],f"{inp} -filter_complex \"{f}\" -map [{last}] -frames:v {n} {E}"))
os.makedirs('job',exist_ok=True)
names=[n for n,_ in out]
with open('job/shots.txt','w') as h:
    for (n,c),s in zip(out,S): h.write(f"{n}\t{s['nf']}\t{c}\n")
print(len(out),len(set(names)))
open('job/all.txt','w').write('\n'.join(names)+'\n')
