from mab import *; F.clear()
import mh3; O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
for a in ('00b027c4','00b03420'):
  F[a]=[]
  for k,s in O[a]:
    for j,c in enumerate(('p->v.v = ((UV*)d)->v;','p->v.v = *(V4*)d;')):
      t=s.replace('struct Hd {','union UV { V4 v; };\nstruct Hd {').replace('{ V4 v; };\nvoid','{ UV v; };\nvoid').replace('p->v = *(V4*)d;',c)
      F[a].append((k+'v%d'%j,t))
if __name__=='__main__': main()
