from fam import *; import fam
PLN='inline void* operator new(unsigned int, void* p) { return p; }\n'
G=['void rsv(u32 m) { if (m <= cap) return; T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; }',
'void rsv(u32 m) { if (cap > m) return; T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; }',
'void rsv(u32 m) { if (cap <= m) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); cap = m; d = q; } }']
PU=['T* nx() { return n < cap ? d + n : 0; } void push(const T& x) { if (n >= cap) rsv(n + 4); T* q = nx(); if (!q) return; *q = x; n++; }',
'T* nx() { return n < cap ? d + n : 0; } void push(const T& x) { if (n >= cap) rsv(n + 4); T* q = nx(); if (q) { new (q) T(x); n++; } }',
'T* nx() { if (n >= cap) { rsv(n + 4); if (n >= cap) return 0; } return d + n; } void push(const T& x) { T* q = nx(); if (q) { new (q) T(x); n++; } }',
'T* nx() { if (n >= cap) rsv(n + 4); if (n < cap) return d + n; return 0; } void push(const T& x) { T* q = nx(); if (q) { *q = x; n++; } }',
'T* nx() { return n < cap ? d + n : 0; } void push(const T& x) { if (n < cap) { T* q = d + n; if (q) { *q = x; n++; } } else { rsv(n + 4); if (n < cap) { T* q = d + n; if (q) { *q = x; n++; } } } }']
AA='~Ar() {'
def AR(g,p): return PF.replace('T& operator[](int i) { return d[i]; } };\ntemplate <class T> struct Pn',g+' '+p+' };\ntemplate <class T> struct Pn',1)
V4='#include "wkc2_vmath.h"\n'
def each(x,sym,body,pre=''):
    for i,g in enumerate(G):
        for j,p in enumerate(PU):
            F.setdefault(x,[]).append(('g%dp%d'%(i,j),W+PLN+pre+AR(g,p)+body+'\n// as '+sym+' '+x+'\n'))
for x in ('00c7a838','00c7a9c8'): each(x,'._Z1fP2ArI1EERKS0_','struct E { int a, b, c; };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }')
each('00b20fdc','._Z1fP1Tiiii','struct E { int a, b; E(int x, int y) : a(x), b(y) {} };\nstruct Q { int z[4]; Ar<E> a; };\nstruct G { int z[4]; Q* e; };\nstruct T { int z[6]; G* g; };\nvoid f(T* t, int i, int j, int a, int b) { t->g[i].e[j].a.push(E(a, b)); }')
F['00b20fdc']=[(l,s.replace('int z[4]; Q* e; };','int z[4]; Q* e; };').replace('struct Q { int z[4]; Ar<E> a; };','struct Q { int z[4]; Ar<E> a; };')) for l,s in F['00b20fdc']]
each('00c6e3b8','._Z1fP2ArI1EERKS0_','struct E { vec_float4 a, b, c, d; E(const E& o) : a(o.a), b(o.b), c(o.c), d(o.d) {} };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }','#include <altivec.h>\ntypedef vector float vec_float4;\n')
if __name__=='__main__': main()
