import pp1
from pp1 import *
pp1.B=pp1.B.replace('char s[256]; u64 a, b;','char s[256];').replace('void fn_00ae2704(void*);','void fn_00ae2704(Fh*, void*);').replace('Bf b; if (unl','@B if (unl')
pp1.B=pp1.B.replace('struct Fh { u32 z0','extern "C" void fn_00ae2704(Fh*, void*); struct Fh { u32 z0').replace('goto out','{ fn_00adfd88(&t->m); return 0; }')
o1['B']=['Bf b;']
o1['Q']=['Fh() {} Fh(int) { fn_00ae2704(this, this + 1); }']
AL='fn_00acf1b0(t)->v0(sg.mx + 88, 0x10300003, 0, 0)'
o1['A']=['h = (Fh*)%s; if (likely(h != 0)) fn_00ae2704(h, h + 1);'%AL,'void* q = %s; h = (Fh*)q; if (likely(q != 0)) fn_00ae2704(h, h + 1);'%AL,'h = (Fh*)%s; if (unlikely(h == 0)) { fn_00adfd88(&t->m); return 0; } fn_00ae2704(h, h + 1);'%AL,'void* q = %s; h = q ? new (q) Fh(1) : 0;'%AL,'Fh* q = (Fh*)%s; if (likely(q != 0)) { fn_00ae2704(q, q + 1); h = q; }'%AL,'h = new (%s) Fh(1);'%AL]
o1['P']=['bool fresh = false; if (!(fl & 0x80)) h = pop(&t->fr); if (h == 0) { @A fresh = true; }','bool fresh; if ((fl & 0x80) == 0 && (h = pop(&t->fr)) != 0) fresh = false; else { @A fresh = true; }','bool fresh; if ((fl & 0x80) == 0 && likely((h = pop(&t->fr)) != 0)) fresh = false; else { @A fresh = true; }','bool fresh = false; if (!(fl & 0x80)) h = pop(&t->fr); if (unlikely(h == 0)) { @A fresh = true; }','bool fresh = true; if (!(fl & 0x80)) h = pop(&t->fr); if (likely(h != 0)) fresh = false; else { @A }','bool fresh = true; if (!(fl & 0x80)) h = pop(&t->fr); if (h != 0) fresh = false; else { @A }','int fresh = 0; if (!(fl & 0x80)) h = pop(&t->fr); if (unlikely(h == 0)) { @A fresh = 1; }']
o1['X']=['if (o) { *p = o->nx; o->nx = 0; }','if (likely(o != 0)) { *p = o->nx; o->nx = 0; }','if (unlikely(o == 0)) return 0; *p = o->nx; o->nx = 0;']
pp1.B=pp1.B.replace('if (o) { *p = o->nx; o->nx = 0; }','@X').replace('fn_00adfd88(&t->m); } return h;','out: fn_00adfd88(&t->m); } return h;')
def gm(c):
    s=pp1.B
    for k in 'QBOPACINVX': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,o1,gm,95)
