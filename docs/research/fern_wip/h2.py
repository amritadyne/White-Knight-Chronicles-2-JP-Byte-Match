from tr import *
import os,itertools
S=os.environ['S']; W='#include "wkc2.h"\n'
def G(a,fs,**k): return go(a,[W+f for f in fs],out=S+'/h_%s.cpp'%a,**k)
V='struct V { float x, y, z; }; struct A { float z[4]; float a, b, c; V v() const { V r; r.x = a; r.y = b; r.z = c; return r; } };\n'
G('00c1d3d4',[V+'extern "C" void @(V* o, const A* a) { o->x = a->a; o->y = a->b; o->z = a->c; }\n',V+'extern "C" void @(V* o, const A* a) { *o = a->v(); }\n','struct V { float x, y, z; V(float a, float b, float c) : x(a), y(b), z(c) {} V& operator=(const V& o) { x = o.x; y = o.y; z = o.z; return *this; } };\nextern "C" void @(V* o, const float* a) { *o = V(a[4], a[5], a[6]); }\n',V+'extern "C" void @(V* o, const float* s) { float a = s[4], b = s[5], c = s[6]; o->x = a; o->y = b; o->z = c; }\n',V+'extern "C" void @(V* o, const float* s) { *o = *(const V*)(s + 4); }\n'],D=20)
fs=[]
for r,q,f in itertools.product(('int','long','u32','void*'),('int n','long n','void* n'),('if (a->n == 0) return 0; return @C','if (a->n != 0) return @C return 0;','return a->n == 0 ? 0 : @C','return a->n ? @C2 : 0;')):
    c='fn_000a61bc(a->m24, a->m28, a->n, a->m40, a->m32, a->m36, a->m44, a->m16, a->m20, 0)'
    if q=='void* n': c=c.replace('a->n','(void*)a->n')
    fs.append('extern "C" %s fn_000a61bc(u32 a, u32 b, %s, u32 c, u32 d, u32 e, u32 f, u32 g, u32 h, int z);\nstruct A { u32 z0; int n; u32 z8, zc, m16, m20, m24, m28, m32, m36, m40, m44; };\nextern "C" %s @(A* a) { %s }\n'%(r,q,r,f.replace('@C2',c).replace('@C',c+';')))
G('00bddd34',fs,D=30)
fs=[]
for a7,a9,s1,r in itertools.product(('u16','u32','int'),('u16','u32','int'),('u16','u32'),('int','void')):
    fs.append('extern "C" %s fn_01056584(u32 a, void* p, u32 n, u32 r6, u16 r7, u32 r8, u16 r9, u32 r10, u32 s0, u16 s1, int s2);\nextern "C" %s @(void* a, char* p, u32 n, u32 r6, %s r7, u32 r8, %s r9, u32 r10, u32 s0, %s s1) { %sfn_01056584(*(u32*)((char*)a + 11980), p + 2, n - 2, r6, r7, r8, r9, r10, s0, s1, 1); }\n'%(r,r,a7,a9,s1,'return ' if r=='int' else ''))
G('00bd4118',fs,D=30)
# vtable chains
B='struct B { virtual void k(); virtual ~B() { } %s };\n'
DE={'':'extern "C" void @(X2* o) { o->X2::~X2(); }\n','d':'void operator delete(void* p) throw() __asm__("fn_01056574");\nextern "C" void @(X2* o) { o->X2::~X2(); operator delete(o); }\n'}
def ch(d):
    fs=[]
    for own,m1 in itertools.product(('u32 a[8];','char a[32];'),('struct M1 : B { u32 c; virtual ~M1() { } };\n','struct M1 : B { virtual ~M1() { } };\n','struct M0 : B { };\nstruct M1 : M0 { virtual ~M1() { } };\n')):
      for x in ('struct X1 : B { u32 b[(3884 - @Z) / 4]; B m0; virtual ~X1() { } };\nstruct X2 : X1 { M1 m1; virtual ~X2() { } };\n','struct M9 : B { u32 e[8]; };\nstruct X1 : M9 { u32 b[(3884 - 36) / 4]; M9 m0; virtual ~X1() { } };\nstruct X2 : X1 { M1 m1; virtual ~X2() { } };\n'):
        for bb in ('',own):
            z='36' if bb else '4'
            xx=x.replace('@Z',z)
            if 'M9' in x and bb: continue
            if 'M9' not in x and not bb: continue
            fs.append(B%bb+m1+xx+DE[d])
    return fs
G('00c21cc8',ch(''),D=30); G('00c220b4',ch('d'),D=30)
