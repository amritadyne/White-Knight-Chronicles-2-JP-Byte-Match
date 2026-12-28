from ij1 import *; import itertools
A='struct Tr { hkV c0, c1, c2, t; };'
G=['hkV& g(int i) { return (&c0)[i]; } const hkV& g(int i) const { return (&c0)[i]; }','hkV& g(int i) { return ((hkV*)this)[i]; } const hkV& g(int i) const { return ((const hkV*)this)[i]; }','hkV& g(int i) { return *(&c0 + i); } const hkV& g(int i) const { return *(&c0 + i); }','hkV& g(int i) { return *(hkV*)((float*)&c0 + 4 * i); } const hkV& g(int i) const { return *(const hkV*)((const float*)&c0 + 4 * i); }']
C=['Tr(const Tr& o) { const V4 a = o.c0.q, b = o.c1.q, c = o.c2.q, d = o.t.q; g(0).q = a; g(1).q = b; g(2).q = c; g(3).q = d; }',
'Tr(const Tr& o) { const V4 a = o.g(0).q, b = o.g(1).q, c = o.g(2).q, d = o.g(3).q; g(0).q = a; g(1).q = b; g(2).q = c; g(3).q = d; }',
'Tr(const Tr& o) { const V4 a = o.g(0).q, b = o.g(1).q, c = o.g(2).q, d = o.t.q; g(0).q = a; g(1).q = b; g(2).q = c; t.q = d; }',
'Tr(const Tr& o) { hkV* const p = (hkV*)this; const hkV* const s = (const hkV*)&o; const V4 a = s[0].q, b = s[1].q, c = s[2].q, d = s[3].q; p[0].q = a; p[1].q = b; p[2].q = c; p[3].q = d; }',
'Tr(const Tr& o) { const hkV* const s = &o.c0; const V4 a = s[0].q, b = s[1].q, c = s[2].q, d = s[3].q; hkV* const p = &c0; p[0].q = a; p[1].q = b; p[2].q = c; p[3].q = d; }',
'Tr(const Tr& o) { hkV* p = &c0; const V4 a = o.c0.q, b = o.c1.q, c = o.c2.q, d = o.t.q; p[0].q = a; p[1].q = b; p[2].q = c; p[3].q = d; }',
'Tr(const Tr& o) { const V4 a = o.c0.q, b = o.c1.q, c = o.c2.q, d = o.t.q; hkV* p = &c0; p->q = a; p++; p->q = b; p++; p->q = c; p++; p->q = d; }',
'Tr(const Tr& o) { float* const p = (float*)this; const V4 a = o.c0.q, b = o.c1.q, c = o.c2.q, d = o.t.q; vec_st(a, 0, p); vec_st(b, 0, p + 4); vec_st(c, 0, p + 8); vec_st(d, 0, p + 12); }']
MO=[t,t.replace('Mo ms = *a.mo();','const Mo& m0 = *a.mo(); Mo ms(m0);'),t.replace('u8 x, y, z; };','u8 x, y, z; Mo(const Mo& o) : t(o.t), s(o.s), d(o.d), r(o.r), l(o.l), a(o.a), x(o.x), y(o.y), z(o.z) {} };')]
R=lambda y,k:y.replace('t.c0.q','t.g(0).q').replace('t.c1.q','t.g(1).q').replace('t.c2.q','t.g(2).q') if k==1 else y.replace('t.c1.q','t.g(1).q').replace('t.c2.q','t.g(2).q') if k==2 else y
J=[(R(y.replace(A,'struct Tr { hkV c0, c1, c2, t; %s %s };'%(g,c)),k) if 1 else 0,(G.index(g),C.index(c),MO.index(y),k)) for g in G for c in C for y in MO for k in (0,1)]
init('00dc2200',t); ev(J,out='hp/ij3',top=12); s=open(S+'/hp/ij3.cpp').read(); show(s,w=190)
