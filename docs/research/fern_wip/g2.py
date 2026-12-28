from tr import *
import itertools,os
S=os.environ['S']; W='#include "wkc2.h"\n'
fs=[]
for vs,par,cl,th in itertools.product(('u32 a, b, c;','u32 a[3];','u32 a, b; void* c;','void* a; u32 b, c;','float* a; u32* b; void* c;','u64 a __attribute__((packed)); u32 b;','struct { u32 a, b; } x; u32 c;','u32 a, b, c; V(); V(const V& o) : a(o.a), b(o.b), c(o.c) { }','u32 a, b, c; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; return *this; }'),('V v','const V v'),('fn_0002b8ec(v, p, 0);','V w = v; fn_0002b8ec(w, p, 0);','V w; w = v; fn_0002b8ec(w, p, 0);','call(v, p);'),('','rs(fd);')):
    q=th or 'if (*fd > 0) { fn_01057b68(*fd); *fd = 0; }'
    fs.append(W+'extern "C" long fn_01057b68(long);\nstruct V { %s };\nextern "C" void fn_0002b8ec(V v, void* p, int z);\nstatic inline void call(V v, void* p) { fn_0002b8ec(v, p, 0); }\nstatic inline void rs(int* fd) { if (*fd > 0) { fn_01057b68(*fd); *fd = 0; } }\nextern "C" void @(void* p, %s, int* fd) throw()\n{\n    %s\n    %s\n}\n'%(vs,par,q,cl))
go('00be792c',fs,D=20,out=S+'/g_00be792c.cpp')
fs=[]
FN='extern "C" void fn_000f3500(void* heap, void* p, u32 size);\n'
for fl in (['-O2'],['-O3'],['-O2','-fno-exceptions'],['-Os']):
  fs=[]
  for base,ex,dl in itertools.product(('struct Ob { virtual void k(); virtual ~Ob() { } };\nstruct Obj : Ob { int a; virtual ~Obj() { }%s };\n','struct Ob { virtual void k(); int a; virtual ~Ob() { } };\nstruct Obj : Ob { %s };\n','struct Ob { virtual ~Ob() { } virtual void k(); };\nstruct Obj : Ob { int a;%s };\n','struct Obj { virtual void k(); int a; virtual ~Obj() { }%s };\n'),('o->Obj::~Obj(); Obj::operator delete(o);','o->Obj::~Obj(); fn_000f3500(0, o, sizeof(Obj));','o->Obj::~Obj(); fn_000f3500(0, o, 8); return o;'),(' void operator delete(void* p) { fn_000f3500(0, p, 8); }',' void operator delete(void* p, __SIZE_TYPE__ n) { fn_000f3500(0, p, n); }')):
    if 'delete(o)' in ex and '__SIZE' in dl: ex=ex.replace('delete(o)','delete(o, sizeof(Obj))')
    fs.append(W+FN+base%dl+'extern "C" %s @(Obj* o) { %s }\n'%('Obj*' if 'return' in ex else 'void',ex))
  print(fl); go('00bd74b8',fs,fl=fl,D=16 if fl==['-O2'] else 0,out=S+'/g_00bd74b8.cpp' if fl==['-O2'] else None)
