import h4; from h4 import *
import fam, itertools
F.clear()
V=[]
for o in itertools.permutations(('d = q;','n = o.n;','cap = o.cap;')):
  for e in ('else clr();',):
    b='if (o.cap) { '+IN%' '.join(o)+' } else clr();'; b2='if (o.cap == 0) { clr(); } else { '+IN%' '.join(o)+' }'
    for z,bb in (('a',b),('b',b2)):
      for k in ('int a; float b, c, d;',):
        F.setdefault('00c60398',[]).append((z+''.join(x[0] for x in o),W+PL2+OPD.replace('n = 0; d = 0; cap = 0;','d = 0; cap = 0; n = 0;',1)+OE%bb+'struct K { %s };\ntemplate struct Ar<K>;\n// as ._ZN2ArI1KEaSERKS1_ 00c60398\n'%k))
NW='void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); }'
for x,c in (('00b63f0c','fn_00b65624'),('00b63fa8',None)):
    c=c or 'fn_00b658a4'
    H='extern "C" void %s(void*, Rx*);\nstruct T { int z[9]; %s T(Rx* p) { %s(this, p); } };\n'%(c,NW,c)
    ad(x,'._Z1fPvRK2Op',H+'T* f(void*, const Op& o) { T* t = 0; if (o.p) t = new T(o.p); return t; }',H+'T* f(void*, const Op& o) { return o.p ? new T(o.p) : 0; }',H+'T* f(void*, const Op& o) { if (o.p) return new T(o.p); return 0; }')
C1='extern "C" { void fn_00b84d8c(void*, void**); void fn_00b78d88(void*, void*); void fn_00b7b0e8(void*, u8, void*); void fn_00b8313c(void*); }\nstruct Rx { int z[4]; void* q; };\nstruct G { int z[23]; char* w; };\n'
ad('00b58fe0','._Z1fP1TRK2Op',C1+'struct T { int z; G* g; int y[6]; Op h; };\nvoid f(T* t, const Op& o) { G* g = t->g; void* l = 0; if (o.p) fn_00b84d8c(o.p->q, &l); fn_00b78d88(g, l); fn_00b8313c(g->w + 104); t->h = o; }')
ad('00b58788','._Z1fP1TiRK2Op',C1+'struct T { int z; G* g; int y[2]; Op h[4]; };\nvoid f(T* t, int k, const Op& o) { G* g = t->g; void* l = 0; if (o.p) fn_00b84d8c(o.p->q, &l); fn_00b7b0e8(g, k, l); fn_00b8313c(g->w + 104); t->h[k] = o; }')
A2='''extern "C" { void fn_00aecf9c(void*, void*); void fn_00aef75c(void*); void fn_00aef484(void*); void fn_00aec3b8(void*, void*); }
struct A { char z[52]; %s A() { CT(this); } };
struct T : stub_C { int z; Ar<Op> a; bool b; T() : b(false) {} virtual ~T(); };
T* f(void*, void* x) { A* a = new A; fn_00aec3b8(a, x); T* t = new T; fn_00aecf9c(t, a); return t; }'''%NW
for x,c in (('00aefa9c','fn_00aef75c'),('00aefb8c','fn_00aef75c')): ad(x,'._Z1fPvS_',A2.replace('CT',c),A2.replace('CT','fn_00aef484'),A2.replace('CT',c).replace('f(void*, void* x)','f(void* x)').replace('._Z1fPvS_','._Z1fPv'))
for x in ('00aefa9c','00aefb8c'): F[x][2]=('2',F[x][2][1].replace('_Z1fPvS_','_Z1fPv'))
N='struct T : stub_C { int z; Ar<Op> a; bool b; T()%s virtual ~T(); };\n'
for i,(c,b) in enumerate(((' : b(false) {}','T* t = new T; fn_00aecf9c(t, x); return t;'),)):
  for j,(ps,sy) in enumerate((('void* x','Pv'),('void*, void* x','PvS_'),('Rx* x','P2Rx'),('void* const&, void* x','RKPvS_'))):
    for k,ret in enumerate(('T*','void*','Rx*')):
      F.setdefault('00aee430',[]).append(('%d%d%d'%(i,j,k),W+PF+'extern "C" void fn_00aecf9c(void*, void*);\n'+N%c+ret+' f('+ps+') { '+b.replace('return t;','return (%s)t;'%ret)+' }\n// as ._Z1f'+sy+' 00aee430\n'))
B2='''struct M : stub_C { int zz; char* p; u32 n; M(u32 m) : n((m + 31) & ~31u) { p = (char*)fn_00b2e4dc(n & ~15u, 16); } virtual ~M(); };
struct T : stub_C { int zz; M m; int y, a, b, c, d; T(u32 m, int k) : m(m), y(k), a(0), b(0), c(0), d(0) {} virtual ~T(); };
'''
B2=B2.replace('T(u32 m, int k) : m(m), y(k), a(0), b(0), c(0), d(0) {}','T(u32 m, int k);')
for x in ('00b6c434','00b6c528'):
  for i,mm in enumerate(('n((m + 31) & ~31u) { p = (char*)fn_00b2e4dc(n & ~15u, 16); }','p((char*)fn_00b2e4dc(((m + 31) & ~31u) / 16 * 16, 16)), n((m + 31) & ~31u) {}','p(0) { u32 k = (m + 31) & ~31u; p = (char*)fn_00b2e4dc(k & ~15u, 16); n = k; }')):
    F.setdefault(x,[]).append((str(i),W+PF+B2.replace('n((m + 31) & ~31u) { p = (char*)fn_00b2e4dc(n & ~15u, 16); }',mm)+'T::T(u32 q, int k) : m(q), y(k), a(0), b(0), c(0), d(0) {}\n// as ._ZN1TC1Eji '+x+'\n'))
if __name__=='__main__': main()
