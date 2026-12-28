from ij1 import *
A='struct Tr { hkV c0, c1, c2, t; };'
TR=['struct Tr { hkV c0, c1, c2, t; Tr(const Tr& o) : c0(o.c0), c1(o.c1), c2(o.c2), t(o.t) {} };',
'struct Tr { hkV c0, c1, c2, t; Tr(const Tr& o) { const V4 a = o.c0.q, b = o.c1.q, c = o.c2.q, d = o.t.q; c0.q = a; c1.q = b; c2.q = c; t.q = d; } };',
'struct Tr { hkV c0, c1, c2, t; Tr(const Tr& o) { set(o); } void set(const Tr& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; t = o.t; } };',
'struct R3 { hkV c0, c1, c2; }; struct Tr : R3 { hkV t; Tr(const Tr& o) : R3(o), t(o.t) {} };',
'struct M3 { hkV c0, c1, c2; }; struct R3 : M3 { }; struct Tr { R3 r; hkV t; };',
'struct M3 { hkV c0, c1, c2; M3() {} M3(const M3& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; } }; struct R3 : M3 { R3() {} }; struct Tr { R3 r; hkV t; Tr() {} Tr(const Tr& o) : r(o.r), t(o.t) {} };',
'struct M3 { hkV c0, c1, c2; }; struct R3 : M3 { }; struct Tr { R3 r; hkV t; Tr(const Tr& o) { r = o.r; t = o.t; } };',
'struct Tr { hkV c0, c1, c2, t; Tr(const Tr& o) { float4 *d = (float4*)&c0; } };',
'struct M3 { V4 c[3]; }; struct Tr { M3 r; V4 t; };',
'struct Tr { hkV c0, c1, c2, t; Tr(const Tr& o) { const V4* const s = (const V4*)&o; V4* const d = (V4*)this; const V4 a = s[0], b = s[1], c = s[2], e = s[3]; d[0] = a; d[1] = b; d[2] = c; d[3] = e; } };',
]
J=[]
MV=[('d',"hkV& operator=(const hkV& o) { q = o.q; return *this; } hkV() {} hkV(const hkV& o) { q = o.q; }"),('n',''),('c','hkV() {} hkV(const hkV& o) : q(o.q) {}')]
h0='struct hkV { V4 q;'
RT=re.search(r'static inline void rot.*?\n',t).group(0)
for i,x in enumerate([A]+TR):
  for n,m in MV:
    y=t.replace(A,x).replace(h0,h0+' '+m)
    if 'R3 r;' in x: y=y.replace('t.c0','t.r.c0').replace('t.c1','t.r.c1').replace('t.c2','t.r.c2')
    if 'M3 r;' in x: y=y.replace('t.c0.q','t.r.c[0]').replace('t.c1.q','t.r.c[1]').replace('t.c2.q','t.r.c[2]').replace('t.t.q','t.t')
    J.append((y,(i,n)))
    rc=RT.replace('hkV& o, const Tr& t','hkV& o, const RR& t')
    if 'R3 r;' in x: z=y.replace('rot(v, ms.t,','rot(v, ms.t.r,').replace('static inline void rot(hkV& o, const Tr& t','static inline void rot(hkV& o, const R3& t').replace('t.r.c','t.c'); J.append((z,(i,n,'rr')))
init('00dc2200',t); ev(J,out='hp/ij2',top=12); s=open(S+'/hp/ij2.cpp').read(); show(s,w=190)
