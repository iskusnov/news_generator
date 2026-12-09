import sys; sys.path.insert(0,'.')
from env import db
import numpy as np
for a in sys.argv[1:]:
    t,lo,hi=map(float,a.split(':'))
    print(f'{t}: '+' '.join(f'{x:.2f}:{db(x,0.02):.0f}' for x in np.arange(t+lo,t+hi,0.02)))
