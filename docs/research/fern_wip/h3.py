from tr import *
import os,itertools
S=os.environ['S']; W='#include "wkc2.h"\nextern void* g_0135a4f0[]; extern void* g_0135b048[]; extern void* g_01359548[]; extern void* g_0135a9f0[]; extern void* g_01359f48[]; extern void* g_01354f68[]; extern void* g_01357b88[]; extern void* g_01366438[]; extern void* g_01357e80[]; extern void* g_013564a8[];\nvoid operator delete(void* p) throw() __asm__("fn_01056574");\nextern "C" void fn_000f3500(void* heap, void* p, u32 size);\n'
def G(a,fs,**k): return go(a,[W+f for f in fs],out=S+'/h_%s.cpp'%a,**k)
TR=['union { u32 u; B* p; } x; x.p = this; B* t = (B*)x.u; t->vt = %s;','u32 q = (u32)this; B* t = (B*)q; t->vt = %s;','vt = %s;','union { u32 u; B* p; } x; x.u = (u32)this; x.p->vt = %s;']
def X(t,a,own,kind,m1kind):
    s='struct B { void** vt; char z[%d]; ~B() { %s } };\n'%(own,t%'g_01359548')
    if m1kind==0: s+='struct M1 : B { ~M1() { vt = g_0135b048; } };\n'
    elif m1kind==1: s+='struct M1 { B b; ~M1() { *(void***)this = g_0135b048; } };\n'
    else: s+='struct M1 : B { ~M1() { %s } };\n'%(t%'g_0135b048').replace('B*','M1*')
    s+='struct X1 : B { char y[%d]; B m0; ~X1() { vt = g_0135a9f0; } };\nstruct X2 : X1 { M1 m1; ~X2() { vt = g_0135a4f0; } };\n'%(3884-4-own)
    return s
for a,d in (('00c21cc8',''),('00c220b4','d')):
    fs=[X(t,a,32,0,m)+'extern "C" void @(X2* o) { o->~X2(); %s }\n'%('operator delete(o);' if d else '') for t in TR for m in range(3)]
    G(a,fs,D=16)
for a,d in (('00c21cfc',''),('00c22110','d')):
    fs=[]
    for t,m in itertools.product(TR,range(2)):
        s='struct B { void** vt; char z[32]; ~B() { %s } };\n'%(t%'g_01359548')
        s+=['struct X2 : B { char y[3848]; B m0, m1; ~X2() { vt = g_0135a4f0; } };\n','struct X1 : B { char y[3848]; B m0; ~X1() { } };\nstruct X2 : X1 { B m1; ~X2() { vt = g_0135a4f0; } };\n'][m]+'struct Y : X2 { ~Y() { vt = g_01359f48; } };\n'
        fs.append(s+'extern "C" void @(Y* o) { o->~Y(); %s }\n'%('operator delete(o);' if d else ''))
    G(a,fs,D=16)
fs=[]
for t in TR+['*(B*)(u32)this = *(B*)0; %.0s']:
    s='struct B { void** vt; u32 z; ~B() { %s } };\nstruct Y : B { ~Y() { vt = g_01357b88; } };\n'%(t%'g_01354f68')
    fs.append(s+'extern "C" void @(Y* o) { o->~Y(); fn_000f3500(0, o, 8); }\n')
    fs.append(s.replace('u32 z;','u32 z; void operator delete(void* p) { fn_000f3500(0, p, 8); }')+'extern "C" void @(Y* o) { delete o; }\n')
G('00c1b99c',fs,D=16)
F2=[]
q='extern "C" int fn_000a61bc(u32 a, u32 b, long n, u32 c, u32 d, u32 e, u32 f, u32 g, u32 h, int z);\nstruct A { u32 z0; int n; u32 z8, zc, m16, m20, m24, m28, m32, m36, m40, m44; };\n'
c='fn_000a61bc(a->m24, a->m28, a->n, a->m40, a->m32, a->m36, a->m44, a->m16, a->m20, 0)'
for ty in ('int','u32','bool','void*','long'):
    F2+=[q+'extern "C" %s @(A* a) { if (a->n == 0) return 0; %s; }\n'%(ty,c),q+'extern "C" %s @(A* a) { if (a->n != 0) { %s; } else return 0; }\n'%(ty,c),q+'extern "C" %s @(A* a) { int n = a->n; if (n == 0) return 0; %s; }\n'%(ty,c.replace('a->n','n'))]
G('00bddd34',F2,D=20)
