import od4; from od4 import *
F.clear()
B=['if (likely(fn_00c5f334(t)) && fn_00c5eb70(x)) { L }','if (fn_00c5f334(t) && fn_00c5eb70(x)) { L }','if (fn_00c5f334(t) && likely(fn_00c5eb70(x))) { L }','if (likely(fn_00c5f334(t) && fn_00c5eb70(x))) { L }','if (unlikely(!fn_00c5f334(t)) || unlikely(!fn_00c5eb70(x))) return; L','if (likely(fn_00c5f334(t))) if (likely(fn_00c5eb70(x))) { L }','if (likely(fn_00c5f334(t))) { bool k = fn_00c5eb70(x); if (k) { L } }','if (likely(okk(t, x))) { L }','if (okk(t, x)) { L }','if (likely(fn_00c5f334(t))) { volatile u32* fq = &x->fl; if (likely(fn_00c5eb70(x))) { L } }','volatile u32* fq = &x->fl; if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { L }','bool k = fn_00c5f334(t); if (likely(k)) { k = fn_00c5eb70(x); if (likely(k)) { L } }','if (likely(fn_00c5f334(t))) { int k = fn_00c5eb70(x); volatile u32* fq = &x->fl; if (likely(k)) { L } }']
for h in A3:
 for o in ('orf(PX, 0x300); ','orf(PX, 0x100 | 0x200); ','{ u32 o; do { o = ld(PX); } while (unlikely(!cas(PX, o, o | 0x300))); } '):
  for b in B:
   for r in RMs[1:]:
    q=b.replace('L',o.replace('PX','fq' if 'fq' in b else '&x->fl')+'fn_00adfe40(&t->m); if (rm(&t->l, x)) { fn_00adfd88(&t->m); fn_00ad1628(t, x); return; } fn_00adfd88(&t->m);')
    C('00ad536c','P1TP1X',z+h+FE+'struct T; struct X { X* nx; u32 z[11]; u32 fl; };\n'+M_+r+'struct T { u64 z[15]; M m; u32 z2[95]; X* l; };\n'+S628+'static inline bool okk(T* t, X* x) { return fn_00c5f334(t) && fn_00c5eb70(x); }\nvoid f(T* t, X* x) { %s }'%q)
if __name__=='__main__':
    r=par('00ad536c',F['00ad536c'],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:16])
