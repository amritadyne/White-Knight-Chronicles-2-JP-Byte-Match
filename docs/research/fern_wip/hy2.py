from hy1 import *
b=rp(('struct V3 { hkV a, b, c; };','struct V3 { hkV a, b, c; void operator=(const V3& o) { const V4 x = o.a.q, y = o.b.q, z = o.c.q; a.q = x; b.q = y; c.q = z; } };'),('m_0(0), m_4(0) {}','{ m_0 = 0; m_4 = 0; m_44 = true; }'),(' : { m_0',' { m_0'),(' m_8.m_44 = true;',''))(t)
V=perms()+[('x',('B1 { u16 a, b, c, d; V3 t, s; };','B1 { u16 a, b, c, d; V3 t, s; void operator=(const B1& o) { a = o.a; b = o.b; c = o.c; d = o.d; t = o.t; s = o.s; } };')),
('y',('B1 { u16 a, b, c, d; V3 t, s; };','B1 { u16 a, b, c, d; V3 t, s; void operator=(const B1& o) { a = o.a; b = o.b; c = o.c; d = o.d; t = o.t; s = o.s; } };'),('A1 { u16 a, b; V3 t; };','A1 { u16 a, b; V3 t; void operator=(const A1& o) { a = o.a; b = o.b; t = o.t; } };')),
('z',('B1 { u16 a, b, c, d; V3 t, s; };','struct H4 { u16 a, b, c, d; }; struct B1 { H4 h; V3 t, s; };'.replace('struct H4','H4',1)[0:0]+'B1 { struct H4 { u16 a, b, c, d; } h; V3 t, s; };'))]
if __name__=='__main__': go('00f6ed18',b,V,m=60)
