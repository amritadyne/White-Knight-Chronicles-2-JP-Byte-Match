from so import *
import sys; w=sys.argv[1]; H3='static inline V4 hs(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }\n'
SW='''union U2 { U4 u; u32 i[4]; V4 q; };
struct Q4 { U4 u; Q4() {} Q4(const Q4& o) : u(o.u) {} Q4& operator=(const Q4& o) { u = o.u; return *this; } inline u32& at(int i) { return ((u32*)&u)[i]; } };
static inline void sw(<ST> o, int i) { <SB> }
'''
SK=dict(ST=['W&','V4&','V4*','W*','U4*','Q4&'],SB=['U2 t; t.u = *(const U4*)<AD>; t.i[3] = i | 0x3f000000; *(U4*)<AD> = t.u;','Q4 t; t.u = *(const U4*)<AD>; t.at(3) = i | 0x3f000000; *(U4*)<AD> = t.u;','Q4 t = *(const Q4*)<AD>; t.at(3) = i | 0x3f000000; *(Q4*)<AD> = t;','U4* p = (U4*)<AD>; U2 t; t.u = *p; t.i[3] = i | 0x3f000000; *p = t.u;','Q4& p = *(Q4*)<AD>; Q4 t; t = p; t.at(3) = i | 0x3f000000; p = t;','Q4& p = *(Q4*)<AD>; Q4 t; t = p; t.at(3) = 0x3f000000 | i; p = t;'])
class A(str): pass
OS=['W&','V4&','V4*','W*','U4*','Q4&']; AD=['&o','&o','o','o','o','&o']; CL=['(o, <I>)','(o.q, <I>)','(&o.q, <I>)','(&o, <I>)','((U4*)&o, <I>)','((Q4&)o, <I>)']
SK={'SW':[SW.replace('<ST>',a).replace('<SB>',b.replace('<AD>',d))+'#define SW(o, i) sw%s\n'%c.replace('<I>','i') for a,d,c in zip(OS,AD,CL) for b in SK['SB']]}
if w=='1':
  solve('00d8b22c','_ZNK2Cp1fERK1WRS0_',H3+'''struct Cp { W z[2]; W a, b; void f(const W& d, W& o) const; };
<SW>
static inline float dt(const W& a, const W& b) { return fst(hs(vec_madd(a.q, b.q, ZERO()))); }
void Cp::f(const W& d, W& o) const { W e; const W& m1 = b; const W& m0 = a; e.q = vec_sub(m1.q, m0.q); <B> }''',
   B=['int i = 0; if (!(<DD> < 0.5f)) { o = m1; i = 16; } else o = m0; SW(o, i);','if (!(<DD> < 0.5f)) { o = m1; SW(o, 16); } else { o = m0; SW(o, 0); }','int i; if (!(<DD> < 0.5f)) { o = m1; i = 16; } else { o = m0; i = 0; } SW(o, i);','int i = 0; if (!(<DD> < 0.5f)) { o = m1; i |= 16; } else o = m0; SW(o, i);','int i = 0; const float dd = <DD>; const W* p = &m0; if (!(dd < 0.5f)) { p = &m1; i = 16; } o = *p; SW(o, i);','int i = 0; if (<DD> >= 0.5f) { o = m1; i = 16; } else o = m0; SW(o, i);','if (<DD> < 0.5f) { o = m0; SW(o, 0); return; } o = m1; SW(o, 16);'],
   DD=['fst(hs(vec_madd(e.q, d.q, ZERO())))','dt(e, d)','dt(d, e)'],**SK)
