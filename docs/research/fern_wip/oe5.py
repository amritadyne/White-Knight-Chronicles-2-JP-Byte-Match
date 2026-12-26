import oe3; from oe3 import *
F.clear()
LL=['X* c = *p; while (c != Y) { if (c == 0) return false; p = &c->nx; c = *p; } ','X* c = *p; while (Y != c) { if (c == 0) return false; p = &c->nx; c = *p; } ','X* c = *p; while (c != Y && c != 0) { p = &c->nx; c = *p; } ','X* c = *p; while (Y != c && c) { p = &c->nx; c = *p; } ','X* c = *p; if (c != Y) do { if (c == 0) return false; p = &c->nx; c = *p; } while (c != Y); ','X* c = *p; if (c != x) do { if (c == 0) return false; p = &c->nx; c = *p; } while (c != Y); ','X* c = *p; if (c == Y) goto hit; do { if (c == 0) return false; p = &c->nx; c = *p; } while (Y != c); hit: ','X* c = *p; while (true) { if (c == Y) break; if (c == 0) return false; p = &c->nx; c = *p; } ','X* c; while ((c = *p) != Y) { if (c == 0) return false; p = &c->nx; } ']
for l in LL:
 for y,Y in (('','x'),('X* y = x; ','y'),('X* const y = x; ','y')):
  for n in ('x','y'):
   if n=='y' and not y: continue
   for ck in ('x','y'):
    if ck=='y' and not y: continue
    for tail in ('X* n = x->nx; *p = n; x->nx = 0; return true; ','*p = x->nx; x->nx = 0; return true; '):
     for w in range(3):
      un=['if (!likely(%s != 0)) return false; '%n,'if (unlikely(%s == 0)) return false; '%n,'if (%s == 0) return false; '%n][w]
      r='static inline bool rm(X** h, X* x) { %s%sX** p = h; %sif (%s == 0) return false; %s}\n'%(y,un,l.replace('Y',Y),ck,tail)
      C('00ad7ef0','P1TP1Xyc',z+XT.replace('bool','char')+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, char b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; fn_00ad2178(t, x); } fn_00adfd88(&t->m); } }')
if __name__=='__main__':
    r=par('00ad7ef0',F['00ad7ef0'],600); q=sorted([(x[0],int(x[2][-7:-4])) for x in r]); print(q[:16])
