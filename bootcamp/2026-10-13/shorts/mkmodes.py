# Режим каждой секунды записи Zoom 2782×1322 (урок 13.10) по прокси 1 к/с → /home/claude/work/b1013/modes.npy
# scr.raw: ffmpeg -i proxy_screen.mp4 -vf scale=160:76,format=gray -f rawvideo scr.raw
# L — лектор на весь кадр (NCC фона с эталоном t=900 > 0,6); S — демонстрация с миниатюрой справа сверху; O — другое (участник).
import numpy as np
A = np.memmap('/home/claude/work/b1013/scr.raw', np.uint8, 'r').reshape(-1, 76, 160).astype(np.float32)
def ncc(a, b):
    a = a - a.mean(); b = b - b.mean(); return float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9))
bg = lambda f: f[0:30, 14:60]; ref = A[900]; M = []
for f in A:
    if ncc(bg(f), bg(ref)) > 0.6: M.append('L')
    elif f[0:10, 141:159].mean() > 25 and f[14:76, 150:159].mean() < 15: M.append('S')
    else: M.append('O')
np.save('/home/claude/work/b1013/modes.npy', np.array(M))
