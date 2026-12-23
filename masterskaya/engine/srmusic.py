import re
s=open('snd.py').read();exec(s[:s.index("save('intro'")])
T=106;ev=[];bs=[]
P=[[(0,72),(3,76),(6,79),(10,76),(14,74)],[(0,69),(3,72),(6,76),(10,72),(14,71)],[(0,65),(3,69),(6,72),(10,69),(14,67)],[(0,67),(3,71),(6,74),(10,79),(12,76),(14,74)]]
B=[48,45,41,43]
bars=int(T/(16*.25))
for b in range(bars):
    for t,n in P[b%4]: ev.append((b*16+t,n+(12 if b%8==7 and t>8 else 0)))
    for t in(0,6,8,14): bs.append((b*16+t,B[b%4]+(7 if t==14 else 0)))
save('srbed',mel(T,ev,bs,.25),.6)
