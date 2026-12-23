import h1; from fam import *; import fam
flags(['-O3'])
x='00b20fdc'; C='E(int x, int y) : a(x), b(y) {}'
A=W+PL2+OPD
Q='struct Q { int z[4]; Ar<E> a; };\nstruct G { int z[4]; Q* e; };\nstruct T { int z[6]; G* g; };\n'
FN='void f(T* t, int i, int j, int a, int b) { %s }\n// as ._Z1fP1Tiiii 00b20fdc\n'
V=[]
Es={'n':'struct E { int a, b; E(int x, int y) : a(x), b(y) {} };\n','r':'struct E { int a, b; E(const int& x, const int& y) : a(x), b(y) {} };\n','c':'struct E { int a, b; E(int x, int y) : a(x), b(y) {} E(const E& o) : a(o.a), b(o.b) {} };\n','d':'struct E { int a, b; E(int x, int y) { a = x; b = y; } ~E() {} };\n','p':'struct E { int a, b; };\n','u':'struct E { union { int a; float fa; }; union { int b; float fb; }; E(int x, int y) { a = x; b = y; } };\n','v':'struct E { int v[2]; E(int x, int y) { v[0] = x; v[1] = y; } };\n',
'w':'struct I { int v; I(int x) : v(x) {} };\nstruct E { I a, b; E(I x, I y) : a(x), b(y) {} };\n','l':'struct E { int a, b; E(int x, int y) : a(x), b(y) {} E& operator=(const E& o) { a = o.a; b = o.b; return *this; } };\n'}
for k,e in Es.items():
    for n,b in (('t','t->g[i].e[j].a.push(E(a, b));'),('v','E e(a, b); t->g[i].e[j].a.push(e);'),('w','Ar<E>& r = t->g[i].e[j].a; E e(a, b); r.push(e);')):
        if k=='p': b=b.replace('E(a, b)','e').replace('E e(a, b);','').replace('E(a','e(a'); b='E e; e.a = a; e.b = b; '+b.replace('push(E(a, b))','push(e)')
        s=A+e+Q+FN%b
        V.append((k+n,s))
        V.append((k+n+'V',s.replace('push(const T& x)','push(T x)')))
        V.append((k+n+'W',s.replace('push(const T& x)','push(T x)').replace('at(const T& x)','at(T x)')))
        V.append((k+n+'A',s.replace('new (&d[n]) T(x);','T* q = &d[n]; if (q) *q = x;')))
go(x,V,24,40)
