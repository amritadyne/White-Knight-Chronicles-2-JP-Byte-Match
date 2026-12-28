from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
for d,l,t,ad,c in itertools.product(range(3),('u32','int'),range(4),('vai* n = (vai*)&p->n; ++*n; *n;','p->addref();'),range(3)):
    x='#include "wkc2_ref.h"\ntypedef volatile int __attribute__((may_alias)) vai;\nstruct RefI2_00be2538 { int k; char** a; };\nstruct Rk_00be2538 : %s { Rk_00be2538(RefBlock<1>* q) { p = q; if (p) { %s } } };\n'%('Ref<1>' if c==0 else 'Ref<1>',ad)
    if c==1: x=x.replace('struct Rk_00be2538 : Ref<1> {','struct Rn_00be2538 { RefBlock<1>* p; };\nstruct Rk_00be2538 { RefBlock<1>* p; ~Rk_00be2538() { if (p) { if (p->release() == 0) delete p; p = 0; } }')
    if c==2: x=x.replace('p = q; if (p)','p = q; if (q)')
    x+=['static inline char* dat(Rk_00be2538& r) { RefI2_00be2538* i = (RefI2_00be2538*)r.p->e; return *i->a + i->k; }\n','static inline char* dat(Rk_00be2538& r) { RefBlock<1>* b = r.p; RefI2_00be2538* i = (RefI2_00be2538*)b->e; char** a = i->a; int k = i->k; return *a + k; }\n','static inline char* dat(const Rk_00be2538& r) { return *((RefI2_00be2538*)r.p->e)->a + ((RefI2_00be2538*)r.p->e)->k; }\n'][d]
    x+='extern "C" { RefBlock<1>* fn_00be24e8(void*, %s); void fn_00bc4b40(void*, const void*, u32); void fn_010566f4(void*, %s, int, const void*, int); extern const char g_011c44c8[]; }\n'%(l,l)
    x+='extern "C" Rk_00be2538 @(void* h, const void* s, %s n) { Rk_00be2538 r(fn_00be24e8(h, n)); %s return r; }\n'%(l,['char* q = dat(r); fn_00bc4b40(q, s, (n + 15) & ~15); fn_010566f4(q, n, 16, g_011c44c8, 96);','fn_00bc4b40(dat(r), s, (n + 15) & ~15); fn_010566f4(dat(r), n, 16, g_011c44c8, 96);','void* q = dat(r); u32 m = (n + 15) & ~15; fn_00bc4b40(q, s, m); fn_010566f4(q, n, 16, g_011c44c8, 96);','u32 m = (n + 15) & ~15; char* q = dat(r); fn_00bc4b40(q, s, m); fn_010566f4(q, n, 16, g_011c44c8, 96);'][t])
    fs.append(x)
    y=x.replace('Rk_00be2538 r(fn_00be24e8(h, n));','RefBlock<1>* b = fn_00be24e8(h, n); Rk_00be2538 r(b);').replace('dat(r)','dab(b)').replace('extern "C" {','static inline char* dab(RefBlock<1>* b) { RefI2_00be2538* i = (RefI2_00be2538*)b->e; return *i->a + i->k; }\nextern "C" {',1); fs.append(y); fs.append(y.replace('return *i->a + i->k; }\nextern','char** a = i->a; int k = i->k; return *a + k; }\nextern'))
r=G('00be2538',[f for k,f in enumerate(fs) if k%3],D=60,th=2)
if r[0]==0: open(S+'/q3/sg_00be2538.cpp','w').write('// Copies a buffer into a new shared block and sorts it.\n'+r[3])
