import sys,os;AD=sys.argv[1];VT_=sys.argv[2]
import vall; from vex2 import *
B0=dict(vall.B); T=bat.target(AD); L=[]
for k in AX:
    R_=range(12) if k=='site' else range(len(AX[k]))
    for v in R_:
        c=dict(B0); c[k]=(c[k]^(1<<v)) if k=='site' else v; L.append((k,v,c))
def f(t):
    i,(k,v,c)=t
    vall.B.clear(); vall.B.update(c)
    return None
J=[]
for k,v,c in L:
    vall.B.clear(); vall.B.update(c)
    try: J.append((k,v,conv(fin(AD,VT_),FN[AD][1])))
    except AssertionError: pass
def g(t):
    i,(k,v,s)=t; r=compf('8insert_nE',i,s,['-O2']); return (bat.sc(T,r[1]) if r!='x' else 9999,k,v,s)
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print([x[:3] for x in R[:14]]); open(S+'/v1y_%s.cpp'%AD,'w').write(R[0][3])
