# контрольный лист: кадры оверлея поверх базы (бумага + слайд PDF в окне 1080×608, y 260)
import sys, json, glob, os
from PIL import Image
spec_f, pvdir, out = sys.argv[1:4]; ids = sys.argv[4:]
for s in json.load(open(spec_f)):
    if ids and s['id'] not in ids: continue
    E = json.load(open(f"/home/claude/work/pdr/shorts/{s['id']}.edl.json"))['edl']
    fr = []
    for f in sorted(glob.glob(f"{pvdir}/{s['id']}_*.png"), key=lambda x: float(x.rsplit('_', 1)[1][:-4])):
        t = float(f.rsplit('_', 1)[1][:-4]); e = [e for e in E if e['rec'] <= t] or E[:1]; img = e[-1]['img'].split('/')[-1]
        bg = Image.new('RGB', (1080, 1920), (246, 245, 241)); sl = Image.open(f'/home/claude/work/pdr/sl/{img}').convert('RGB').resize((1080, 608)); bg.paste(sl, (0, 260))
        ov = Image.open(f).convert('RGBA'); bg.paste(ov, (0, 0), ov); fr.append(bg.resize((360, 640)))
    sh = Image.new('RGB', (360 * len(fr) + 10 * (len(fr) - 1), 640), 'white')
    for k, im in enumerate(fr): sh.paste(im, (k * 370, 0))
    sh.save(f"{out}/{s['id']}.jpg", quality=85)
