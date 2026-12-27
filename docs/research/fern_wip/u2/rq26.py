import os,sys
S=os.environ['S']
from rp1 import *
z=open(S+'/fx/o3_00b112d0.cpp').read()
o='Br& a = ((T*)t)->a; Op* i = a.d; Op* e = i + a.n; for (; i != e; ++i) { void* p = i->p; if (p) stub_00b0f3a0(p, n); }'; assert o in z
V=[]
Z=z.replace('struct Br : Ar { ','struct Rp { Op* p; Rp(Op* q) : p(q) {} operator bool() const { return p->p != 0; } }; struct Cf { u64 n; Cf(int k) : n(k) {} void operator()(const Op& o) const { if (o.p) stub_00b0f3a0(o.p, n); } };\ntemplate <class I, class F> static inline void each(I b, I e, F f) { for (; b != e; ++b) f(*b); }\ntemplate <class I> static inline void ea2(I b, I e, int n) { for (; b != e; ++b) if (b->p) stub_00b0f3a0(b->p, n); }\nstatic inline void lf(const Op& o, int n) { if (o.p) stub_00b0f3a0(o.p, n); }\nstatic inline void lg(void* p, int n) { if (p) stub_00b0f3a0(p, n); }\nstatic inline void lh(void* p, int n) { if (!p) return; stub_00b0f3a0(p, n); }\nstruct Br : Ar { void al(int n) { for (Op* i = d; i != d + this->Ar::n; ++i) lg(i->p, n); } void am(int k) { Op* e = d + n; for (Op* i = d; i != e; ++i) lh(i->p, k); } ')
for r in ('Br& a = ((T*)t)->a; each(a.d, a.d + a.n, Cf(n));','Br& a = ((T*)t)->a; ea2(a.d, a.d + a.n, n);','((T*)t)->a.al(n);','((T*)t)->a.am(n);','Br& a = ((T*)t)->a; Op* i = a.d; Op* e = i + a.n; while (i != e) { lf(*i, n); i++; }','Br& a = ((T*)t)->a; Op* i = a.d; Op* e = i + a.n; for (; i != e; i++) lh(i->p, n);','Br& a = ((T*)t)->a; Op* i = a.d; Op* e = i + a.n; for (; i != e; ++i) { if (i->p == 0) continue; stub_00b0f3a0(i->p, n); }','Br& a = ((T*)t)->a; Op* i = a.d; Op* e = i + a.n; if (i != e) { for (;;) { void* p = i->p; ++i; if (p) { stub_00b0f3a0(p, n); if (i != e) continue; break; } if (i == e) break; } }','Br& a = ((T*)t)->a; Op* i = a.d; Op* e = i + a.n; if (i == e) goto o; else goto l; c: if (e == i) goto o; l: { void* p = i->p; ++i; if (!p) goto c; stub_00b0f3a0(p, n); if (e != i) goto l; } o:;','Br& a = ((T*)t)->a; Op* i = a.d; Op* e = i + a.n; for (; !(i == e); ++i) { void* p = i->p; if (p) stub_00b0f3a0(p, n); }'):
 for pre in (0,1):
  v=Z.replace(o,r)
  if pre: v='__asm__(".text\\n");\n'+v
  V.append(v)
go('00b112d0',V)
open(S+'/fx/o3_00b112d0.cpp','w').write(open(S+'/u2/last_00b112d0.cpp').read())
