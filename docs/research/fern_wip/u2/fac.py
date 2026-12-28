import sys; K7=sys.argv[1:]; sys.argv=['x','1']
import itertools,os,re; from swd import *; from concurrent.futures import ThreadPoolExecutor
H='''#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" { void fn_00bc3750(void* p); void fn_00bc37f0(void* p); void fn_00bc3830(void* p); void fn_000f3500(void* heap, void* p, u32 size); void* fn_000f3574(void* heap, u32 size, u32 align); }
static inline void rel_(void** q) { if (*q) { fn_00bc3750(*q); *q = 0; } }
struct Arr {
    void* p;
    Arr() { fn_00bc3830(this); }
    Arr(const Arr& o) %(cc)s
    %(dt)s
    void clear() { if (p) { fn_00bc3750(p); p = 0; } }
    Arr& operator=(const Arr& o) %(op)s
};
struct RefItem { int k; Arr a; %(ic)s };
static inline RefItem make_item(int k, const Arr& a) { return RefItem(k, a); }
struct RefBase { ~RefBase() {} };
template <int N> struct RefBlock %(rb)s{
    int n;
    RefItem e[N];
    RefBlock%(bc)s
    void* operator new(__SIZE_TYPE__ s) { return fn_000f3574(0, 4 + 8 * N, 16); }
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
};
extern "C" RefBlock<%(N)d>* fn_%(a)s(const Arr* s, int k) { %(bd)s }
'''
AX=dict(op=['{ if (this != &o) { @ p = o.p; if (p) fn_00bc37f0(p); } return *this; }','{ if (this == &o) return *this; @ p = o.p; if (p) fn_00bc37f0(p); return *this; }','{ if (this != &o) { @ set(o.p); } return *this; } void set(void* q) { p = q; if (p) fn_00bc37f0(p); }','{ if (this != &o) { @ p = o.p; if (o.p) fn_00bc37f0(p); } return *this; }','{ if ((u32)this != (u32)&o) { @ p = o.p; if (p) fn_00bc37f0(p); } return *this; }','{ if (this != &o) { @ p = o.p; add(); } return *this; } void add() { if (p) fn_00bc37f0(p); }'],dt=['~Arr() { if (p) { fn_00bc3750(p); *(void* volatile*)&p = 0; } }','~Arr() { void** q = &p; if (*q) { fn_00bc3750(*q); *(void* volatile*)q = 0; } }','~Arr() { if (p) { fn_00bc3750(p); set0(&p); } } static void set0(void** q) { *q = 0; }','~Arr() { if (p) { fn_00bc3750(p); __builtin_memset(&p, 0, 4); } }','~Arr() { u32 q = (u32)this; Arr* a = (Arr*)q; if (a->p) { fn_00bc3750(a->p); a->p = 0; } }','~Arr() { if (p) { fn_00bc3750(p); *(int*)&p = 0; } }','~Arr() { if (p) { fn_00bc3750(p); p = 0; __asm__(""); } }','~Arr() { rel_(&p); }','~Arr() { clear(); }','~Arr() { if (p) { fn_00bc3750(p); p = 0; } }','~Arr() { clear1(); } void clear1() { clear(); }','~Arr() { rel(this); } static void rel(Arr* a) { if (a->p) { fn_00bc3750(a->p); a->p = 0; } }','~Arr() { void* volatile* q = &p; if (*q) { fn_00bc3750(*q); *q = 0; } }'],cc=[': p(o.p) { if (p) fn_00bc37f0(p); }','{ p = o.p; if (p) fn_00bc37f0(p); }'],cl=['clear();','if (p) { fn_00bc3750(p); p = 0; }'],
 ic=['RefItem() : k(0) {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {} ~RefItem() {}','RefItem() : k(0) {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {} RefItem(const RefItem& o) : k(o.k), a(o.a) {} ~RefItem() {} RefItem& operator=(const RefItem& o) { k = o.k; a = o.a; return *this; }','RefItem() : k(0) {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {}','RefItem() : k(0) {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {} RefItem& operator=(const RefItem& o) { k = o.k; a = o.a; return *this; }','RefItem() { k = 0; } RefItem(int k_, const Arr& a_) : a(a_) { k = k_; }','RefItem() : k(0) {} RefItem(int k_, const Arr& a_) : a(a_) { k = k_; }'],
 rb=['',': RefBase '],bc=['(const RefItem& t) : n(0) { n = 0; set(0, t); } void set(int i, const RefItem& t) { e[i] = t; }','(const RefItem& t) : n(0) { n = 0; RefItem* p = e; *p = t; }','(const RefItem& t) : n(0) { n = 0; e[0] = t; }','(const RefItem& t) { n = 0; e[0] = t; }','(const RefItem& t) : n(0) { e[0] = t; }','(RefItem t) : n(0) { n = 0; e[0] = t; }','(int k, const Arr& s) : n(0) { n = 0; RefItem t(k, s); e[0] = t; }','(int k, const Arr& s) : n(0) { n = 0; e[0] = RefItem(k, s); }'],
 bd=['return new RefBlock<%(N)d>(make_item(k, *s));','RefItem t = make_item(k, *s); return new RefBlock<%(N)d>(t);','Arr a(*s); return new RefBlock<%(N)d>(k, a);','RefItem t(k, *s); return new RefBlock<%(N)d>(t);','return new RefBlock<%(N)d>(RefItem(k, *s));','return new RefBlock<%(N)d>(k, *s);','RefItem t(k, *s); RefBlock<%(N)d>* p = new RefBlock<%(N)d>(t); return p;'])
def mk(a,N,k):
    d={n:v[i] for (n,v),i in zip(AX.items(),k)}; d['a']=a; d['N']=N; d['bd']=d['bd']%dict(N=N); d['op']=d['op'].replace('@',d['cl']); return H%d
def run(a,N,fl=('-O2',),J=None):
    T=bat.target(a); import random; J=J or list(itertools.product(*[range(len(v)) for v in AX.values()])); random.Random(1).shuffle(J); J=J[:900]
    def g(z):
        n,k=z; r=compf('fn_'+a,n,mk(a,N,k),list(fl)); return (9999,0,k,ERR[-1][-200:]) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k)
    with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate(J)))
    print(a,len(T),R[:3]); open(S+'/fac_%s.cpp'%a,'w').write(mk(a,N,R[0][2])); return R
if __name__=='__main__': run(K7[0],int(K7[1]))
