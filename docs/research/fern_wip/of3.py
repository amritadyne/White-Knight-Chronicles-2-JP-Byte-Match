import oe9; from oe9 import *
F.clear()
R3=[]
for un in ('','if (unlikely(x == 0)) return false; '):
 for y in ('X* y = x; ',''):
  Y='y' if y else 'x'
  for lp in ('X** p = h; X* c = *p; while (c != Y) { if (c == 0) return false; p = &c->nx; c = *p; } ','X** p = h; X* c = *p; while (c != Y && c != 0) { p = &c->nx; c = *p; } ','X** p = h; while (*p != Y && *p != 0) p = &(*p)->nx; '):
   for e in ('if (x == 0) return false; A return true; ','if (*p == 0) return false; A return true; ','if (*p != 0) { A return true; } return false; ','if (x != 0) { A return true; } return false; ','bool k = false; if (*p != 0) { A k = true; } return k; ','bool k = false; if (x != 0) { A k = true; } return k; ','bool k; if (*p != 0) { A k = true; } else k = false; return k; ','bool k; if (x != 0) { A k = true; } else k = false; return k; '):
    for A in ('*p = x->nx; x->nx = 0; ','X* n = x->nx; *p = n; x->nx = 0; '):
     R3.append('static inline bool rm(X** h, X* x) { %s%s%s%s}\n'%(un,y,lp.replace('Y',Y),e.replace('A ',A)))
E3='t->n--; if (unlikely(x->fl & 0x80)) { fn_00ae268c(x); fn_00acf1b0(t)->v1(x, 0x10300003, 0, 0); } else { x->w84 = 0; x->t = t; push(&t->fr, x); }'
for r in R3:
 for w in range(3):
  bd='fn_00adfe40(&t->m); '+['if (likely(rm(&t->l, x)))','bool k = rm(&t->l, x); if (likely(k))','if (unlikely(!rm(&t->l, x))) ; else'][w]+' { fn_00acf114(x->q, 0); %s } fn_00adfd88(&t->m);'%E3
  C('00ad3ea4','P1TP1X',z+FE+'struct T; struct X { u32 z[2]; T* t; X* nx; u32 z2[8]; u8 q[32]; u32 fl; u32 w84; };\n'+M_+r+'static inline void push(X** h, X* x) { x->nx = *h; *h = x; }\nstruct T { u64 z[2]; M m; u32 z2[128]; X* fr; X* l; int n; };\n'+E1+S1b0+'void f(T* t, X* x) { if (likely(x != 0)) { %s } }'%bd)
if __name__=='__main__':
  for a in sys.argv[1:] or F:
    r=par(a,F[a],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:10])
