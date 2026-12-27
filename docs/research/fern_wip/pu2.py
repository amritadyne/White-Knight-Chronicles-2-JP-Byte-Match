import pu1
from pu1 import *
pu1.h=pu1.h.replace('bool on; u32 rs; Rs* ty;','bool on; Rs* ty;').replace('static inline void push(Op** p, Op* o) {','@N\nstatic inline void push(Op** p, Op* o) {')
i=pu1.B.index('if (@X)')
pu1.B=pu1.B[:i]+'if ((@X) && !unlikely(z)) { add(&t->cnt, 1); M* m = &t->m; fn_00adfe40(m); e->seq = t->seq++; e->on = true; e->tm = tb(); fn_00adfd88(m); } else if (unlikely(z)) { e->ty->er = 0; e->cb(t, t->md, 2, e); e->cb(t, t->md, 3, e); } else { e->ty->er = 0x80010708; e->cb(t, t->md, 3, e); } }'
o1['X']=['!c || o->st == 11','!c || o->st == 11 || false']
o1['K']=['if (unlikely(c) && o->st == 10 && o->a160) { Fh* h = o->a160; o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); }','if (unlikely(c) && o->st == 10) { Fh* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } }','if (unlikely(c)) { if (o->st == 10) { Fh* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } } }','if (unlikely(c) && o->st == 10 && o->a160) { Fh* h = o->a160; o->r.ty = 13; o->st = 11; cp(&o->nm, &h->nm); o->v.set(&h->v); }']
o1['N']=['','struct Lh { Op* h; void ps(Op* o) { if (likely(o != 0)) { o->nx = h; h = o; } } void pt(Op* o) { u32 x = (u32)o; if (likely(x != 0)) { o->nx = h; h = o; } } };\nstatic inline void pu(Op** p, void* v) { if (likely(v != 0)) { Op* o = (Op*)v; o->nx = *p; *p = o; } }\nstatic inline void pw(Op** p, Op* const& o) { if (likely(o != 0)) { o->nx = *p; *p = o; } }\nstatic inline void px(Op** p, u32 v) { if (likely(v != 0)) { Op* o = (Op*)v; o->nx = *p; *p = o; } }\n']
o1['N']=o1['N'][1:]
o1['H']=['px(&t->act, (u32)o);','push(&t->act, o);','((Lh*)&t->act)->ps(o);','((Lh*)&t->act)->pt(o);','pu(&t->act, o);','pw(&t->act, o);','px((Op**)((char*)t + 536), (u32)o);']
pu1.B=pu1.B.replace('push(&t->act, o);','@H').replace('bool c = (o->fl & 0x200) != 0; bool z = isz(o);','@Z')
o1['Z']=['bool c = (o->fl & 0x200) != 0; bool z = isz(o);','bool z = isz(o); bool c = (o->fl & 0x200) != 0;','bool c = (o->fl >> 9) & 1; bool z = isz(o);','bool c = ((const Op*)o)->fl & 0x200 ? true : false; bool z = isz(o);']
def g2(c):
    s=g1(c)
    for k in 'NHZ': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,o1,g2,100)
