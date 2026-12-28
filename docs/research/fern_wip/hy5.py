from hy1 import *
b=rp(('m_0(0), m_4(0) {}','{ m_0 = 0; m_4 = 0; m_44 = true; }'),(' : { m_0',' { m_0'),(' m_8.m_44 = true;',''))(t)
o='struct V3 { hkV a, b, c; };'
OA='A1 { u16 a, b; V3 t; };'; OB='B1 { u16 a, b, c, d; V3 t, s; };'
fa=(OA,'A1 { u16 a, b; V3 t; void operator=(const A1& o) { a = o.a; b = o.b; t = o.t; } };'); fb=(OB,'B1 { u16 a, b, c, d; V3 t, s; void operator=(const B1& o) { a = o.a; b = o.b; c = o.c; d = o.d; t = o.t; s = o.s; } };')
V=[]
for n,x in {'arr':'struct V3 { hkV a[3]; };','v4':'struct V3 { V4 a[3]; };','fl':'struct V3 { float a[12]; } __attribute__((aligned(16)));','op':'struct V3 { hkV a[3]; void operator=(const V3& o) { for (int i = 0; i < 3; i++) a[i] = o.a[i]; } };','opv':'struct V3 { struct Z { V4 a[3]; } z; void operator=(const V3& o) { z = o.z; } };'}.items():
  for m,ps in {'':[], 'a':[fa],'b':[fb],'ab':[fa,fb]}.items(): V.append((n+m,(o,x),*ps))
if __name__=='__main__': go('00f6ed18',b,V,m=60)
