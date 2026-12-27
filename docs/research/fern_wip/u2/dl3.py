import dl1,cs,bat
from dl1 import *
K=dict(F); import dl2
def go(a,V,w=900):
    V=[v.replace(E,EC) for v in V]; r,D=cs.score(a,V); i=r.index(min(r)); print(a,r)
    if D[i]: bat.show(a,D[i],w); open(S+'/u2/last_%s.c'%a,'w').write(V[i])
    else: print(getattr(cs.one,'err',''))
if __name__=='__main__':
  for a in ('00b9c6bc','00b9c854','00b9cd24','00b9c994','00b9ca30'): go(a,K[a]+dl2.F.get(a,[])[:8])
