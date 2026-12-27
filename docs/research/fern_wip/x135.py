import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
H='typedef unsigned int u32; typedef vector float V4;\nstruct hkV { V4 q; };\nextern const V4 g_01219a90;\n'
CP=['struct Cp { hkV v[2]; hkV& n() { return v[1]; } const hkV& n() const { return v[1]; } hkV& p() { return v[0]; } const hkV& p() const { return v[0]; } };','struct Cp { hkV a, b; hkV& n() { return (&a)[1]; } const hkV& n() const { return (&a)[1]; } hkV& p() { return a; } const hkV& p() const { return a; } };','struct Cp { hkV a, b; hkV& n() { return b; } const hkV& n() const { return b; } hkV& p() { return a; } const hkV& p() const { return a; } };']
OF=['hkV off; ','V4 x[1]; ','Cp z; ']
O=[]
for c in CP:
  for pr,o in [('struct FT : Cl { u32 y[2]; hkV off;','off'),('struct FT : Cl { u32 y[2]; hkV off[1];','off[0]'),('struct Bs { hkV w[2]; };\nstruct FT : Cl { u32 y[2]; hkV off;','((const hkV*)this)[1]')]:
    for b in ['Ev t(e.b, e.a); const hkV& on = e.c.n(); t.c.p().q = vec_madd(%s.q, vec_splat(on.q, 3), e.c.p().q); t.c.n().q = vec_xor(on.q, g_01219a90);','Ev t(e.b, e.a); t.c.p().q = vec_madd(%s.q, vec_splat(e.c.n().q, 3), e.c.p().q); t.c.n().q = vec_xor(e.c.n().q, g_01219a90);','Ev t; t.a = e.b; t.b = e.a; t.c.p().q = vec_madd(%s.q, vec_splat(e.c.n().q, 3), e.c.p().q); t.c.n().q = vec_xor(e.c.n().q, g_01219a90);','Ev t(e.b, e.a); const Cp& s = e.c; Cp& d = t.c; d.p().q = vec_madd(%s.q, vec_splat(s.n().q, 3), s.p().q); d.n().q = vec_xor(s.n().q, g_01219a90);']:
      O.append(H+c+'\nstruct Ev { Cp c; void* a; void* b; Ev() {} Ev(void* x, void* y) : a(x), b(y) {} }; struct Cl { virtual ~Cl() {} virtual void c(const Ev& e); float m_4; };\n'+pr+' Cl* m_32; void a(const Ev& e); };\nvoid FT::a(const Ev& e) { '+b%o+' m_32->c(t); m_4 = m_32->m_4; }\n// as ._ZN2FT1aERK2Ev 00dd32fc\n')
go('00dd32fc',O,1200)
