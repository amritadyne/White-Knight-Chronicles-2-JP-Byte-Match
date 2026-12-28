from hv1 import *; import gmk
s=open(S+'/hp/ipf.cpp').read(); i=s.index('T::~T()'); 
T=s[:i].replace('~T();','~T() { if (!m_0.lk()) { c1(); c2(); } }')
F=[]
for nm,b in (('ro','struct W : RO { RO* m_8; RO* m_c; u32 p[16]; Ar<char> m_50; Ar<V32> m_5c; Ar<char> m_68; u32 q[32]; T m_f4; virtual ~W(); };\nW::~W() { if (m_8) rmr(m_8); if (m_c) rmr(m_c); }\n'),):
  x=T+'void rmr(const RO*) __asm__("fn_00c922e8");\ntypedef unsigned long long u64_; struct V32 { u64_ a[4]; };\n'+b+'// as ._ZN1WD1Ev 00f39468\n'; F.append((x,nm))
init('00f39468',F[0][0]); ev(F,out='hp/ir1'); show(F[0][0],w=170); raw(F[0][0],n=0,m=30)
