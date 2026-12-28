from tr import *
import os,itertools
S=os.environ['S']; W='#include "wkc2.h"\n'
def G(a,fs,**k): return go(a,[W+f for f in fs],out=S+'/h_%s.cpp'%a,**k)
D='extern "C" void fn_000f3500(void* heap, void* p, u32 size);\n'
B='struct B { virtual void k(); virtual ~B() { } u32 z; };\nstruct M : B { };\nstruct Y : M { virtual ~Y() { } };\n'
r=G('00c1b99c',[D+B+'extern "C" void @(Y* o) { o->Y::~Y(); fn_000f3500(0, o, 8); }\n',D+'struct B { virtual void k(); virtual ~B() { } u32 z; };\nstruct E0 { ~E0() { } };\nstruct M : B, E0 { };\nstruct Y : M { virtual ~Y() { } };\nextern "C" void @(Y* o) { o->Y::~Y(); fn_000f3500(0, o, 8); }\n'])
v=''.join('virtual void a%d(); '%i for i in range(35))
for a,op in (('00c1d694','|'),('00c1d71c','& ~')):
    G(a,['struct A { %svirtual %s get(); virtual %s set(%s f); };\nextern "C" %s @(A* a, u32 m) { return a->set(a->get() %sm); }\n'%(v,t,t2,t3,t4,op) for t,t2,t3,t4 in itertools.product(('u32',),('u32','int'),('u32','int'),('u32','int'))],D=20)
v=''.join('virtual void a%d(); '%i for i in range(3))
G('00bd4064',['struct A { %svirtual %s g(%s p); virtual void h(); virtual %s s(%s x, void* p); };\nextern "C" %s @(A* a, char* p) { return a->s(a->g(p), p + 24); }\n'%(v,t,q,t2,t,t3) for t,q,t2,t3 in itertools.product(('u32','void*'),('void*',),('int','u32','long'),('int','long'))],D=20)
G('00bdf938',['extern "C" { void* fn_00bc3440(u32 n, u32 al); void fn_00bc2ee0(void* d, const void* s, u32 n); void fn_00bc3490(void* p, u32 n); }\nstruct E { u32 w[59]; };\nstruct A { u32 cap, n; E* p; };\nextern "C" void @(A* a, u32 c)\n{\n    if (a->cap >= c) return;\n    E* q = (E*)fn_00bc3440(%s, 16);\n    fn_00bc2ee0(q, a->p, %s);\n    if (a->p) fn_00bc3490(a->p, %s);\n    a->cap = c; a->p = q;\n}\n'%tuple(x) for x in (['c * 236 & ~3','a->n * 236 & ~3','a->cap * 236 & ~3'],['(c * 236 / 4) * 4','(a->n * 236 / 4) * 4','(a->cap * 236 / 4) * 4'],['c * sizeof(E)','a->n * sizeof(E)','a->cap * sizeof(E)'])],D=20)
