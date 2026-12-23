import h1; from h1 import *; import fam
x='00b20fdc'; s=F[x][0][1]
C='E(int x, int y) : a(x), b(y) {}'
OL='T* q = d + n; if (q) new (q) T(x); n++;'
V=[('ip',s.replace(C,C+' E(const E& o) { int* p = (int*)this; p[0] = o.a; p[1] = o.b; }')),
('ip2',s.replace(C,C+' E(const E& o) { st(&a, o.a); st(&b, o.b); } static void st(int* p, int v) { *p = v; }')),
('ln',s.replace(OL,'T* q = d + n; if (q) new (q) T(x); in(n); ').replace('bool at(','static void in(u32& k) { k++; } bool at(')),
('ln2',s.replace(OL,'u32* k = &n; T* q = d + *k; if (q) new (q) T(x); ++*k; ')),
('arr',s.replace('struct E { int a, b; '+C+' };','struct E { int v[2]; E(int x, int y) { v[0] = x; v[1] = y; } };')),
('arr2',s.replace('struct E { int a, b; '+C+' };','struct E { int v[2]; E(int x, int y) { v[0] = x; v[1] = y; } E(const E& o) { for (int i = 0; i < 2; i++) v[i] = o.v[i]; } };')),
('op',s.replace('struct E {','struct I { int v; I(int x) : v(x) {} };\nstruct E {').replace('int a, b; E(','I a, b; E(')),
('opc',s.replace('struct E {','struct I { int v; I(int x) : v(x) {} I(const I& o) : v(o.v) {} };\nstruct E {').replace('int a, b; E(','I a, b; E(')),
('two',s.replace('u32 cap; u32 n; T* d; Ar()','u32 cap; u32 n; T* d; Ar()').replace('.a.push(E(a, b))','.a.push2(a, b)').replace('bool at(','bool at2(const int& a, const int& b) { if (n < cap) { T* q = d + n; if (q) new (q) T(a, b); n++; return true; } return false; } void push2(const int& a, const int& b) { if (!at2(a, b)) { rsv(n + 4); at2(a, b); } } bool at('))]
V+=[(l+'I',t.replace('void f(T* t, int i, int j, int a, int b) { t->g[i].e[j].a.push','static inline void pu(Q& q, int a, int b) { q.a.push').replace('(E(a, b)); }','(E(a, b)); }\nvoid f(T* t, int i, int j, int a, int b) { pu(t->g[i].e[j], a, b); }').replace('push2(a, b); }','push2(a, b); }\nvoid f(T* t, int i, int j, int a, int b) { pu(t->g[i].e[j], a, b); }')) for l,t in V]
flags(['-O3']); go(x,V,20,60)
