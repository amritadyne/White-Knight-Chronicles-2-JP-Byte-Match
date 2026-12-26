import pe1
from pe1 import *
O=dict(F); F.clear()
SH2=[SH[0].replace('B* b = hd; while (b != 0 && n != 0) {','B* b = hd; if (b == 0) return; do { ').replace(' b = p; }',' b = p; } while (b != 0 && n != 0);')]
SH3=[]
for s in SH+SH2:
    SH3+=[s,s.replace('used -= b->sz; n -= b->sz; b->sz = 0;','u32 k = b->sz; used -= k; b->sz = 0; n -= k;')]
    SH3+=[x.replace('likely(','(') for x in SH3[-2:]]
for a in ('00acb8b8','00acbd88','00acecb0'): add(a,V(dt(a),[''],SH3,['fn_00ab6ca0(this, 0x10000100, 3); ' if a=='00acb8b8' else '']))
a='00accbb4'; add(a,V(P+AL+RG+X(a,'void fn_00ae2484(void*)','void fn_00adeb80(void*)','void fn_00adead4(void*)')+TV+'void f(T* t, bool k) { bool o = false; @2 if (!k) { fn_00adeb80(@3); o = true; } @0 t->r.shrink(t->r.used); fn_00ae2484(t->q); if (o) fn_00adead4(@3); }',['t->f1 = 0;'],SH3,['void* w = t->rw;',''],['w']))
F[a]=[x if 'void* w' in x else x.replace('(w)','(t->rw)') for x in F[a]]
a='00ace2e8'; F[a]=[]
for x in O[a][:2]:
    F[a]+=[x,x.replace('int n = t->a.n; if (to >= n) to = n - 1;','int n = t->a.n; if (n <= to) to = n - 1;'),x.replace('int n = t->a.n; if (to >= n) to = n - 1;','int n = t->a.n; if (n <= to) to = n - 1;').replace('i < j ? 1 : -1','j > i ? 1 : -1'),x.replace('int n = t->a.n; if (to >= n) to = n - 1;','A& a = t->a; int n = a.n; if (n <= to) to = n - 1;').replace('t->a.mv','a.mv')]
F[a]+=[x.replace('E* p = b + i; E* q = b + j;','E* q = b + j; E* p = b + i;') for x in F[a]]
a='00ad54e4'; F[a]=[]
for x in O[a]:
    y=x.replace('o->nx = t->l; t->l = o;','ps(&t->l, o);').replace('void f(T* t','static inline void ps(Op** h, Op* o) { o->nx = *h; *h = o; }\nvoid f(T* t')
    z=y.replace('while (o) {','if (o) do {').replace('o = n; }','o = n; } while (o);')
    w=y.replace('while (o) {','for (; o; ) {')
    F[a]+=[y,z,z.replace('ps(&t->l, o);','Op** h = &t->l; o->nx = *h; *h = o;'),y.replace('ps(&t->l, o);','Op** h = &t->l; o->nx = *h; *h = o;'),z.replace('o->er = 0x80010708; ps(&t->l, o);','ps(&t->l, o); o->er = 0x80010708;')]
if __name__=='__main__': run(1000)
