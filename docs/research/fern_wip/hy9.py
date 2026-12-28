from hy2 import *
init('00f6ed18',b)
o=b[b.index('struct V3 {'):b.index(' struct A1')]
N=['a','b','c']; F=[]
for T,sf in (('hkV',''),('V4','.q')):
  for l in itertools.permutations(range(3)):
    for s in itertools.permutations(range(3)):
      F.append('struct V3 { hkV a, b, c; void operator=(const V3& o) { %s%s} };'%(''.join('const %s x%d = o.%s%s; '%(T,i,N[i],sf) for i in l),''.join('%s%s = x%d; '%(N[i],sf,i) for i in s)))
F+=['struct V3 { hkV a, b, c; void operator=(const V3& o) { const V3 z = o; a = z.a; b = z.b; c = z.c; } };',
'struct V3 { hkV a, b, c; void st(hkV x, hkV y, hkV z) { a = x; b = y; c = z; } void operator=(const V3& o) { st(o.a, o.b, o.c); } };',
'struct V3 { hkV a, b, c; void st(V4 x, V4 y, V4 z) { a.q = x; b.q = y; c.q = z; } void operator=(const V3& o) { st(o.a.q, o.b.q, o.c.q); } };',
'struct V3 { hkV a, b, c; void st(V4 x, V4 y, V4 z) { a.q = x; b.q = y; c.q = z; } V3() {} V3(const V3& o) { st(o.a.q, o.b.q, o.c.q); } void operator=(const V3& o) { st(o.a.q, o.b.q, o.c.q); } };',
'struct V3 { V4 a, b, c; void operator=(const V3& o) { V4* d = &a; const V4 x = o.a, y = o.b, z = o.c; *d++ = x; *d++ = y; *d = z; } };',
'struct V3 { V4 a[3]; void operator=(const V3& o) { V4 z[3]; for (int i = 0; i < 3; i++) z[i] = o.a[i]; for (int i = 0; i < 3; i++) a[i] = z[i]; } };']
MA=[('',b),('m',b.replace('A1 { u16 a, b; V3 t; };',fa[1] if 0 else 'A1 { u16 a, b; V3 t; void operator=(const A1& o) { t = o.t; a = o.a; b = o.b; } };').replace('B1 { u16 a, b, c, d; V3 t, s; };','B1 { u16 a, b, c, d; V3 t, s; void operator=(const B1& o) { t = o.t; s = o.s; a = o.a; b = o.b; c = o.c; d = o.d; } };')),
('n',b.replace('A1 { u16 a, b; V3 t; };','A1 { u16 a, b; V3 t; void operator=(const A1& o) { b = o.b; a = o.a; t = o.t; } };').replace('B1 { u16 a, b, c, d; V3 t, s; };','B1 { u16 a, b, c, d; V3 t, s; void operator=(const B1& o) { d = o.d; c = o.c; b = o.b; a = o.a; t = o.t; s = o.s; } };'))]
J=[(x.replace(o,f),n+str(i)) for n,x in MA for i,f in enumerate(F)]; ev(J,out='hp/hy9',top=8)
