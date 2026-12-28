import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
import time
s=open('src/game/hk3_00cc1b40.cpp').read().split('// as')[0]
s=re.sub(r'(?m)^extern int d\d+.*\n','',s)
ty=sys.argv[1]; a=sys.argv[2]; rng=range(int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
x=s.replace('00cc1b40',a)
if ty!='ptr': x=x.replace('typedef C5_%s* D_%s;'%(a,a),'typedef %s D_%s;'%(ty,a))
J=[]
for n in rng:
    y=x.replace('template <class T> static inline void sw',''.join('extern int d%d;'%k for k in range(n))+'\ntemplate <class T> static inline void sw',1); J.append((y,n))
sy='quickSortRecursive'
R=run(a,sy,J,HF,6)
open(S+'/q_%s_%s.cpp'%(a,ty),'w').write(J[R[0][2]][0])
