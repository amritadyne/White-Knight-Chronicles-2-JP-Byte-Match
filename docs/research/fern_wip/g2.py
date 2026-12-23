import g1; from g1 import *
from chain import *
import fam
AL='fn_00b2e4dc(m * sizeof(T), 16)'
R=['void rsv(u32 m) { if (cap > m) return; T* q = (T*)%s; fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; }'%AL,
'void rsv(u32 m) { if (m < cap) { return; } else { T* q = (T*)%s; for (u32 i = 0; i < 0; i++) d[i].~T(); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; } }'%AL,
'void rsv(u32 m) { if (cap > m) return; T* q = 0; if (m) q = (T*)%s; if (q) fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; }'%AL,
'void rsv(u32 m) { if (cap > m) return; T* q = (T*)%s; if (n) fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; }'%AL]
R+=[R[0].replace('fn_00bc8580(q, d, n * sizeof(T));','if (n > 0) fn_00bc8580(q, d, n * sizeof(T));'),
'void rsv(u32 m) { if (cap > m) return; T* q = (T*)%s; cpy(q, d, n); fre(d, cap); d = q; cap = m; } static void cpy(T* q, T* d, u32 n) { if (q != d) fn_00bc8580(q, d, n * sizeof(T)); } static void fre(T* d, u32 c) { if (d) fn_00b2e380(d, c * sizeof(T)); }'%AL]
P=['bool push(const T& x) { if (n >= cap) rsv(n + 4); if (n >= cap) return false; new (d + n) T(x); n++; return true; }',
'void push(const T& x) { if (n >= cap) rsv(n + 4); if (n < cap) { new (d + n) T(x); ++n; } }',
'void push(const T& x) { if (n < cap) { new (d + n) T(x); ++n; return; } rsv(n + 4); if (n < cap) push(x); }',
'void push(const T& x) { if (n < cap) { T* q = d + n; if (q) { *q = x; n = n + 1; } } else { rsv(n + 4); if (n < cap) push(x); } }',
'void push(const T& x) { while (n >= cap) { u32 o = cap; rsv(n + 4); if (cap == o) return; } new (d + n) T(x); n++; }',
'bool at(const T& x) { if (n >= cap) return false; T* q = d + n; if (q) { *q = x; n++; } return true; } void push(const T& x) { if (!at(x)) { rsv(n + 4); at(x); } }',
'T* gt() { if (n >= cap) return 0; return d + n; } bool at(const T& x) { T* q = gt(); if (!q) return false; new (q) T(x); n++; return true; } void push(const T& x) { if (n >= cap) rsv(n + 4); at(x); }',
'void push(const T& x) { if (n >= cap) { rsv(n + 4); } if (n < cap) { T* q = &d[n]; if (q != 0) { new (q) T(x); n += 1; } } }']
F.clear()
from g1 import AR
B='struct E { int a, b, c; E(const E& o) { a = o.a; b = o.b; c = o.c; } };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }\n// as ._Z1fP2ArI1EERKS0_ 00c7a838\n'
for i,r in enumerate(R):
    for j,p in enumerate(P):
        F.setdefault('00c7a838',[]).append(('r%dp%d'%(i,j),W+PLN+AR(r,p)+B))
if __name__=='__main__':
    flags(['-O3']); go('00c7a838',F['00c7a838'],40,0)
