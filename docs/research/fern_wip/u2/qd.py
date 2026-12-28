import sys; AV=sys.argv[1:]; sys.argv=["x"]
from qn import *
for x in AV:
    a,op,l,s,n=x.split(','); p,q=build(a,int(op),l,s) if l in ("do","goto") else (build(a,int(op),"do","x")[0],NU[s]+Q); go(a,[PRE+p+''.join('extern int d%d;'%z for z in range(int(n)))+'\n'+q],None,900)
