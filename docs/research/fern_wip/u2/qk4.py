import bat,os,re,itertools
S=os.environ['S']
H='''#include "wkc2.h"
extern "C" int fn_00bc97a0(const char*, const char*);
struct N { int x[3]; const char* s; }; struct V { u8 x; int n; N** d; }; struct T { int x[10]; V v; };
'''
V=[]
heads=('V* v = &t->v; N** e = v->d + v->n; N** i = v->d;','V* v = &t->v; N** i = v->d; N** e = i + v->n;','V& v_ = t->v; N** i = v_.d; N** e = &v_.d[v_.n];')
bod=('if (s) { if (q && !fn_00bc97a0(q, s)) return n; } else if (!q) return n;','if (!s) { if (!q) return n; } else if (q && !fn_00bc97a0(q, s)) return n;','if (!s) { if (!q) return n; continue; } if (!q) continue; if (!fn_00bc97a0(q, s)) return n;','if (q) { if (s && !fn_00bc97a0(q, s)) return n; } else if (!s) return n;')
for h in heads:
 for b in bod:
  for l in ('if (i != e) { do { N* n = *i; ++i; const char* q = n->s; B } while (i != e); }','while (i != e) { N* n = *i; ++i; const char* q = n->s; B }','for (; i != e; ++i) { N* n = *i; const char* q = n->s; B }','while (e != i) { N* n = *i; ++i; const char* q = n->s; B }','for (; i != e; ) { N* n = *i++; const char* q = n->s; B }','while (i < e) { N* n = *i; ++i; const char* q = n->s; B }'):
   for tl in ('return 0;',):
    V.append(H+'N* f(T* t, const char* s) { %s %s %s }\n// as ._Z1fP1TPKc 00b20f0c\n'%(h,l.replace('B',b),tl))
r,D=bat.score('00b20f0c',V,fl=['-O3']); print(r); k=r.index(min(r)); bat.show('00b20f0c',D[k],700); print(V[k]); open(S+('/keep/hw_%s.cpp' if r[k] else '/gm/o3_%s.cpp')%'00b20f0c','w').write(V[k])
