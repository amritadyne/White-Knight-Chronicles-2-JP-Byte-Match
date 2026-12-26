import pl2
from pl2 import *
import pclimb
c0={k:v[0] for k,v in opt.items()}
g=lambda s: gen(dict(c0,**s))
P={'V':['%s = p->%s;'%(x,x) for x in 'adebc'],'W':['%s = o.%s;'%(x,x) for x in 'eabcd'],'L':['o->a184 = off;','o->a160 = h;','o->ty = 11;','cp(&o->nm, &h->nm);','@Z','o->a112 = off;','o->st = 1;']}
if __name__=='__main__': pclimb.climb(a,P,g)
