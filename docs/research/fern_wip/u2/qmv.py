import sys; A2=sys.argv[1:]; sys.argv=['x']
from qmm import *
a,op,fo,lo,hi,st=A2[0],A2[1],A2[2],*map(int,A2[3:6])
for n in map(int,A2[6:]):
    R=run2(a,op,fo,[(n,m) for m in range(lo,hi,st)]); R.sort(key=lambda x:x[2]); print(n,[(v,m) for i,(v,_,m) in enumerate(R) if i==0 or R[i-1][0]!=v])
