import pl2,sys
from pl2 import *
import pclimb
c0={k:v[0] for k,v in opt.items()}
def g(s):
    s=dict(s); s['D']='u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; '+s['D']; return gen(dict(c0,**s))
P={'V':['%s = p->%s;'%(x,x) for x in 'adebc'],'W':['%s = o.%s;'%(x,x) for x in 'eabcd'],'L':['o->ty = 11;','cp(&o->nm, &h->nm);','@Z','o->a160 = h;','o->st = 1;','o->a184 = off;','o->a112 = off;'],'D':['d->h = n->h;','d->s = (const char*)r;']}
if __name__=='__main__': pclimb.climb(a,P,g,T=int(sys.argv[2]),seed=int(sys.argv[1]))
