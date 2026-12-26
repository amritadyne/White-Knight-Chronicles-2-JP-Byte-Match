import od7; from od7 import *
F.clear()
R=[]
for pa in ('X* x','X*& x'):
 for un in ('if (unlikely(x == 0)) return false; ','if (likely(x != 0)) { '):
  for lp in ('X** p = h; for (;;) { X* c = *p; if (c == x) break; if (c == 0) return false; p = &c->nx; } ','X** p = h; X* c; while ((c = *p) != x) { if (c == 0) return false; p = &c->nx; } ','X** p = h; X* c; do { c = *p; if (c == x) goto hit; p = &c->nx; } while (c != 0); return false; hit: ','X** p = h; while (*p != x) { if (*p == 0) return false; p = &(*p)->nx; } ','for (X** p = h; ; p = &(*p)->nx) { if (*p == x) { Z } if (*p == 0) return false; } ','X** p = h; X* c = *p; while (c != x) { if (c == 0) return false; p = &c->nx; c = *p; } ','X** p = h; X* c = *p; while (c) { if (c == x) break; p = &c->nx; c = *p; } '):
   for ck in ('if (x == 0) return false; ','if (*p == 0) return false; ',''):
    for asg in ('*p = x->nx; x->nx = 0; ','X* n = x->nx; *p = n; x->nx = 0; '):
     Zb=ck+asg+'return true; '
     b=(lp.replace('Z',Zb) if 'Z' in lp else lp+Zb)
     R.append('static inline bool rm(X** h, %s) { %s%s%s}\n'%(pa,un,b,'} return false; ' if un.endswith('{ ') else ''))
for r in R:
  C('00ad7ef0','P1TP1Xyb',z+XT+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, bool b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; fn_00ad2178(t, x); } fn_00adfd88(&t->m); } }')
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],240); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
