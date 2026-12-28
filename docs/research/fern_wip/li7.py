import os,bat,itertools,re
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00bd0c80')
H='''#include "wkc2.h"
struct list; struct item;
PT
struct item { LK prev; LK next; OW owner; };
struct list {
    u32 pad; LK first; LK last; u16 cnt, cap;
    void check() { for (item* i = G(first); i != 0; i = G(i->next)) ; }
    void grow() { cap = 1; while (cap < cnt) cap += cap; }
    bool after(AC c0, AX x0)
    {
        item* c = G(c0); item* x = G(x0);
        if (GO(c->owner) != this) return false;
        item* n = G(c->next); x->owner = (OV)this; x->prev = (LV)c; x->next = (LV)n;
        if (n != 0) n->prev = (LV)x;
        c->next = (LV)x;
        if (G(last) == c) last = (LV)x;
        cnt++;
        grow();
        check();
        return true;
    }
};
extern "C" int fn_00bd0c80(list* l, item* x)
{
    if (x == 0) return 0; if (GO(x->owner) == l) return 0;
    if (G(l->last) == 0) { x->owner = (OV)l; l->first = (LV)x; l->cnt = 1; l->cap = 1; }
    else l->after(LAST, x);
    l->last = (LV)x;
    l->check();
    return 1;
}
'''
PT={'pp':('static inline item* G(item* p) { return p; }','item*','item*'),
'u32':('static inline item* G(u32 p) { return (item*)p; }\nstatic inline item* G(item* p) { return p; }','u32','u32'),
'cls':('struct Lk { item* p; Lk() {} Lk(item* q) { p = q; } Lk& operator=(item* q) { p = q; return *this; } };\nstatic inline item* G(const Lk& p) { return p.p; }\nstatic inline item* G(item* p) { return p; }','Lk','item*'),
'un':('struct Lk { union { item* p; u32 u; }; Lk() {} Lk(item* q) { p = q; } Lk& operator=(item* q) { p = q; return *this; } };\nstatic inline item* G(const Lk& p) { return p.p; }\nstatic inline item* G(item* p) { return p; }','Lk','item*'),
'u32c':('struct Lk { u32 p; Lk() {} Lk(item* q) { p = (u32)q; } Lk& operator=(item* q) { p = (u32)q; return *this; } };\nstatic inline item* G(const Lk& p) { return (item*)p.p; }\nstatic inline item* G(item* p) { return p; }','Lk','item*')}
OW={'p':('list*','list*','static inline list* GO(list* p) { return p; }'),'u':('u32','u32','static inline list* GO(u32 p) { return (list*)p; }'),'v':('void*','void*','static inline void* GO(void* p) { return p; }')}
J=[]
for (k1,(p,lk,lv)),(k2,(ow,ov,go)),ac,ax in itertools.product(PT.items(),OW.items(),('item*','LK'),('item*','LK')):
    z=H.replace('LAST','l->last' if ac=='LK' else 'G(l->last)').replace('AC',ac).replace('AX x0','%s x0'%ax).replace('l->after(l->last, x)','l->after(l->last, (%s)x)'%ax).replace('l->after(G(l->last), x)','l->after(G(l->last), (%s)x)'%ax)
    z=z.replace('LK',lk).replace('LV',lv).replace('OW',ow).replace('OV',ov).replace('PT',p+'\n'+go)
    J.append(((k1,k2,ac,ax),z))
def f(t):
    n,(k,z)=t; b=(9999,k,0,0,z)
    for fi,fl in enumerate((['-O2','-fno-strict-aliasing'],['-O2'])):
        r=compf('fn_00bd0c80',n*2+fi,z,fl)
        if r!='x': b=min(b,(bat.sc(T,r[1]),k,fl,'mr r11,r3' in r[1],z))
    return b
R=sorted(ThreadPool(4).map(f,list(enumerate(J))),key=lambda x:x[0]); print([x[:4] for x in R[:6]],[x[:4] for x in R if x[3]][:5],sum(x[0]==9999 for x in R),ERR[:1]); open(S+'/li7.cpp','w').write(R[0][-1])
