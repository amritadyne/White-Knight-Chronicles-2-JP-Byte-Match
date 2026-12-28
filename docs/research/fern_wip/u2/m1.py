import sys; sys.argv=['x','1']
from swp import *
a='00bff4b8'; T=bat.target(a); f=mkS(a); J=[]
for c in range(len(AXS['cond'])):
  for lp in range(len(AXS['lp'])):
    for sh in range(4):
        k=[0]*len(KS); k[KS.index('cond')]=c; k[KS.index('lp')]=lp; k[KS.index('sh')]=sh; J.append(tuple(k))
def g(z):
    n,k=z; r=compf('fn_'+a,n,f(k),['-O2']); return (9999,0,k) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k)
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate(J)))
print(sum(r[0]==9999 for r in R),len(R)); [print(r) for r in R[:6]]; open(S+'/m1.cpp','w').write(f(R[0][2])); open(S+'/b5_00bff4b8.txt','w').write('\n'.join(repr(r[2]) for r in R[:60]))
