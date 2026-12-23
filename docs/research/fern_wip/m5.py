import sys,sweep,j3
from concurrent.futures import ThreadPoolExecutor
from pure import pure
x='00b5a87c'
V=dict(j3.F.get(x) or j3.o2.get(x))
L=[(l+t,f(s)) for l,s in V.items() for t,f in (('',lambda s:s),('P',pure))]
sweep.flags(['-O3'])
with ThreadPoolExecutor(3) as p: r=sorted(p.map(sweep.one,[(x,500+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda q:q[0])
for q in r[:6]: print(q)
sweep.show(x,r[0][2],30)
