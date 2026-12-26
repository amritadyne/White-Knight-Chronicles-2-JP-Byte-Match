import od7; from od7 import *
F.clear()
for pa in ('X*& x','X* const& x','X* x'):
 for y in ('X* y = x; ','X* const y = x; ',''):
  Y='y' if y else 'x'
  for tst in ('c != Y && c != 0','c && c != Y','Y != c && c != 0','c != 0 && Y != c'):
   for lp in ('X** p = h; X* c = *p; while (T) { p = &c->nx; c = *p; } ','X** p = h; X* c; for (c = *p; T; c = *p) p = &c->nx; '):
    for ck in ('x == 0','y == 0') if y else ('x == 0',):
     for yb in (0,1):
      if yb and not y: continue
      un='if (!likely(x != 0)) return false; '
      r='static inline bool rm(X** h, %s) { %s%s%sif (%s) return false; X* n = x->nx; *p = n; x->nx = 0; return true; }\n'%(pa,(y+un) if yb else (un+y),lp.replace('T',tst.replace('Y',Y)),'',ck)
      C('00ad7ef0','P1TP1Xyb',z+XT+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, bool b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; fn_00ad2178(t, x); } fn_00adfd88(&t->m); } }')
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],240); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
