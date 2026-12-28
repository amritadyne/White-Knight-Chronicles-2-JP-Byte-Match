import sys; AV=sys.argv[1:]; sys.argv=['x']
from qa import *; import time
# qkk.py ADDR OP FORM K0 K1 KS PERIOD
a,op,fo=AV[:3]; k0,k1,ks,per=map(int,AV[3:7]); B=[]; t=time.time()
for k in range(k0,k1,ks):
    R=run(a,op,fo,k,range(0,per,k//2+1)); B.append((*R[0],k))
    if R[0][0]==0 or time.time()-t>90: break
B.sort(); print(a,fo,'k<=',k,B[:8])
