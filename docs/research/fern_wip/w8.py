import os
import r1; from r1 import *
import q8
F.clear(); b=open(os.environ['S']+'/b1b0e4_14.txt').read()
a0=[x for x in SS if x in b][-1]; c0=max((x for x in AA if x in b),key=len); print(SS.index(a0),AA.index(c0))
def A_(a,k,t): F.setdefault(a,[]).append((k,t))
E0='o->b.asg(m->d->v[i]->nm);'; assert E0 in b
for i,a in enumerate(SS):
  for j,c in enumerate(AA): A_('00b1b0e4','%d%d'%(i,j),b.replace(a0,a).replace(c0,c))
for k,v in {'x':'const char* z = m->d->v[i]->nm; o->b.asg(z);','y':'D1* d = m->d->v[i]; o->b.asg(d->nm);','z':'D1** d = m->d->v; o->b.asg(d[i]->nm);','w':'D2* d = m->d; o->b.asg(d->v[i]->nm);'}.items(): A_('00b1b0e4',k,b.replace(E0,v))
if __name__=='__main__': main()
