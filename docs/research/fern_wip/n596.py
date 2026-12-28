import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n595 import *
r=run(a,sy,J,['-O2']); print([z[:2] for z in r[:8]])
open(S+'/tw.cpp','w').write(J[r[0][2]][0])
