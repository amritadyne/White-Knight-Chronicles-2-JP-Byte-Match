import sys,os;S=os.environ['S'];sys.argv=['x','1','1']
from vax import *
T=bat.target('00c393c0');base=open(S+'/pb3.cpp').read()
D='static void destroy1(T* p) { p->~T(); }'; assert D in base
DS=[D,'static void destroy1(T* p) { ((T*)(void*)p)->~T(); }','static void destroy1(T* p) { T& r = *p; r.~T(); }','static void dd(T& r) { r.~T(); } static void destroy1(T* p) { dd(*p); }','static void destroy1(void* p) { ((T*)p)->~T(); }','static void destroy1(T* p) { (void)p; T::T::tidy(p, true, 0); }','static void destroy1(T* p) { Tr<char>::tidy(p, true, 0); }','static void destroy1(T* const p) { p->~T(); }','static void destroy1(const T* p) { p->~T(); }']
NL=['for (; nx != a; ++nx) destroy1(nx); throw;','destroy(nx, a); throw;','throw;','for (; nx != a; ++nx) destroy1(&*nx); throw;']
CO=['static void construct(T* p, const T& v) { new (p) T(v); }','static void construct(T* p, const T& v) { void* q = p; new (q) T(v); }','static void construct(void* p, const T& v) { new (p) T(v); }','static void construct(T* p, const T& v) { new ((void*)&*p) T(v); }','static void construct(T* p, const T& v) { u32 q = (u32)p; new ((void*)q) T(v); }']
CT=['Bs(const Bs& s) { T::tidy(this, false, 0); assign(s, 0, (u32)-1); }','Bs(const Bs& s) : Bv<E>(s) { T::tidy(this, false, 0); assign(s, 0, (u32)-1); }','Bs(const Bs& s) { Bs* t = this; T::tidy(t, false, 0); t->assign(s, 0, (u32)-1); }','Bs(const Bs& s) { T::tidy(this, false, 0); T::assign(this, s, 0, (u32)-1); }']
assert CT[0] in base and CO[0] in base and NL[0] in base
i=base.index('static void ufilln('); 
R=[];L=list(itertools.product(range(len(DS)),range(len(NL)),range(len(CO)),range(len(CT)))); random.Random(1).shuffle(L); 
def f(t):
    k,(a,b,c,d)=t; s=base[:i]+base[i:].replace(NL[0],NL[b],1); s=s.replace(D,DS[a]).replace(CO[0],CO[c]).replace(CT[0],CT[d])
    r=compf('fn_00c393c0',k,s,['-O2']); return (bat.sc(T,r[1]),len(r[1]),(a,b,c,d),s) if r!='x' else (9998,0,(a,b,c,d),s)
R=ThreadPool(4).map(f,list(enumerate(L[:520]))); R.sort(key=lambda x:x[0]); print([x[:3] for x in R[:6]]); open(S+'/pb4.cpp','w').write(R[0][3]); print(ERR[:1])
from collections import defaultdict
for q in range(4):
    d=defaultdict(lambda:9999)
    for x in R: d[x[2][q]]=min(d[x[2][q]],x[0])
    print(q,dict(d))
