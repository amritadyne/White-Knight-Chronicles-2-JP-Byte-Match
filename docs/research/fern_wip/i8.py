from fam import *; import fam
flags(['-O3'])
x='00b20fdc'
A=W+PL2+OPD
Q='struct Q { int z[4]; Ar<E> a; };\nstruct G { int z[4]; Q* e; };\nstruct T { int z[6]; G* g; };\n'
FN='void f(T* t, int i, int j, int a, int b) { %s }\n// as ._Z1fP1Tiiii 00b20fdc\n'
V=[]
C='E(int x, int y) : a(x), b(y) {}'
H='struct H { int v; H(int x) : v(x) {} H(const H& o) { *(int*)this = o.v; } };\n'
for n,e in (('p10','struct E { int a, b; '+C+' E(const E& o) { int* p = (int*)this; p[1] = o.b; p[0] = o.a; } };\n'),
 ('pt','struct E { int a, b; '+C+' E(const E& o) { int* p = (int*)this; int x = o.a, y = o.b; p[0] = x; p[1] = y; } };\n'),
 ('pp','struct E { int a, b; '+C+' E(const E& o) { int* p = (int*)this; *p++ = o.a; *p = o.b; } };\n'),
 ('Cyx','struct E { int a, b; E(int x, int y) { b = y; a = x; } E(const E& o) { int* p = (int*)this; p[0] = o.a; p[1] = o.b; } };\n'),
 ('hb',H+'struct E { H a, b; E(int x, int y) : a(x), b(y) {} E(const E& o) : a(o.a), b(o.b) {} };\n'),
 ('hr',H+'struct E { H a, b; E(const H& x, const H& y) : a(x), b(y) {} };\n'),
 ('hm',H.replace('*(int*)this = o.v;','int* p = &v; *p = o.v;')+'struct E { H a, b; E(int x, int y) : a(x), b(y) {} };\n'),
 ('hi',H.replace('H(int x) : v(x) {}','H(int x) { *(int*)this = x; }')+'struct E { H a, b; E(int x, int y) : a(x), b(y) {} };\n'),
 ('hc',H.replace('H(const H& o) { *(int*)this = o.v; }','')+'struct E { H a, b; E(int x, int y) : a(x), b(y) {} };\n'),
 ('hv',H.replace('H(int x) : v(x) {}','H(int x) : v(x) {} operator int() const { return v; }').replace('= o.v;','= (int)o;')+'struct E { H a, b; E(int x, int y) : a(x), b(y) {} };\n'),
 ('two','struct E { int a, b; '+C+' E(const E& o) { *(int*)&a = o.a; *(int*)&b = o.b; } };\n'),
 ('two2','struct E { int a, b; '+C+' E(const E& o) { int* p = &a; int* q = &b; *p = o.a; *q = o.b; } };\n'),
 ('two3','struct E { int a, b; '+C+' E(const E& o) { int* q = &b; int* p = &a; *p = o.a; *q = o.b; } };\n')):
    for k,g in (('','E(a, b)'),('r','E(b, a)')):
        ee=e
        if k: ee=e.replace('E(int x, int y)','E(int y, int x)')
        V.append((n+k,A+ee+Q+FN%('t->g[i].e[j].a.push(%s);'%g)))
go(x,V,30,30)
