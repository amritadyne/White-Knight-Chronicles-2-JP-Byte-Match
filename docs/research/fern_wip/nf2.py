import sys,os,itertools
import ne8; from ne8 import *
base=body(F['00b82aa4'][77][1])
F.clear()
from mam import main
P=[]
i=base.index('u32 fm = '); j=base.index(';',i)
A=['(t->loc + 1)','8','(t->fmt << 8)']; B=['(t->cube << 2)','(t->dim << 4)','(t->mip << 16)']
for a in itertools.permutations(A):
  for b in (B,[B[1],B[0],B[2]],[B[2],B[0],B[1]]):
    x=' | '.join(a); y=' | '.join(b)
    for e in ('(%s) | (%s)'%(x,y),'(%s) | (%s)'%(y,x),'%s | (%s)'%(x,y)):
      P.append(base[:i]+'u32 fm = '+e+base[j:])
k=body(P[0])
two=[]
for e in ('u32 lo_ = %s; u32 hi_ = %s; u32 fm = lo_ | hi_'%(' | '.join(A),' | '.join(B)),'u32 fm = (t->loc + 1) | (t->cube << 2) | (t->dim << 4) | 8 | (t->fmt << 8) | (t->mip << 16)','u32 l = t->loc + 1; u32 cu = t->cube; u32 dm = t->dim; u32 ft = t->fmt; u32 mi = t->mip; u32 fm = l | (cu << 2) | (dm << 4) | 8 | (ft << 8) | (mi << 16)','u32 l = t->loc + 1; u32 cu = t->cube; u32 dm = t->dim; u32 ft = t->fmt; u32 mi = t->mip; u32 fm = (l | 8 | (ft << 8)) | ((cu << 2) | (dm << 4) | (mi << 16))'):
  P.append(base[:i]+e+base[j:])
C('00b82aa4','v',*P)
if __name__=='__main__': main()
