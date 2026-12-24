import mx2; from mx2 import *
G2x={k:list(v) for k,v in F.items()}
F.clear()
from mam import main
for a in G2x: F[a]=[(k+str(i),s.replace('struct Pk {',p).replace('u32 b, c; u32 d; };','u32 b, c; u32 d; }%s;'%q)) for k,s in G2x[a] for i,(p,q) in enumerate((('struct __attribute__((may_alias)) Pk {',''),('struct Pk {',' __attribute__((may_alias))')))]
if __name__=='__main__': main()
