from fam import *; import fam
E3='struct E { int a, b, c; };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }'
for x in ('00c7a838','00c7a9c8'): ad(x,'._Z1fP2ArI1EERKS0_',E3,p=PA)
VE='#include <altivec.h>\ntypedef vector float V4;\nstruct E { V4 a, b, c, d; %s };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }'
ad('00c6e3b8','._Z1fP2ArI1EERKS0_',VE%'',VE%'E(const E& o) : a(o.a), b(o.b), c(o.c), d(o.d) {}',VE%'E(const E& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; b = y; d = w; c = z; a = x; }',VE%'E(const E& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; a = x; b = y; c = z; d = w; }','#include <altivec.h>\ntypedef vector float V4;\nstruct M { V4 a[4]; M& operator=(const M& o) { a[0] = o.a[0]; a[1] = o.a[1]; a[2] = o.a[2]; a[3] = o.a[3]; return *this; } };\nstruct E { M m; };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }',p=PA)
TT='struct Q { int z[4]; Ar<E> a; };\nstruct G { int z[4]; Q* e; };\nstruct T { int z[6]; G* g; };\nvoid f(T* t, int i, int j, int a, int b) { %s; }'
ad('00b20fdc','._Z1fP1Tiiii','struct E { int a, b; E(int x, int y) : a(x), b(y) {} };\n'+TT%'t->g[i].e[j].a.push(E(a, b))','struct E { int a, b; E(int x, int y) : a(x), b(y) {} };\n'+TT%'E e(a, b); Ar<E>& r = t->g[i].e[j].a; r.push(e)','struct E { int a, b; };\n'+(TT%'t->g[i].e[j].a.push2(a, b)'),p=PA)
F['00b20fdc'][2]=('2',F['00b20fdc'][2][1].replace('void push(','bool at2(int a, int b) { if (n < cap) { T* q = d + n; if (q) { q->a = a; q->b = b; } n++; return true; } return false; } void push2(int a, int b) { if (!at2(a, b)) { rsv(n + 4); at2(a, b); } } void push('))
if __name__=='__main__': main()
