import os,itertools,sys
from swd import *
import bat,difflib
from multiprocessing.pool import ThreadPool
S=os.environ['S']
H='''#include "wkc2.h"
extern "C" void* fn_000f3574(u32 a, u32 size, u32 align);
extern "C" void fn_000f3500(u32 a, void* p, u32 size);
extern "C" void fn_00bc37f0(void* p)@T1;
extern "C" void fn_00bc3750(void* p)@T1;
extern "C" void fn_00bc3830(void* p);
inline void* operator new(__SIZE_TYPE__ n, u32 a, u32 al) { return fn_000f3574(a, n, al); }
inline void operator delete(void* p, u32 a, u32 al) { fn_000f3500(a, p, @SZ); }
struct Ref {
    void* p;
    Ref() { @RC }
    Ref(const Ref& o) : p(o.p) { if (p) fn_00bc37f0(p); }
    ~Ref() { if (p) { fn_00bc3750(p); p = 0; } }
    Ref& operator=(const Ref& o)
    {
        if (this != &o) {
            if (p) { fn_00bc3750(p); p = 0; }
            p = o.p;
            if (p) fn_00bc37f0(p);
        }
        return *this;
    }
};
struct Pair { u32 k; Ref r; Pair() @PI Pair(u32 a, const Ref& b) : k(a), r(b) { } @PA };
struct Block { u32 n; Pair e[2]; Block() @BI };
'''
F=['''extern "C" Block* @(const Ref* a, const Ref* b, u32 ka, u32 kb)
{
    Pair x(ka, *a);
    Pair y(kb, *b);
    Block* z = new (0u, 16u) Block;
    z->e[0] = x;
    z->e[1] = y;
    return z;
}
''','''struct Two { Pair e[2]; };
extern "C" Block* @(const Ref* a, const Ref* b, u32 ka, u32 kb)
{
    Pair x(ka, *a), y(kb, *b);
    Block* z = new (0u, 16u) Block;
    z->n = 0;
    z->e[0] = x;
    z->e[1] = y;
    return z;
}
''']
AX={'@T1':['',' throw()'],'@SZ':['20'],'@RC':['p = 0; fn_00bc3830(&p);','fn_00bc3830(&p);'],'@PI':[': k(0) { }','{ k = 0; }'],'@PA':['','Pair& operator=(const Pair& o) { k = o.k; r = o.r; return *this; }'],'@BI':[': n(0) { }','{ n = 0; }']}
if __name__=='__main__':
    a='00c18dd4'; T=bat.target(a); K=list(AX); C=[(f,)+c for f in range(2) for c in itertools.product(*AX.values())]
    def f(t):
        n,c=t; s=H+F[c[0]]
        for k,v in zip(K,c[1:]): s=s.replace(k,v)
        r=compf('fn_'+a,n,s.replace('@','fn_'+a),['-O2']); return (bat.sc(T,r[1]),len(r[1]),c,s) if r!='x' else (9999,0,c,s)
    R=sorted(ThreadPool(2).map(f,list(enumerate(C)))); print(len(T),[x[:3] for x in R[:5]],[e[-300:] for e in ERR[:1]])
    open(S+'/sf1.cpp','w').write(R[0][3].replace('@','fn_'+a)); r=compf('fn_'+a,1,R[0][3].replace('@','fn_'+a),['-O2'])[1]
    for l in list(difflib.unified_diff(T,r,lineterm='',n=1))[:120]: print('  ',l)
