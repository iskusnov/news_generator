import sys; sys.path.insert(0,'.'); from wtools import show
for a in sys.argv[1:]:
    x,y=map(float,a.split('-')); show(x,y)
