import pl1
from pl1 import *
import pk8
L45=opt['L'][45]; print(L45)
opt['V']=['a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;','e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;']+[V11]
base=['o->ty = 11;','cp(&o->nm, &h->nm);','@Z','o->a160 = h;','o->st = 1;','o->a184 = off;','o->a112 = off;']
opt['L']=[L45.replace('o->v.set(&v);','@Z'),' '.join(base)]+[x for x in perms(base,60)]
opt['Z']=['o->v.set(&v);','o->v = v;','o->v.as(v);','o->v.a = v.a; o->v.b = v.b; o->v.c = v.c; o->v.d = v.d; o->v.e = v.e;','{ V* q = &o->v; q->a = v.a; q->b = v.b; q->c = v.c; q->d = v.d; q->e = v.e; }','stv(o, v);','stw(o, &v);']
opt['G']=['V v(h->v);','V v; v.set(&h->v);','V v; v = h->v;','const V v(h->v);']
opt['N']=['a = o.a; b = o.b; c = o.c; d = o.d; e = o.e;','e = o.e; a = o.a; b = o.b; c = o.c; d = o.d;','if (this != &o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; }']
pk8.T_=pk8.T_.replace('V() {}','V() {} V& operator=(const V& o) { @N return *this; } void as(V o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; }').replace('\nOp* f(','\nstatic inline void stv(Op* o, V v) { o->v = v; }\nstatic inline void stw(Op* o, const V* p) { o->v.a = p->a; o->v.b = p->b; o->v.c = p->c; o->v.d = p->d; o->v.e = p->e; }\nOp* f(')
def gen(c):
    s=pk8.T_
    for k in ('L','Z','V','W','C','D','E','F','S','G','N'): s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,opt,gen,88)
