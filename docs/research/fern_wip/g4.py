from tr import *
import itertools,os
S=os.environ['S']; W='#include "wkc2.h"\n'
fs=[]
A={'a':'w.a = v.a;','b':'w.b = v.b;','c':'w.c = v.c;'}
for p,rs,ty,h in itertools.product(itertools.permutations('abc'),('if (*fd > 0) { fn_01057b68(*fd); *fd = 0; }','int n = *fd; if (n > 0) { fn_01057b68(n); *fd = 0; }'),('u32 a, b, c;','u32 a; int b; void* c;'),range(4)):
    c=' '.join(A[x] for x in p)
    cl=['V w; %s fn_0002b8ec(w, p, 0);'%c,'fn_0002b8ec(cp(v), p, 0);','V w = cp(v); fn_0002b8ec(w, p, 0);','call(v, p);'][h]
    fs.append(W+'extern "C" long fn_01057b68(long);\nstruct V { %s };\nextern "C" void fn_0002b8ec(V v, void* p, int z);\nstatic inline V cp(const V& v) { V w; %s return w; }\nstatic inline void call(const V& v, void* p) { V w; %s fn_0002b8ec(w, p, 0); }\nextern "C" void @(void* p, V v, int* fd) throw()\n{\n    %s\n    %s\n}\n'%(ty,c,c,rs,cl))
go('00be792c',fs,D=20,out=S+'/g_00be792c.cpp')
fs=[];gs=[]
O=['n = 0; p = 0; a = 0; b = 0;','p = 0; n = 0; a = 0; b = 0;','n = 0; a = 0; b = 0; p = 0;']
AD=[lambda o:'~VB() { u32 q = (u32)this; VB* t = (VB*)q; %s }'%o.replace('n =','t->n =').replace('p =','t->p =').replace('a =','t->a =').replace('b =','t->b ='),lambda o:'~VB() { %s }'%o]
for o1,o2,ad,lp,dt,k in itertools.product(O,O,AD,('if (p && n) { E* e = p; for (int i = n; i != 0; i--, e++) e->~E(); }','E* e = p; if (e && n) { for (int i = n; i != 0; --i) { e->~E(); ++e; } }'),(0,1),('u32','int')):
    s=W+'void operator delete(void* p) throw() __asm__("fn_01056574");\nextern "C" void fn_00085244(void*);\nstruct E { char p[160]; ~E() __asm__("fn_0018af00"); };\nstruct VB { E* p; %s n; u32 a, b; %s };\nstruct V : VB { void clear() { %s %s } ~V() { clear(); } };\n'%(k,ad(o2),lp.replace('int i',k+' i'),o1)
    s+=['struct Bs { virtual void k(); virtual ~Bs() { fn_00085244(this); } char q[36]; };\nstruct Obj : Bs { V v; virtual ~Obj() { } };\n','struct Bs { virtual void k(); virtual ~Bs() __asm__("fn_00085244"); char q[36]; };\nstruct Obj : Bs { V v; virtual ~Obj() { } };\n'][dt]
    gs.append(s+'extern "C" void @(Obj* o) { o->Obj::~Obj(); }\n'); fs.append(s+'extern "C" void @(Obj* o) { o->Obj::~Obj(); operator delete(o); }\n')
go('00beb4f0',gs,D=40,out=S+'/g_00beb4f0.cpp'); go('00beb3e4',fs,D=20,out=S+'/g_00beb3e4.cpp')
