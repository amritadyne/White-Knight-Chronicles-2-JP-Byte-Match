import oe3; from oe3 import *
F.clear()
for cp in ('*p != x','x != *p','*p != y','y != *p'):
 for y in ('X* y = x; ','X* const& y = x; ',''):
  if (not y)!=('y' not in cp): continue
  for pos in range(3):
   if pos and not y: continue
   for ck in ('*p == 0','x == 0','y == 0','!*p'):
    if 'y' in ck and not y: continue
    for lp in ('X** p = h; while (%s && *p != 0) p = &(*p)->nx; ','X** p = h; while (*p != 0 && %s) p = &(*p)->nx; ','X** p; for (p = h; %s && *p; p = &(*p)->nx) ; ','X** p = h; while (%s) { if (*p == 0) return false; p = &(*p)->nx; } ','X** p = h; X* c = *p; while (%s && c != 0) { p = &c->nx; c = *p; } ','X** p = h; X* c; for (c = *p; %s; c = *p) { if (c == 0) return false; p = &c->nx; } '):
     q=lp%(cp.replace('*p','c') if ' c' in lp else cp)
     un='if (unlikely(x == 0)) return false; '
     b=[y+un+q,un+y+q,un+q.replace('X** p',y+'X** p',1)][pos] if pos<2 else 'X** p0 = h; '+un+y+q
     r='static inline bool rm(X** h, X* x) { %sif (%s) return false; ASG return true; }\n'%(b,ck)
     for asg,o in (('*p = x->nx;','x->v = v; x->b = b; x->nx = 0; '),('X* n = x->nx; *p = n;','x->v = v; x->b = b; x->nx = 0; ')):
      C('00ad7ef0','P1TP1Xyb',z+XT+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r.replace('ASG',asg)+'void f(T* t, X* x, u64 v, bool b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { %sfn_00ad2178(t, x); } fn_00adfd88(&t->m); } }'%o)
if __name__=='__main__':
    r=par('00ad7ef0',F['00ad7ef0'],440); q=sorted([(x[0],int(x[2][-7:-4])) for x in r]); print(q[:16])
