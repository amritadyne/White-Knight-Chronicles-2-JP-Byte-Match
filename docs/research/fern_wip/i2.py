import i1; from i1 import *
from o4l import ni
import fam, itertools
o=dict(F); F.clear()
for x in ('00aefa9c','00aefb8c'):
    F[x]=[]
    for l,s in o[x][:1]:
        for c in ('fn_00aef75c','fn_00aef484'):
            t=s.replace('void fn_00aecf9c(void*, void*);','').replace('void fn_00aef75c(void*); void fn_00aef484(void*);','').replace('fn_00aef75c(this)',c+'(this)')
            t=t.replace('extern "C" {  ',ni('void','fn_00aecf9c','void*, void*')+ni('void',c,'void*')+'extern "C" { ',1)
            F[x].append((c[-3:],t))
F['00aee430']=[(l,s.replace('extern "C" void fn_00aecf9c(void*, void*);\n',ni('void','fn_00aecf9c','void*, void*'))) for l,s in o['00aee430'][:4]]
for x,c in (('00b63f0c','fn_00b65624'),('00b63fa8','fn_00b658a4')):
    H='extern "C" void %s(void*, Rx*);\nstruct T { int z[9]; %s T(Rx* p) { %s(this, p); } };\n'%(c,NW,c)
    ad(x,'._Z1fPvRK2Op',H+'T* f(void*, const Op& o) { Rx* p = o.p; T* t = 0; if (p) t = new T(p); return t; }',H+'T* f(void*, const Op& o) { Rx* p = o.p; if (!p) return 0; return new T(p); }',H+'T* f(void*, const Op& o) { T* t = 0; Rx* p = o.p; if (!p) return t; t = new T(p); return t; }',H+'static inline T* mk(Rx* p) { T* t = 0; if (p) t = new T(p); return t; }\nT* f(void*, const Op& o) { return mk(o.p); }')
for x in ('00b58fe0','00b58788'):
    F[x]=[]
    s=o[x][0][1]; b='G* g = t->g; void* l = 0; if (o.p) fn_00b84d8c(o.p->q, &l);'
    for k,n in enumerate(('void* l = 0; G* g = t->g; if (o.p) fn_00b84d8c(o.p->q, &l);','void* l = 0; Rx* p = o.p; G* g = t->g; if (p) fn_00b84d8c(p->q, &l);','G* g = t->g; void* l = 0; Rx* p = o.p; if (p) fn_00b84d8c(p->q, &l);','G* g = t->g; void* l; gt(o, &l);','G* g = t->g; void* l = gu(o);','G& g = *t->g; void* l = 0; if (o.p) fn_00b84d8c(o.p->q, &l);','G* g = t->g; void* l = gv(o.p);')):
        u=s.replace(b,n).replace('struct T {','static inline void gt(const Op& o, void** l) { *l = 0; if (o.p) fn_00b84d8c(o.p->q, l); }\nstatic inline void* gu(const Op& o) { void* l = 0; if (o.p) fn_00b84d8c(o.p->q, &l); return l; }\nstatic inline void* gv(Rx* p) { void* l = 0; if (p) fn_00b84d8c(p->q, &l); return l; }\nstruct T {')
        if 'G& g' in n: u=u.replace('(g, ','(&g, ').replace('g->w','g.w')
        F[x].append((str(k),u))
        if '0b58788' in x: F[x].append((str(k)+'r',u.replace('t->h[k] = o;','Op& h = t->h[k]; h = o;')))
        F[x].append((str(k)+'n',u.replace('(void*, void**);','(void*, void**) throw();')))
for x in ('00b6c434','00b6c528'):
  F[x]=[]
  for i,mm in enumerate(('n(m) { p = (char*)fn_00b2e4dc(m & ~15u, 16); }','p((char*)fn_00b2e4dc(m & ~15u, 16)), n(m) {}','p((char*)fn_00b2e4dc(m / 16 * 16, 16)), n(m) {}','p(al(m / 16)), n(m) {} static char* al(u32 k) { return (char*)fn_00b2e4dc(k * 16, 16); }')):
   for w in (31,15):
    F[x].append((str(i)+str(w),W+PF+B2.replace('n((m + 31) & ~31u) { p = (char*)fn_00b2e4dc(n & ~15u, 16); }',mm)+'T::T(u32 q, int k) : m((q + %d) & ~%du), y(k), a(0), b(0), c(0), d(0) {}\n// as ._ZN1TC1Eji '%(w,15 if w==31 else w)+x+'\n'))
if __name__=='__main__': main()
