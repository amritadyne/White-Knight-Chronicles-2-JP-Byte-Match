from mab import *; F.clear()
import mh3; O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
for a in ('00b027c4','00b03420'):
  F[a]=[]
  for k,s in O[a]:
    for j,(p,c) in enumerate((('union V { V4 v;','p->v.v = d->v;'),('union V { V4 v;','p->v = *d;'))):
      t=s.replace('typedef __attribute__((altivec(vector__))) float V4;\n','').replace('union V {','typedef __attribute__((altivec(vector__))) float V4;\n'+p).replace('{ V4 v; };\nvoid','{ V v; };\nvoid').replace('p->v = *(V4*)d;',c)
      F[a].append((k+'v%d'%j,t))
if __name__=='__main__': main()
