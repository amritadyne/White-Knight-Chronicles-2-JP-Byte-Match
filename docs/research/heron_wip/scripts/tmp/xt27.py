import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/008f9120.cpp').read(); R=[]
for m in range(16):
    x=s
    if m&1: x=x.replace('int k10272;','float k10272;')
    if m&2: x=x.replace('int k10280, k10284;','float k10280, k10284;')
    if m&4: x=x.replace('int k10844;','float k10844;')
    if m&8: x=x.replace('k10280 = 0; s->k10284 = 0;','k10284 = 0; s->k10280 = 0;')
    R.append((ns(x),m,x))
R.sort(key=lambda r:r[0]); print([r[:2] for r in R]); open('build/heron/uk/008f9120.cpp','w').write(R[0][2])
