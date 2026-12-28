import re,os
S=os.environ['S']
from k3 import *
print('-----')
s=open(S+'/q3/sg_00c334fc.cpp').read(); i=s.index('struct E {'); H=s[:i]
c0='''l = u14(It(r.f), It(r.l), f);'''; assert c0 in H
NEW="""    GV_AI static T* w1(It a, It b, T* d) { for (; a.p != b.p; a.p++, d++) construct(d, *a.p); return d; }
    GV_AI static T* w2(It a, It b, T* d) { for (; a.p != b.p; ++d) construct(d, *a.p++); return d; }
    static It pp(It& x) { It t = x; ++x.p; return t; }
    GV_AI static T* w3(It a, It b, T* d) { for (; a.p != b.p; pp(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T* w4(It a, It b, T* d) { for (; a.p != b.p; ++d) { construct(d, *a.p); a = It(a.p + 1); } return d; }
    static It& pq(It& x) { ++x.p; return x; }
    GV_AI static T* w5(It a, It b, T* d) { for (; a.p != b.p; pq(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T* w6(It a, It b, T* d) { for (It c = a; c.p != b.p; ++c.p, ++d) construct(d, *c.p); return d; }
    GV_AI static T* w7(It a, It b, T* d) { for (It c = a; c.p != b.p; pq(c), ++d) construct(d, *c.p); return d; }
    static bool nq(It a, It b) { return a.p != b.p; }
    GV_AI static T* w8(It a, It b, T* d) { for (; nq(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* w9(It a, It b, T* d) { for (; nq(a, b); pq(a), ++d) construct(d, *a.p); return d; }
"""
H=H.replace("    static T* base(",NEW+"    static T* base(",1)
CP=['l = w%d(It(r.f), It(r.l), f);'%k for k in range(1,10)]+[c0,'l = uc4(It(r.f), It(r.l), f);','l = ucopy(r.f, r.l, f);']
U='struct U { union { u32 a; int i; void* p; }; };\n'
WS=['struct Y { u32 a; u32 b; u32 c; };\nstruct X { Y y; V v; };','struct Y { void* a; void* b; void* c; };\nstruct X { Y y; V v; };','struct Y { E* a; E* b; E* c; };\nstruct X { Y y; V v; };','struct Y { int a; int b; E* c; };\nstruct X { Y y; V v; };',U+'struct Y { U a, b, c; };\nstruct X { Y y; V v; };',U+'struct X { U a, b, c; V v; };','struct Y { union { u32 a; int a1; }; union { u32 b; void* b1; }; union { u32 c; void* c1; }; };\nstruct X { Y y; V v; };','struct Y { u32 a, b, c; } __attribute__((may_alias));\nstruct X { Y y; V v; };',U+'struct Y { u32 a; u32 b; U c; };\nstruct X { Y y; V v; };']
ES=['struct E { u16 a, b; };','struct E { u16 a[2]; };','struct E { u16 a, b; E(const E& o) : a(o.a), b(o.b) { } };']
CO=['new (p) X(o);','cn(p, o);','new (p) X(o); }']
fs=[]
for c,w,e,k in itertools.product(CP,WS,ES,('new (p) X(o);',)):
    fs.append(H.replace('fn_00c33108','fn_00c3165c').replace(c0,c)+e+'\n'+w.replace('V v','Vec<E> v')+'\nextern "C" void fn_00c36454(X* p, const X& o) { %s }\n'%k)
r=go('00c36454',fs,D=34,out=S+'/h_00c36454.cpp'); print(r[1]//27,r[1]//3%9,r[1]%3)
