import os,sys,random,time,re,itertools
from swd import *
import bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; a='00c18dd4'; T=bat.target(a); rnd=random.Random(int(sys.argv[1]))
TP='''#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" { void fn_00bc3750(void* p)<t1>; void fn_00bc37f0(void* p)<t2>; void fn_00bc3830(void* p); void fn_000f3500(void* heap, void* p, u32 size); void* fn_000f3574(void* heap, u32 size, u32 align); }
struct Arr {
    void* p;
    Arr() { fn_00bc3830(this); }
    Arr(const Arr& o) : p(o.p) { if (p) fn_00bc37f0(p); }
    ~Arr() { u32 q = (u32)this; Arr* a = (Arr*)q; if (a->p) { fn_00bc3750(a->p); a->p = 0; } }
    void addref() const { if (p) fn_00bc37f0(p); }
    <clr>
    Arr& operator=(const Arr& o) { <as> }
};
struct RefItem { <kt> k; Arr a; RefItem() <ri> RefItem(<kt> k_, const Arr& a_) : k(k_), a(a_) {} <ia> };
struct RH { <hd> };
struct RB : RH {
    <mem>
    RB() <c0>
    RB(<ar>) <c1>
    RefItem& at(int k) { return <e>[k]; }
    void set(int k, const RefItem& s) { at(k) = s; }
    void put(int k, const RefItem& s) { at(k).k = s.k; at(k).a = s.a; }
    void init(<ar>) { <b> }
    void* operator new(__SIZE_TYPE__ s) { return fn_000f3574(0, 20, 16); }
    void operator delete(void* p) { fn_000f3500(0, p, 20); }
};
<mk>
extern "C" RB* @(const Arr* a, const Arr* b, int ka, int kb) { <ret> }
'''
ASG=['if (this != &o) { clear(); p = o.p; if (p) fn_00bc37f0(p); } return *this;','if (&o != this) { clear(); p = o.p; addref(); } return *this;','if (this != &o) { if (p) fn_00bc3750(p), p = 0; p = o.p; if (p) fn_00bc37f0(p); } return *this;','if (this != &o) { void* q = 0; if (p) { fn_00bc3750(p); p = q; } p = o.p; if (p) fn_00bc37f0(p); } return *this;','if (this == &o) return *this; clear(); p = o.p; addref(); return *this;','set(o); return *this; } void set(const Arr& o) { if (this != &o) { clear(); p = o.p; addref(); }']
B=['at(0) = s; n = 0; at(1) = t;','n = 0; at(0) = s; at(1) = t;','n = 0; set(0, s); set(1, t);','n = 0; put(0, s); put(1, t);','at(0).k = s.k; n = 0; at(0).a = s.a; at(1) = t;','n = 0; at(0).k = s.k; at(0).a = s.a; at(1).k = t.k; at(1).a = t.a;','n = 0; set(0, s); put(1, t);','n = 0; RefItem* q = &at(0); q[0] = s; q[1] = t;','n = 0; RefItem* q = &at(0); *q = s; ++q; *q = t;','int z = 0; n = z; at(0) = s; at(1) = t;']
AX={'t1':['',' throw()'],'t2':['',' throw()'],'clr':['void clear() { if (p) { fn_00bc3750(p); p = 0; } }','void clear() { if (p) fn_00bc3750(p); p = 0; }','void clear() { rel(&p); } static void rel(void** q) { if (*q) { fn_00bc3750(*q); *q = 0; } }','void clear() { if (!p) return; fn_00bc3750(p); p = 0; }','void clear() { if (p) { fn_00bc3750(p); zero(); } } void zero() { p = 0; }'],
'as':ASG,'kt':['int','u32'],'ri':[': k(0) {}','{ k = 0; }',': k(0), a() {}'],'ia':['','~RefItem() {}','RefItem& operator=(const RefItem& o) { k = o.k; a = o.a; return *this; }','RefItem(const RefItem& o) : k(o.k), a(o.a) {}'],
'hd':['int n;','int n; RH() : n(0) {}','u32 n; RH() { n = 0; }','int n; RH(int z = 0) : n(z) {}'],
'mem,e':[('RefItem e[2];','e'),('struct It { RefItem e[2]; } i;','i.e'),('struct It { RefItem e[2]; It() {} } i;','i.e'),('struct It { RefItem e[2]; RefItem* p() { return e; } } i;','i.p()')],
'c0':['{ }','{ n = 0; }'],'c1':['{ init(s, t); }','{ <b> }','{ n = 0; init(s, t); }'],'b':B,'ar':['const RefItem& s, const RefItem& t','RefItem s, RefItem t'],
'mk':['','static inline RB* mk(<ar>) { RB* z = new RB; z->init(s, t); return z; }','static inline RB* mk(<ar>) { return new RB(s, t); }','static inline RB* mk(const Arr* a, const Arr* b, int ka, int kb) { return new RB(RefItem(ka, *a), RefItem(kb, *b)); }'],
'ret':['return new RB(RefItem(ka, *a), RefItem(kb, *b));','return mk(RefItem(ka, *a), RefItem(kb, *b));','return mk(a, b, ka, kb);','RB* z = new RB(RefItem(ka, *a), RefItem(kb, *b)); return z;']}
def gen(g):
    s=TP
    for _ in range(3):
        for k,i in g.items():
            v=AX[k][i]
            if ',' in k:
                for kk,vv in zip(k.split(','),v): s=s.replace('<%s>'%kk,vv)
            else: s=s.replace('<%s>'%k,v)
    return s.replace('@','fn_'+a)
def ev(t):
    n,g=t; z=gen(g); r=compf('fn_'+a,n,z,['-O2']); return (bat.sc(T,r[1])+2*abs(len(r[1])-len(T)) if r!='x' else 9999),g,z
if __name__=='__main__':
    cur={k:0 for k in AX}; cur['b']=1; t0=time.time(); P=ThreadPool(int(sys.argv[3])); bs=ev((0,cur))[0]; best=bs; print(bs,ERR[:1],flush=True); seen=set()
    while time.time()-t0<float(sys.argv[2]) and best:
        C=[]
        while len(C)<12:
            g=dict(cur)
            for _ in range(rnd.choice((1,2,2,3,4,5))): k=rnd.choice(list(AX)); g[k]=rnd.randrange(len(AX[k]))
            q=tuple(g.values())
            if q in seen and rnd.random()<.98: continue
            seen.add(q); C.append(g)
        for sc,g,z in P.map(ev,list(enumerate(C))):
            if sc<=bs+(2 if rnd.random()<0.02 else 0): bs=sc;cur=g
            if sc<best: best=sc; open(S+'/sf6.cpp','w').write(z); print(sc,g,flush=True)
    print('end',best,len(seen))
