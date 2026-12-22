import json,subprocess,sys,os
# qa_sheet.py <jobdir> <outdir> <prefix> <out.png>  — кадры финалов в концах сцен (по строке на ролик)
J,O,pre,png=sys.argv[1:5]
S=json.load(open(J+'/specs_motion.json')); rows=[]
tmp='/tmp/qa_'+pre; os.makedirs(tmp,exist_ok=True)
for s in S:
    f=f"{O}/{pre}_{s['id']}.mp4"
    if not os.path.exists(f): continue
    ts=[1.5]+[round(x['out']-0.4,2) for x in s['scenes'][1:]]+[s['dur']-1.0]
    ts=ts[:9]
    sel='+'.join(f"eq(n\\,{int(t*25)})" for t in ts)
    out=f"{tmp}/{s['id']}.png"
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f,'-vf',f"select='{sel}',scale=200:-2,tile=9x1:color=white",'-frames:v','1','-fps_mode','vfr',out])
    rows.append(out)
args=[]
for r in rows: args+=['-i',r]
n=len(rows)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*args,'-filter_complex',''.join(f'[{i}]' for i in range(n))+f'vstack=inputs={n}',png])
print(png,n)
