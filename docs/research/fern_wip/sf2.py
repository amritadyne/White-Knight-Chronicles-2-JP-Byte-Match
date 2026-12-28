import os,itertools,sys
from swd import *
import bat,difflib
from multiprocessing.pool import ThreadPool
S=os.environ['S']
b0=open('src/game/sg_00bdf03c.cpp').read()
b0=b0[:b0.index('struct RefBase')]
BL='''template <int N> struct RefBlock {
    int n;
    RefItem e[N];
    RefBlock(const RefItem& s, const RefItem& t) : n(0) { @BODY }
    void set(int i, const RefItem& t) { e[i] = t; }
    void* operator new(__SIZE_TYPE__ s) { return fn_000f3574(0, 4 + 8 * N, 16); }
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
};
extern "C" RefBlock<2>* @(const Arr* a, const Arr* b, int ka, int kb) { @RET }
'''
AX={'@BODY':['n = 0; set(0, s); set(1, t);','set(0, s); set(1, t); n = 0;','n = 0; e[0] = s; e[1] = t;','e[0] = s; e[1] = t;'],
'@RET':['return new RefBlock<2>(make_item(ka, *a), make_item(kb, *b));','RefItem x(ka, *a); RefItem y(kb, *b); return new RefBlock<2>(x, y);','RefItem x(ka, *a), y(kb, *b); RefBlock<2>* z = new RefBlock<2>(x, y); return z;','return new RefBlock<2>(RefItem(ka, *a), RefItem(kb, *b));'],
'~RefItem() {} ':['~RefItem() {} ',''],'const RefItem& s, const RefItem& t':['const RefItem& s, const RefItem& t','RefItem s, RefItem t'],
'u32 q = (u32)this; Arr* a = (Arr*)q; if (a->p) { fn_00bc3750(a->p); a->p = 0; }':['u32 q = (u32)this; Arr* a = (Arr*)q; if (a->p) { fn_00bc3750(a->p); a->p = 0; }','clear();','if (p) { fn_00bc3750(p); p = 0; }']}
def main(a):
    T=bat.target(a); K=list(AX); C=list(itertools.product(*AX.values()))
    def f(t):
        n,c=t; s=b0+BL
        for k,v in zip(K,c): s=s.replace(k,v)
        r=compf('fn_'+a,n,s.replace('@','fn_'+a),['-O2']); return (bat.sc(T,r[1]),len(r[1]),c,s) if r!='x' else (9999,0,c,s)
    R=sorted(ThreadPool(2).map(f,list(enumerate(C)))); print(a,len(T),[x[:3] for x in R[:4]],[e[-300:] for e in ERR[:1]])
    open(S+'/sf2.cpp','w').write(R[0][3].replace('@','fn_'+a)); r=compf('fn_'+a,1,R[0][3].replace('@','fn_'+a),['-O2'])[1]
    for l in list(difflib.unified_diff(T,r,lineterm='',n=1))[:int(sys.argv[1])]: print('  ',l)
if __name__=='__main__':
    for a in sys.argv[2:]: main(a)
