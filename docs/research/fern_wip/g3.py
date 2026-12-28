from tr import *
import itertools,os
S=os.environ['S']; W='#include "wkc2.h"\n'
fs=[]
for vs,rs,cl,par,ns in itertools.product(('u32 a, b, c;','u32 a[3];','u32 a, b, c; V() {} V(const V& o) { a = o.a; b = o.b; c = o.c; }','u32 a; u32 b; u32 c; u32 g() const { return c; }'),
 ('if (*fd > 0) { fn_01057b68(*fd); *fd = 0; }','int n = *fd; if (n > 0) { fn_01057b68(n); *fd = 0; }','F* f = (F*)fd; f->close();','((F*)fd)->close();','((F*)(u32)fd)->close();','F& f = *(F*)fd; if (f.h > 0) { fn_01057b68(f.h); f.h = 0; }'),
 ('fn_0002b8ec(v, p, 0);','V w = { v.a, v.b, v.c }; fn_0002b8ec(w, p, 0);','V w; w.a = v.a; w.b = v.b; w.c = v.c; fn_0002b8ec(w, p, 0);','const V& r = v; fn_0002b8ec(r, p, 0);','fn_0002b8ec(V(v), p, 0);','V w; w.c = v.c; w.b = v.b; w.a = v.a; fn_0002b8ec(w, p, 0);'),('V v','V& v'),('int','u32')):
    if par=='V& v': continue
    fs.append(W+'extern "C" long fn_01057b68(long);\nstruct F { int h; void close() { if (h > 0) { fn_01057b68(h); h = 0; } } };\nstruct V { %s };\nextern "C" void fn_0002b8ec(V v, void* p, %s z);\nextern "C" void @(void* p, %s, int* fd) throw()\n{\n    %s\n    %s\n}\n'%(vs,ns,par,rs,cl))
go('00be792c',fs,D=30,out=S+'/g_00be792c.cpp')
# deleting / complete destructors with an array of 160-byte items
fs=[];gs=[]
C1='struct E { char p[160]; ~E() __asm__("fn_0018af00"); };\nstruct V { E* p; int n; int a, b; void clear() { %s p = 0; n = 0; a = 0; b = 0; } %s };\n'
for lp,dt,base,own in itertools.product(('if (p && n) { E* e = p; for (int i = n; i != 0; i--, e++) e->~E(); }','if (p && n) { E* e = p; int i = n; do { e->~E(); ++e; } while (--i != 0); }','if (p != 0) for (E* e = p, *z = 0; n != 0; --n) e->~E();','if (p) { E* e = p; for (int i = n; i != 0; --i) { e->~E(); ++e; } }'),
   ('~V() { clear(); }','~V() { clear(); p = 0; n = 0; a = 0; b = 0; }','void zero() { n = 0; p = 0; a = 0; b = 0; } ~V() { clear(); zero(); }','void zero() { p = 0; n = 0; a = 0; b = 0; } ~V() { clear(); zero(); }','void zero() { n = 0; a = 0; b = 0; p = 0; } ~V() { zero(); }'),
   ('struct Bs { virtual void k(); virtual ~Bs() { fn_00085244(this); } char q[36]; };\n','struct Bs { virtual void k(); char q[36]; };\nstruct Bz { ~Bz(); };\n'),('',)):
    s=W+'void operator delete(void* p) throw() __asm__("fn_01056574");\nextern "C" void fn_00085244(void*);\n'+C1%(lp,dt)+base+'struct Obj : Bs { V v; virtual ~Obj() { } };\n'
    gs.append(s+'extern "C" void @(Obj* o) { o->Obj::~Obj(); }\n'); fs.append(s+'extern "C" void @(Obj* o) { o->Obj::~Obj(); operator delete(o); }\n')
go('00beb4f0',gs,D=60,out=S+'/g_00beb4f0.cpp'); go('00beb3e4',fs,D=20,out=S+'/g_00beb3e4.cpp')
