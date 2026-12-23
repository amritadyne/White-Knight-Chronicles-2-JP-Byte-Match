import j3; from j3 import *
from pure import pure
x='00b5a87c'
V=dict(F.get(x) or j3.o2.get(x) or [])
print(list(V)[:40])
L=[(l,s) for l,s in V.items() if 'L' in l]
F.clear(); F[x]=L+[(l+'P',pure(s)) for l,s in L]
if __name__=='__main__': main()
