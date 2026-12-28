import sys; sys.argv=['x','1']
from swp import *
a='00bff4b8'; T=bat.target(a); f=mkS(a)
R=[]
for c in range(6):
    k=(c,)+(0,)*12; s=f(k); r=compf('fn_'+a,c,s,['-O2']); R.append((bat.sc(T,r[1]),len(r[1]),c,s))
R.sort(); print([r[:3] for r in R]); open(S+'/m0.cpp','w').write(R[0][3])
