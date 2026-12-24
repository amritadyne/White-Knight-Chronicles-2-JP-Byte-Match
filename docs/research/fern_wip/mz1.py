import sys,re
import my9; from my9 import *
F.clear()
from hc import hc
s3='void f(C* c, void* o, u32 x) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); u32 z = e->n * 32; if (!c->b->fit(z)) c->grow(); Pk* p = (Pk*)c->b->get(z); for (u32 i = 0; i < e->n; i++) { u32 id = t->a; void* v = fn_00b5b3b0(o, t->b); @@ t++; p += 2; } Bf* q = c->b; q->set = false; q->cur = q->last + z; }'
st=['p->n = 16;','*(vf*)(p + 1) = *(vf*)v;','p->t = 25;','p->u.i.e = id + 9;','p->u.s.c = 0;','p->u.s.d = 0;']
w=sys.argv[1:]
if 'b' in w: hc('00b06cfc','._Z1fP1CPvj',SA+HV+X3+s3,st,8)
st[1]='((vf*)p)[1] = *(vf*)v;'
s2='void f(C* c, void* o, u32 x, u32 m) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); Pk* p = (Pk*)fn_00c62684(c, e->n * 32); u32 k = 0; for (u32 i = 0; i < e->n; i++, t++) { u32 id = t->a; if (!((1 << id) & m)) { void* v = fn_00b5b3b0(o, t->b); @@ } } Bf* q = c->b; q->set = false; q->cur = q->last + k * 32; }'
if 'a' in w: hc('00b02894','._Z1fP1CPvjj',SA+HV+X3+s2,st+['p += 2;','k++;'],12,constraint=lambda o:o.index('p += 2;')>=5)
