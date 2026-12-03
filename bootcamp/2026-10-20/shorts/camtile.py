# Урок 20.10: отдельной камеры лектора (avo) нет — только галерея Zoom gvo 1280×720, где плитка лектора 640×360 меняет место.
# Лектор — единственная цветная плитка (Полина — ч/б фильтр, tl;dv и выключенные камеры — серые). Место плитки по секундам:
#   прокси gvo 1 к/с 160×90 (gvo160.raw) → максимум средней насыщенности среди позиций TL/TR/ML/MR/BC → прогоны → camruns.json;
#   границы смен уточнены по 25 к/с (±3 с) → cam_filter.txt (crop=640:360 с x/y от t, scale 1080:608) → задание b1020_cam2.sh → in/b1020/cam.mp4 (общий таймлайн).
import numpy as np, json
A = np.memmap('/home/claude/work/b1020/gvo160.raw', np.uint8, 'r').reshape(-1, 90, 160, 3)
R = {'TL': (0, 0), 'TR': (80, 0), 'BL': (0, 45), 'BR': (80, 45), 'BC': (40, 45), 'ML': (0, 22), 'MR': (80, 22)}
P = {'TL': (0, 0), 'TR': (640, 0), 'ML': (0, 180), 'MR': (640, 180), 'BC': (320, 360), 'BL': (0, 360), 'BR': (640, 360)}
def sat(f, x, y):
    t = f[y:y + 45, x:x + 80].astype(np.float32); mx = t.max(2); mn = t.min(2); return ((mx - mn) / (mx + 1)).mean()
lab = []
for f in A:
    sc = {k: sat(f, *v) for k, v in R.items()}; k = max(sc, key=sc.get); lab.append(k if sc[k] > 0.12 else '-')
cur = 'TR'; runs = []
for s, k in enumerate(lab):
    k = cur if k == '-' else k; cur = k
    if runs and runs[-1][2] == k: runs[-1][1] = s + 1
    else: runs.append([s, s + 1, k])
runs[0][0] = 0
REFINE = {1826: 1825.64, 2368: 2367.96, 2408: 2407.92, 2474: 2474.28, 2479: 2479.08, 2666: 2666.28, 4178: 4178.08, 4210: 4210.4, 4347: 4346.92, 4757: 4757.36, 5145: 5144.84}  # по 25 к/с
X = str(P[runs[-1][2]][0]); Y = str(P[runs[-1][2]][1])
for a, b, k in reversed(runs[:-1]):
    b = REFINE.get(b, b); X = f"if(lt(t,{b}),{P[k][0]},{X})"; Y = f"if(lt(t,{b}),{P[k][1]},{Y})"
json.dump(runs, open('/home/claude/work/b1020/camruns.json', 'w'))
open('/home/claude/work/b1020/cam_filter.txt', 'w').write(f"crop=640:360:'{X}':'{Y}',scale=1080:608:flags=lanczos,setsar=1\n")
print(runs)
