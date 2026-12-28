import subprocess,re,os,sys
from concurrent.futures import ThreadPoolExecutor
O=[(1603.92,'avo_1'),(3200.76,'avo_2'),(4805.32,'avo_3')];U='/mnt/user-data/uploads/PokaTySpal/jobs/prak2/'
os.makedirs('P',exist_ok=True)
L=[l.rstrip('\n').split('\t') for l in open('job/shots.txt')]
def one(l):
    n,nf,c=l;f=f'P/{n}.mp4'
    if os.path.exists(f): return
    m=re.match(r'-ss ([\d.]+) -i A',c)
    if m:
        t=float(m[1]);o,p=[q for q in O if q[0]<=t][-1];c=f'-ss {t-o:.3f} -i {U}{p}.mp4'+c[m.end():]
    c=c.replace('-i M/','-i out/').replace('-threads 2','-threads 1')
    r=subprocess.run(f'ffmpeg -hide_banner -nostdin -v error -y -filter_threads 1 {c} P/{n}.tmp.mp4',shell=True,capture_output=True,text=True)
    g=subprocess.run(f'ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 P/{n}.tmp.mp4',shell=True,capture_output=True,text=True).stdout.strip().strip(',')
    if g==nf: os.rename(f'P/{n}.tmp.mp4',f)
    else: print('FAIL',n,g,nf,r.stderr[:300],flush=True)
with ThreadPoolExecutor(5) as x: list(x.map(one,L))
print('done',len([f for f in os.listdir('P') if 'tmp' not in f]),flush=True)
