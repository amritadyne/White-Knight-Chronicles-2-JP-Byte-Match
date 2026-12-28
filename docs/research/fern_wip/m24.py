import re,os
S=os.environ['S']
s=open(S+'/h_00c334fc.cpp').read()
open(S+'/q3/sg_00c334fc.cpp','w').write('// Copy-constructs a record that ends in a std::vector of 4-byte elements.\n'+s)
from k3 import *
print('-----')
i=s.index('struct E {'); H=s[:i]
VS=[('00c36454','fn_00c3165c','struct E { u16 a, b; };',('u32','u32','u32'),'Vec<E>'),]
for a,xl,E,t,vt in VS:
    fs=[]
    h=H.replace('fn_00c33108',xl)
    ws=['struct X { T0 a; T1 b; T2 c; V v; };',
        'struct X { T0 a; T1 b; T2 c; V v; X(const X& o) : a(o.a), b(o.b), c(o.c), v(o.v) { } };',
        'template <class T> struct Wr { T x; Wr(const Wr& o) : x(o.x) {} };\nstruct X { Wr<T0> a; Wr<T1> b; Wr<T2> c; V v; };',
        'template <class T> struct Wr { T x; Wr(const T& o) : x(o) {} operator const T&() const { return x; } };\nstruct X { Wr<T0> a; Wr<T1> b; Wr<T2> c; V v; X(const X& o) : a(o.a), b(o.b), c(o.c), v(o.v) { } };',
        'struct Y { T0 a; T1 b; T2 c; };\nstruct X { Y y; V v; };',
        'struct Y { T0 a; T1 b; };\nstruct X { Y y; T2 c; V v; };',
        'struct Y { T1 b; T2 c; V v; };\nstruct X { T0 a; Y y; };',
        'struct Z { T2 c; V v; };\nstruct Y { T1 b; Z z; };\nstruct X { T0 a; Y y; };',
        'template <class A, class B> struct Pr { A first; B second; Pr(const A& a, const B& b) : first(a), second(b) {} };\nstruct Y { T1 b; T2 c; V v; };\nstruct X { T0 a; Y y; X(const X& o) : a(o.a), y(o.y) { } };',
        'struct X { T0 a; T1 b; T2 c; V v; X(const X& o) : v(o.v) { a = o.a; b = o.b; c = o.c; } };',
        'struct X { T0 a[1]; T1 b[1]; T2 c[1]; V v; X(const X& o) { a[0] = o.a[0]; b[0] = o.b[0]; c[0] = o.c[0]; } };',
        'struct X { T0 h[3]; V v; };',
        'template <class T> inline const T& id(const T& t) { return t; }\nstruct X { T0 a; T1 b; T2 c; V v; X(const X& o) : a(id(o.a)), b(id(o.b)), c(id(o.c)), v(o.v) { } };']
    tys=list(itertools.product(('u32','int','float','void*'),repeat=3)) if a=='00c36454' else [t]
    tys=[t]+[('void*','u32','int'),('u32','int','u32'),('float','float','float'),('u32','float','u32'),('int','void*','u32')]
    for w,k,ty in itertools.product(ws,('new (p) X(o);','cn(p, o);','new ((void*)p) X(o);'),tys):
        x=w
        for n in range(3): x=x.replace('T%d'%n,ty[n])
        fs.append(h+E+'\n'+re.sub(r'\bV v',vt+' v',x)+'\nstatic inline void cn(X* p, const X& o) { new (p) X(o); }\nextern "C" void fn_%s(X* p, const X& o) { %s }\n'%(a,k))
    r=go(a,fs,D=34,out=S+'/h_%s.cpp'%a); print(r[1]//18)
