import h4; from h4 import *
import fam
F.clear()
AT='''struct K { %s };
template struct Ar<K>;'''
for i,k in enumerate(('int a; float b, c, d;','int a; float b[3];','int a; float b, c, d; K(const K& o) : a(o.a), b(o.b), c(o.c), d(o.d) {} ~K() {}')): F.setdefault('00c60398',[]).append((str(i),W+PL2+OPD+OE%i0[2]+AT%k+'\n// as ._ZN2ArI1KEaSERKS1_ 00c60398\n'))
ad('00c785b4','._Z1fP2ArI1EERKS0_','struct E { Op a, b; u16 c, d; };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }','struct E { Op a, b; u16 c, d; E(const E& o) : a(o.a), b(o.b), c(o.c), d(o.d) {} };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }',p=PL2+OPD)
from f5 import VB,DT
for x in ('00c6ffa0','00c701d4'):
  for v in VB:
    b=VB[v]
    fs=[('p = dup(a, s);','p = dup(a, o.p);'),('p = dup(s, n);','p = dup(o.p, n);'),('p(dup(s))','p(dup(o.p))'),('p(dup(*this, s))','p(dup(*this, o.p))'),('p(dup(s, &a))','p(dup(o.p, &a))'),('p = dup(*this, s)','p = dup(*this, o.p)'),('p = dup(s);','p = dup(o.p);')]
    c=b
    for a,z in fs: c=c.replace(a,z)
    if c==b: continue
    b=c.replace('Bf(const char* s)','Bf(const Bf& o)')
    i=PF.index('struct Bf {')
    F.setdefault(x,[]).append((v,W+PL2+OPD[:OPD.index('struct Bf {')]+b+'void f(Ar<Bf>* t, const Bf& e) { t->push(e); }\n// as ._Z1fP2ArI2BfERKS0_ '+x+'\n'))
F0=list(F)
RS='void rsz(u32 m, const T& x) { if (cap <= m) rsv(m); u32 k = n; if (m < k) { n = m; } else if (m > k) { for (int i = 0; i < (int)(m - k); i++) push(x); } } '
RS2='void rsz(u32 m, const T& x) { rsv(m); u32 k = n; if (m < k) n = m; else if (m > k) for (u32 i = 0; i < m - k; i++) push(x); } '
for x in ('00aee218','00aee730'):
  for i,r in enumerate((RS,RS2,RS2.replace('u32 i','int i').replace('i < m','i != m'))):
    for j,b in enumerate(('struct E { int a; T* b; T* c; T* d; E(T* t) : a(0), b(t), c(t), d(t) {} };\nstruct T { Ar<E> a; int one; T(u32 m) : one(1) { a.rsz(m, E(this)); } };','struct E { int a; T* b; T* c; T* d; E(T* t) : a(0), b(t), c(t), d(t) {} };\nstruct T { Ar<E> a; int one; T(u32 m) : one(1) { E e(this); a.rsz(m, e); } };')):
      F.setdefault(x,[]).append(('%d%d'%(i,j),W+PL2+OPD.replace('void clr() {',r+'void clr() {',1)+'struct T;\n'+b.replace(' : one(1) { ',';').replace(';E e(this);',';').replace(';a.rsz(m, E(this)); }',';').replace('a.rsz(m, e); }','')+'\nT::T(u32 m) : one(1) { '+b[b.index('one(1) { ')+9:].replace(' };','')+'\n// as ._ZN1TC1Ej '+x+'\n'))
H='''struct T;
struct H { virtual ~H(); T* t; H(T* q) : t(q) {} };
struct L1 : stub_C { int zz; H* h; Ar<Op> a, b; L1() : h(0) {} virtual ~L1() {} };
struct T : L1 { Op c, d; bool e; T(); virtual ~T(); };
'''
for x in ('00aef484','00aef75c'): ad(x,'._ZN1TC1Ev',H+'T::T() : e(1) { h = new H(this); }',H+'T::T() { e = 1; h = new H(this); }',H.replace('Op c, d; bool e;','Op c, d;').replace('Ar<Op> a, b; L1() : h(0) {}','Ar<Op> a, b; Op c_, d_; u8 e; L1() : h(0), e(1) {}').replace('Op c_, d_; u8 e;','int c_[2]; u8 e;')+'T::T() { h = new H(this); }')
if __name__=='__main__': main()
