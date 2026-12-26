import od7; from od7 import *
F.clear()
# base: od9 score-4 shape; vary the user side
RR=['static inline bool rm(X** h, X* x) { if (unlikely(x == 0)) return false; X** p = h; X* c = *p; while (c != x) { if (c == 0) return false; p = &c->nx; c = *p; } if (x == 0) return false; X* n = x->nx; *p = n; x->nx = 0; return true; }\n',
'static inline bool rm(X** h, X* x) { if (unlikely(x == 0)) return false; X** p = h; X* c = *p; while (c != x) { if (c == 0) return false; p = &c->nx; c = *p; } if (x == 0) return false; *p = x->nx; x->nx = 0; return true; }\n',
'static inline bool rm(X** h, X*& x) { if (!likely(x != 0)) return false; X** p = h; X* c = *p; while (c != x && c != 0) { p = &c->nx; c = *p; } if (x == 0) return false; X* n = x->nx; *p = n; x->nx = 0; return true; }\n']
SU=['if (rm(&t->l, x)) { %s fn_00ad2178(t, x); }','if (rm(&t->l, y)) { %s fn_00ad2178(t, x); }','if (rm(&t->l, x)) { %s fn_00ad2178(t, y); }','bool k = rm(&t->l, x); if (k) { %s fn_00ad2178(t, x); }']
GU=['if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %s }','if (!likely(fn_00c5f334(t))) return; if (!likely(fn_00c5eb70(x))) return; %s']
ORD=['x->v = v; x->b = b;','x->b = b; x->v = v;','y->v = v; x->b = b;','x->v = v; y->b = b;','y->b = b; x->v = v;','x->b = b; y->v = v;']
for r in RR:
 for su in SU:
  for g in GU:
   for o in ORD:
    b=g%('fn_00adfe40(&t->m); '+su%o+' fn_00adfd88(&t->m);')
    C('00ad7ef0','P1TP1Xyb',z+XT+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, bool b) { X* y = x; %s }'%b)
if __name__=='__main__':
    r=par('00ad7ef0',F['00ad7ef0'],240); q=sorted([(x[0],int(x[2][-7:-4])) for x in r]); print(q[:16])
