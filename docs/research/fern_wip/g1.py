from tr import *
import itertools,os
S=os.environ['S']; W='#include "wkc2.h"\n'
# clone/dtor
DL=W+'''extern "C" void fn_000f3500(void* heap, void* p, u32 size);
struct Obj { virtual ~Obj() __asm__("@"); int a; };
'''
F=['''struct Bb { virtual void f(); @X int a; void operator delete(void* p, __SIZE_TYPE__ n) { fn_000f3500(0, p, n); } };
''']
for vt in [0]:
    fs=[]
    fs.append(W+'extern "C" void fn_000f3500(void* heap, void* p, u32 size);\nstruct Obj { virtual void k(); virtual ~Obj() { } int a; void operator delete(void* p) { fn_000f3500(0, p, 8); } };\nextern "C" void @(Obj* o) { o->Obj::~Obj(); Obj::operator delete(o); }\n')
    fs.append(W+'extern "C" void fn_000f3500(void* heap, void* p, u32 size);\nextern void* g_vt[];\nstruct Obj { void** vt; int a; };\nextern "C" void @(Obj* o) { *(void***)o = g_vt; fn_000f3500(0, o, 8); }\n')
    fs.append(W+'extern "C" void fn_000f3500(void* heap, void* p, u32 size);\nextern void* g_vt[];\nstruct Obj { void** vt; int a; ~Obj() { vt = g_vt; } void operator delete(void* p) { fn_000f3500(0, p, 8); } };\nextern "C" void @(Obj* o) { delete o; }\n')
    go('00bd74b8',fs,D=30,out=S+'/g_00bd74b8.cpp')
b0=open('src/game/sg_00bdf03c.cpp').read(); b0=b0[:b0.index('struct RefBase')]
B='struct B2 { int n; RefItem e[2]; };\n'
fs=[b0+B+x for x in ('extern "C" void @(B2* b, const Arr* s, int k) { b->e[1] = RefItem(k, *s); }\n','extern "C" void @(B2* b, const Arr* s, int k) { b->e[1] = make_item(k, *s); }\n','static inline void set(B2* b, int i, const RefItem& t) { b->e[i] = t; }\nextern "C" void @(B2* b, const Arr* s, int k) { set(b, 1, make_item(k, *s)); }\n')]
fs+=[x.replace(' ~RefItem() {}','') for x in fs]
go('00bd7500',fs,D=30,out=S+'/g_00bd7500.cpp')
fs=[]
for th,q,ty in itertools.product((' throw()',''),('if (*fd > 0) { fn_01057b68(*fd); *fd = 0; }','int n = *fd; if (n > 0) { fn_01057b68(n); *fd = 0; }'),('long','int')):
    fs.append(W+'extern "C" long fn_01057b68(%s);\nstruct V { u32 a, b, c; };\nextern "C" void fn_0002b8ec(V v, void* p, int z);\nextern "C" void @(void* p, V v, int* fd)%s\n{\n    %s\n    fn_0002b8ec(v, p, 0);\n}\n'%(ty,th,q)); 
    fs.append(fs[-1].replace('void* p, V v, int* fd)%s\n'%th,'void* p, V v, int* fd)%s;\nvoid @(void* p, V v, int* fd)%s\n'%(th,th)))
go('00be792c',fs,D=40,out=S+'/g_00be792c.cpp')
