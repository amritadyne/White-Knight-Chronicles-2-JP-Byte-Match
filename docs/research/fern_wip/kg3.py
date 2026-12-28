from hv1 import *; from cds import cds; import itertools
t=open(S+'/hp/kg2a.cpp').read(); print(t[t.index('struct R0'):][:1500])
r=cds('00d8e31c',t,[('r1','m_8(0), m_12(t) {}',['m_8(0) { m_12 = t; }','m_12(t), m_8(0) {}','m_12(t) { m_8 = 0; }']),('r2','m_16(r) {}',['{ m_16 = r; }']),
('ar',': d(p), n(s), c(k | 0x80000000) {}',['{ d = p; n = s; c = k | 0x80000000; }',': d(p) { c = k | 0x80000000; n = s; }',': d(p), n(s) { c = 0x80000000 | k; }',': d(p) { n = s; c = k; c |= 0x80000000; }']),
('i76','m_76(n)',['m_76(n), m_92(0)']),('i92',', m_92(0) {',[' { m_92 = 0;',', m_92(0) { hkV zz; ',', m_92(0) { hkV zz[2]; ',' { hkV zz; m_92 = 0; ']),
('ct','struct R0 { virtual ~R0(); u16 a, m_6; R0() : m_6(1) {} };',['struct R0 { virtual ~R0(); u16 a, m_6; R0() { m_6 = 1; } };','struct R00 { virtual ~R00(); }; struct R0 : R00 { u16 a, m_6; R0() : m_6(1) {} virtual ~R0(); };']),
('sp','static inline void ml2(hkV& o, float f) { union { float f[4]; V4 q; } m;',['struct Sr { V4 q; }; static inline void ml2(hkV& o, float f) { Sr y; union { float f[4]; V4 q; } m;'])] if 'm_76(n)' in t else [],secs=100,out='hp/kg3'); raw(r,n=0,m=60)
