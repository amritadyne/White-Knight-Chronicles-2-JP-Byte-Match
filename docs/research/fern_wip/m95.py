from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
for d,l,t,ad,c in itertools.product(range(3),('u32','int'),range(4),('vai* n = (vai*)&p->n; ++*n; *n;','p->addref();'),range(3)):
    x='#include "wkc2_ref.h"\ntypedef volatile int __attribute__((may_alias)) vai;\nstruct RefI2_00be0fa0 { int k; char** a; };\nstruct Rk_00be0fa0 : %s { Rk_00be0fa0(RefBlock<2>* q) { p = q; if (p) { %s } } };\n'%('Ref<2>' if c==0 else 'Ref<2>',ad)
    if c==1: x=x.replace('struct Rk_00be0fa0 : Ref<2> {','struct Rn_00be0fa0 { RefBlock<2>* p; };\nstruct Rk_00be0fa0 { RefBlock<2>* p; ~Rk_00be0fa0() { if (p) { if (p->release() == 0) delete p; p = 0; } }')
    if c==2: x=x.replace('p = q; if (p)','p = q; if (q)')
    x+=['static inline char* dat(Rk_00be0fa0& r) { RefI2_00be0fa0* i = (RefI2_00be0fa0*)r.p->e; return *i->a + i->k; }\n','static inline char* dat(Rk_00be0fa0& r) { RefBlock<2>* b = r.p; RefI2_00be0fa0* i = (RefI2_00be0fa0*)b->e; char** a = i->a; int k = i->k; return *a + k; }\n','static inline char* dat(const Rk_00be0fa0& r) { return *((RefI2_00be0fa0*)r.p->e)->a + ((RefI2_00be0fa0*)r.p->e)->k; }\n'][d]
    x+='extern "C" { RefBlock<2>* fn_00be0f50(void*, %s); void fn_00bc4b40(void*, const void*, u32); void fn_010566c4(void*, %s); }\n'%(l,l)
    x+='extern "C" Rk_00be0fa0 @(void* h, const void* s, %s n) { Rk_00be0fa0 r(fn_00be0f50(h, n)); %s return r; }\n'%(l,['char* q = dat(r); fn_00bc4b40(q, s, (n + 15) & ~15); fn_010566c4(q, n);','fn_00bc4b40(dat(r), s, (n + 15) & ~15); fn_010566c4(dat(r), n);','void* q = dat(r); u32 m = (n + 15) & ~15; fn_00bc4b40(q, s, m); fn_010566c4(q, n);','u32 m = (n + 15) & ~15; char* q = dat(r); fn_00bc4b40(q, s, m); fn_010566c4(q, n);'][t])
    fs.append(x)
r=G('00be0fa0',fs,D=60,th=2)
if r[0]==0: open(S+'/q3/sg_00be0fa0.cpp','w').write('// Copies a buffer into a new shared block.\n'+r[3])
