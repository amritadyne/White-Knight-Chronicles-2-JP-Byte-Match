from fam import *; import fam
flags(['-O3'])
x='00b20fdc'
A=W+PL2+OPD
Q='struct Q { int z[4]; Ar<E> a; };\nstruct G { int z[4]; Q* e; };\nstruct T { int z[6]; G* g; };\n'
FN='void f(T* t, int i, int j, int a, int b) { %s }\n// as ._Z1fP1Tiiii 00b20fdc\n'
V=[]
C='E(int x, int y) : a(x), b(y) {}'
for n,e in (('p','struct E { int a, b; '+C+' E(const E& o) { int* p = (int*)this; p[0] = o.a; p[1] = o.b; } };\n'),
 ('q','struct E { int a, b; '+C+' E(const E& o) { int* p = (int*)this; const int* r = (const int*)&o; p[0] = r[0]; p[1] = r[1]; } };\n'),
 ('u','typedef unsigned long long E;\n#define E(a, b) (((E)(a) << 32) | (u32)(b))\n'),
 ('h','struct H { int v; H(int x) : v(x) {} H(const H& o) { *(int*)this = o.v; } };\nstruct E { H a, b; E(int x, int y) : a(x), b(y) {} };\n'),
 ('s','static inline void st(int* p, int v) { *p = v; }\nstruct E { int a, b; '+C+' E(const E& o) { st((int*)this, o.a); st((int*)this + 1, o.b); } };\n'),
 ('i','static inline void st(int& p, const int& v) { p = v; }\nstruct E { int a, b; '+C+' E(const E& o) { st(a, o.a); st(b, o.b); } };\n'),
 ('e','struct E { enum K { k0, k1 = 0x7fffffff } a, b; E(int x, int y) : a((K)x), b((K)y) {} };\n'),
 ('f','struct Rx;\nstruct E { Rx* a; Rx* b; E(int x, int y) : a((Rx*)x), b((Rx*)y) {} };\n'),
 ('g','struct E { int a; Rx* b; E(int x, int y) : a(x), b((Rx*)y) {} };\n')):
    s=A+e+Q+FN%'t->g[i].e[j].a.push(E(a, b));'
    V.append((n,s))
    V.append((n+'v',s.replace('push(const T& x)','push(T x)').replace('at(const T& x)','at(T x)')))
    V.append((n+'P',s.replace('push(E(a, b))','push((const E&)E(a, b))').replace('int a, int b)','const int a, const int b)')))
flags(['-O3']); go(x,V,30,30)
flags(['-O3','-fno-strict-aliasing']); go(x,V[:3],3,30)
