import bat
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
s=open('build/try/z7.cpp').read()
def one(a):
    k,kind=a
    d={'decl':'extern int d%d_;','fn':'int g%d_(int a) { return a + 1; }','st':'struct S%d_ { int a, b; };','ty':'typedef int T%d_;'}[kind]
    x=s.replace('struct X {','%s\nstruct X {'%' '.join(d%i for i in range(k)),1)
    D=bat.comp([(0,x)],['-O2']); return a,bat.sc(bat.target('00ad7ef0'),D[0]) if 0 in D else 999
J=[(k,kd) for kd in ('decl','fn','st') for k in list(range(0,12))+[20,33,50,77,100,150]]
with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
for kd in ('decl','fn','st'): print(kd,[(k,r) for (k,q),r in R if q==kd])
