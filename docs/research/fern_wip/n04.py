from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
CT={'d':'struct Rk : Ref<1> { Rk(RefBlock<1>* q) { p = q; if (p) { AD } } };','e':'struct Rb : Ref<1> { Rb(RefBlock<1>* q) { p = q; if (p) { AD } } };\nstruct Rk : Rb { Rk(RefBlock<1>* q) : Rb(q) { } };','f':'struct Rb { RefBlock<1>* p; Rb(RefBlock<1>* q) { p = q; if (p) { AD } } void fr() { if (p) { if (p->release() == 0) delete p; p = 0; } } ~Rb() { fr(); } };\nstruct Rk : Rb { Rk(RefBlock<1>* q) : Rb(q) { } };','g':'struct Rk { RefBlock<1>* p; void set(RefBlock<1>* q) { p = q; if (p) { AD } } Rk(RefBlock<1>* q) { set(q); } void fr() { if (p) { if (p->release() == 0) delete p; p = 0; } } ~Rk() { fr(); } };','h':'struct Rk { RefBlock<1>* p; void inc() { if (p) { AD } } Rk(RefBlock<1>* q) : p(q) { inc(); } ~Rk() { if (p) { if (p->release() == 0) delete p; p = 0; } } };','i':'struct Rk { RefBlock<1>* p; Rk(RefBlock<1>* q) : p(q) { if (q) { AQ } } ~Rk() { if (p) { if (p->release() == 0) delete p; p = 0; } } };'}
for c,ad,u,ty in itertools.product(CT,('vai* n = (vai*)&p->n; ++*n; *n;','p->addref();'),range(7),('RefBlock<1>*','void*')):
    x='#include "wkc2_ref.h"\ntypedef volatile int __attribute__((may_alias)) vai;\nstruct RefI2 { int k; char** a; };\n'+CT[c].replace('AD',ad).replace('AQ',ad.replace('p->','q->'))
    x+='\nstatic inline char* dab(RefBlock<1>* b) { RefI2* i = (RefI2*)b->e; return *i->a + i->k; }\nstatic inline char* dak(const Rk& r) { return dab(r.p); }\nextern "C" { RefBlock<1>* fn_00be24e8(void*, u32); void fn_00bc4b40(void*, const void*, u32); void fn_010566f4(void*, u32, int, const void*, int); extern const char g_011c44c8[]; }\n'
    z='char* q = QQ; fn_00bc4b40(q, s, (n + 15) & ~15); fn_010566f4(q, n, 16, g_011c44c8, 96); return r;'
    b=['RefBlock<1>* b = fn_00be24e8(h, n); Rk r(b); '+z.replace('QQ','dab(b)'),'RefBlock<1>* b; Rk r(b = fn_00be24e8(h, n)); '+z.replace('QQ','dab(b)'),'RefBlock<1>* b = fn_00be24e8(h, n); Rk r(b); '+z.replace('QQ','dak(r)'),'Rk r(fn_00be24e8(h, n)); '+z.replace('QQ','dak(r)'),'Rk r = fn_00be24e8(h, n); '+z.replace('QQ','dab(r.p)'),'RefBlock<1>* b = fn_00be24e8(h, n); Rk r = b; '+z.replace('QQ','dab(b)'),'RefBlock<1>* b = fn_00be24e8(h, n); RefI2* i = (RefI2*)b->e; Rk r(b); '+z.replace('QQ','*i->a + i->k')][u]
    x+='extern "C" Rk @(void* h, const void* s, u32 n) { %s }\n'%b
    if ty=='void*': continue
    fs.append(x.replace('RefI2','RefI2_00be2538').replace('Rk','Rk_00be2538').replace('Rb ','Rb_00be2538 ').replace('Rb(','Rb_00be2538('))

T=bat.target('00be2538')
import collections
D=collections.OrderedDict()
for k,f in enumerate(fs):
    q=compf('fn_00be2538',k,W+f.replace('@','fn_00be2538'),['-O2'])
    if q=='x': continue
    D.setdefault(tuple(q[1]),(bat.sc(T,q[1]),k,len(q[1])))
for v in sorted(D.values())[:20]: print(v)
import sys
for z in sys.argv[1:]: open(S+'/h_00be2538.cpp','w').write(W+fs[int(z)].replace('@','fn_00be2538'))
