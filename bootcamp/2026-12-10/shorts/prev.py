import json,subprocess,sys
from PIL import Image
for sid in sys.argv[1:]:
    s=json.load(open(sid+'.spec.json')); ts=s['pv'][:7]
    sel='+'.join(f'eq(n\\,{int(t*25)})' for t in ts)
    subprocess.run(f"rm -f prev/{sid}_*.png; ffmpeg -v error -y -c:v libvpx-vp9 -i ovm_{sid}.webm -vf \"select='{sel}'\" -vsync 0 prev/{sid}_%02d.png",shell=True)
    cam=Image.open('prev/cam.png'); W=Image.new('RGB',(360*len(ts),640),'white')
    for i in range(len(ts)):
        bg=Image.new('RGBA',(1080,1920),(246,245,241,255)); bg.paste(cam,(0,260)); ov=Image.open(f'prev/{sid}_{i+1:02d}.png').convert('RGBA'); bg.alpha_composite(ov)
        W.paste(bg.convert('RGB').resize((360,640)),(i*360,0))
    W.save(f'prev/g_{sid}.png')
