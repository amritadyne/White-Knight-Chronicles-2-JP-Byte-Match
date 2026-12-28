from hv1 import *; from cds import *; import gmk
s=open(S+'/best/00d8e1e4.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00d8e1e4',s)
o='struct Ab { hkV m_min, m_max; void he(hkV& o) const { o.sub(m_max, m_min); o.mulf(0.5f); } void ce(hkV& o) const { o.add(m_max, m_min); o.mulf(0.5f); } };'; assert o in s
H=[]
for se in ('o.q = vec_sub(ld(m_max), ld(m_min));','o.q = vec_sub(m_max.q, ld(m_min));','o.q = vec_sub(ld(m_max), m_min.q);','const hkV& a = m_max; const hkV& b = m_min; o.sub(a, b);','const hkV* const p = &m_min; o.sub(p[1], p[0]);'):
  for ad in ('o.q = vec_add(ld(m_min), ld(m_max));','o.q = vec_add(ld(m_max), ld(m_min));','V4 a = ld(m_max); V4 b = ld(m_min); o.q = vec_add(b, a);','o.add(m_min, m_max);','const hkV* const p = &m_min; o.add(p[0], p[1]);','const hkV* const p = &m_min; o.add(p[1], p[0]);'):
    H.append('struct Ab { hkV m_min, m_max; void he(hkV& o) const { %s o.mulf(0.5f); } void ce(hkV& o) const { %s o.mulf(0.5f); } };'%(se,ad))
CX='struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); }; struct Cx : Sh { float m_16; Cx(int t, float r) : Sh(t), m_16(r) {} virtual void s1(); };'; assert CX in s
C=[CX.replace('Sh(int t) : m_8(0), m_12(t) {}','Sh(int t) { m_8 = 0; m_12 = t; }'),CX.replace('Sh(int t) : m_8(0), m_12(t) {}','Sh(int t) { m_12 = t; m_8 = 0; }'),
CX.replace('virtual void s0(); };','virtual void s0(); virtual ~Sh() {} };'),'struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_12(t) { m_8 = 0; } virtual void s0(); }; struct Cx : Sh { float m_16; Cx(int t, float r) : Sh(t) { m_16 = r; } virtual void s1(); };',
'struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); }; struct C0 : Sh { C0(int t) : Sh(t) {} virtual void s1(); }; struct Cx : C0 { float m_16; Cx(int t, float r) : C0(t), m_16(r) {} };']
AX='struct Ax { X* d; int n; int c; Ax(X* p, int s) : d(p), n(s), c(0x80000000 | s) {} };'; assert AX in s
A=['struct Ax { X* d; int n; int c; Ax(X* p, int s) { set(p, s); } void set(X* p, int s) { d = p; n = s; c = 0x80000000 | s; } };','struct Ax { X* d; int n; int c; Ax(X* p, int s) : d(p), n(s), c(s | 0x80000000) {} };','struct Ax { X* d; int n; int c; Ax(X* p, int s, int k) : d(p), n(s), c(k | 0x80000000) {} Ax(X* p, int s) : d(p), n(s), c(s | 0x80000000) {} };','struct Ax { X* d; int n; int c; Ax(X* p, const int& s) : d(p), n(s), c(s | 0x80000000) {} };']
B0='CS::CS(FV* rv, int nv, hkV* pl, int np, const Ab& ab, float r) : Cx(6, r), m_r(rv, ((nv + 3) & ~3) / 4), m_nv(nv), m_p(pl, np), m_92(0) { ab.he(m_h); ab.ce(m_c); }'; assert B0 in s
B=[B0.replace('((nv + 3) & ~3) / 4','rn(nv)').replace('CS::CS','static inline int rn(int n) { return ((n + 3) & ~3) / 4; } CS::CS'),B0.replace('((nv + 3) & ~3)','((nv + 3) & 0x7ffffffc)'),B0.replace(', m_92(0) {',' { m_92 = 0;')]
r=cds('00d8e1e4',s,[('ab',o,H),('cx',CX,C),('ax',AX,A),('b',B0,B)],secs=100,out='hp/jm1'); raw(r,n=0,m=70)
