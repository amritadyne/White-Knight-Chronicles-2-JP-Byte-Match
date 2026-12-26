import pl9
from pl9 import *
o2['L']=perms(['o->ty = 10;','o->st = 1;','cp(&o->nm, &h->nm);','@Z','o->a160 = h;','o->a184 = off;','o->a112 = off;'],40)
o2['V']=['a = p->a; e = p->e; b = p->b; c = p->c; d = p->d;']+opt['V']
o2['W']=['a = o.a; b = o.b; e = o.e; d = o.d; c = o.c;']+opt['W'][:12]
if __name__=='__main__': 
    desc(a2,o2,gen2,95)
