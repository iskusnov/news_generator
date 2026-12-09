import sys; sys.path.insert(0,'.'); from wtools import W
a,b=map(float,sys.argv[1].split('-'))
print(' '.join(f"{w['word']}|{w['start']:.1f}" for w in W if a<=w['start']<=b))
