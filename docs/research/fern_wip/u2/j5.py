exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a,t='u32': stub(t,'stub_'+n,a)
X=lambda t,n,a: 'extern "C" %s fn_%s(%s);\n'%(t,n,a)
T0='struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };\n'+stub('void','stub_00a4516c','Tb**')+U('00a44f68','u32, Tb*')+U('00a45044','u32, Tb*')
T0+=stub('void','stub_00a44ab0','u32, u32, Tb*')+stub('void','stub_00a44ec0','u32, Tb*')
O=[]
im='static inline u32 im(u32 i, u32 v, Tb* t) { if (!t->m_4) { if (v == 0xffff) return 0; if (stub_00a44f68(i, t)) return 100; stub_00a44ab0(i, v, t); return 0; } if (i >= t->m_4) { if (v == 0xffff) return 0; if (stub_00a45044(i, t)) return 100; stub_00a44ab0(i, v, t); return 0; } if (t->m_8[i].a == 0xffff) { if (v == 0xffff) return 0; stub_00a44ab0(i, v, t); return 0; } if (v == 0xffff) { stub_00a44ec0(i, t); return 0; } t->m_8[i].a = v; return 0; }\n'
b='u32 r = 0; if (!t) stub_00a4516c(&t); if (!t->m_4) { if (v != 0xffff) { if (stub_00a44f68(i, t)) r = 100; else stub_00a44ab0(i, v, t); } } else if (i >= t->m_4) { if (v != 0xffff) { if (stub_00a45044(i, t)) r = 100; else stub_00a44ab0(i, v, t); } } else { En* e = &t->m_8[i]; if (e->a == 0xffff) { if (v != 0xffff) stub_00a44ab0(i, v, t); } else if (v == 0xffff) stub_00a44ec0(i, t); else e->a = v; } '
for v in ('u32','int'):
 O=[]
 for rr in ('return r ? 100 : 0;','return r != 0 ? 100 : 0;','return -(r != 0) & 100;','return r & 100;'):
  O.append((T0,b+rr))
 for rr in ('return im(i, v, t) ? 100 : 0;','u32 r = im(i, v, t); if (r) r = 100; return r;','return im(i, v, t);'):
  O.append((T0+im,'if (!t) stub_00a4516c(&t); '+rr))
 go('00a45980','u32 i, %s v, Tb* t'%v,'j%sP2Tb'%('j' if v=='u32' else 'i'),O,'u32',500)
b='u32 r = 2; if (!t) stub_00a4516c(&t); if (*v != 0xffff) { if (!t->m_4) { if (stub_00a44f68(i, t)) r = 100; else { stub_00a44ab0(i, *v, t); r = 0; } } else if (i >= t->m_4) { if (stub_00a45044(i, t)) r = 100; else { stub_00a44ab0(i, *v, t); r = 0; } } else { En* e = &t->m_8[i]; if (e->a != 0xffff) { *v = e->a; r = 2; } else { stub_00a44ab0(i, *v, t); r = 0; } } } '
for v,m in (('u32*','Pj'),('int*','Pi')):
 go('00a45bbc','u32 i, %s v, Tb* t'%v,'j%sP2Tb'%m,[(T0,b+rr) for rr in ('return r ? 102 : 0;','return -(r != 0) & 102;','return r & 102;','return r;')],'u32',500)
O=[]
MX='struct Mx { u8 m_0; int m_4; int m_8; }; '
H=MX+X('u32','00a40f50','int*')+X('u32','00a40e04','Mx*, u8*')
H2='static inline u32 tr(Mx* m, u8* p) { return fn_00a40e04(m, p); }\nstatic inline u32 me(int* p) { return fn_00a40f50(p); }\n'
for h,a1,a2 in ((H,'fn_00a40e04','fn_00a40f50'),(H+H2,'tr','me')):
 for b in ('u8 b = 0; if (!m || m->m_0 != 1 || !o) return 2; *o = 0; int id; u32 r = fn_00a40f50(&id); if (r) return r; if (m->m_4 && m->m_8 == id) { m->m_4++; *o = m->m_4; return r; } u32 e = T(m, &b); if (e) return e; if (b == 1) { e = M(&m->m_8); if (e) return e; m->m_4++; *o = m->m_4; } return r;','if (!m) return 2; u8 b = 0; if (m->m_0 != 1) return 2; if (!o) return 2; *o = 0; int id; u32 r = fn_00a40f50(&id); if (r) return r; if (m->m_4 && m->m_8 == id) { *o = ++m->m_4; return r; } u32 e = T(m, &b); if (e) return e; if (b == 1) { e = M(&m->m_8); if (e) return e; *o = ++m->m_4; } return r;','if (!m) return 2; u8 b = 0; if (m->m_0 != 1) return 2; if (!o) return 2; *o = 0; int id; u32 r = fn_00a40f50(&id); if (r == 0) { if (m->m_4 && m->m_8 == id) { *o = ++m->m_4; } else { u32 e = T(m, &b); r = e; if (e == 0 && b == 1) { e = M(&m->m_8); r = e; if (e == 0) *o = ++m->m_4; } } } return r;'):
  O.append((h,b.replace('T(',a1+'(').replace('M(',a2+'(')))
go('00a40a50','Mx* m, int* o','P2MxPi',O,'u32',700)
