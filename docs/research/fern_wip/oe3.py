import od7; from od7 import *
F.clear()
LP=['X** p = h; X* c = *p; while (c != x) { if (c == 0) return false; p = &c->nx; c = *p; } if (x == 0) return false; ',
'X** p = h; X* c = *p; while (c != x && c != 0) { p = &c->nx; c = *p; } if (x == 0) return false; ',
'X** p = h; X* c = *p; while (c != x && c != 0) { p = &c->nx; c = *p; } if (c == 0) return false; ',
'X** p = h; while (*p != x && *p != 0) p = &(*p)->nx; if (*p == 0) return false; ',
'X** p = h; while (*p && *p != x) p = &(*p)->nx; if (!*p) return false; ',]
UN=['if (unlikely(x == 0)) return false; ','if (!likely(x != 0)) return false; ']
E1_=['X* n = x->nx; *p = n; return true; ','*p = x->nx; return true; ','X* n = c->nx; *p = n; return true; ','*p = (*p)->nx; return true; ']
for pa in ('X* x','X*& x'):
 for lp in LP:
  for un in UN:
   for e in E1_:
    if ' c = ' not in lp and 'c->nx;' in e: continue
    r='static inline bool rm(X** h, %s) { %s%s%s}\n'%(pa,un,lp,e)
    for o in ('x->v = v; x->b = b; x->nx = 0; ','x->nx = 0; x->v = v; x->b = b; ','x->v = v; x->nx = 0; x->b = b; '):
     for ty in ('bool','char'):
      C('00ad7ef0','P1TP1Xy'+{'bool':'b','char':'c'}[ty],z+XT.replace('bool',ty)+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, %s b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { %sfn_00ad2178(t, x); } fn_00adfd88(&t->m); } }'%(ty,o))
if __name__=='__main__':
    r=par('00ad7ef0',F['00ad7ef0'],440); q=sorted([(x[0],int(x[2][-7:-4])) for x in r]); print(q[:16])
