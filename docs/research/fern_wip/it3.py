from it2 import *
s=open(S+'/hp/it2.cpp').read(); init('00efabf0',s)
nm=NM[0]; assert nm in s
N=['m_40 = c.m_30; m_40.n3();','m_40.q = c.m_30.q; nrm(m_40);','{ hkV& u = m_40; u.q = c.m_30.q; u.n3(); }','{ hkV* const u = &m_40; const V4 z = {0,0,0,0}; u->q = c.m_30.q; u->q = vec_madd(u->q, vec_splat(isq(dt3(u->q, u->q)), 0), z); }','m_40.nz3(c.m_30);','{ hkV& u = m_40; nz4(u, c.m_30); }','m_40.q = c.m_30.q; m_40.n4();','m_40.q = c.m_30.q; nrm4((float*)&m_40);','m_40.nz5(&c.m_30);']
x=s.replace('void n3()','void n4() { V4* const p = &q; const V4 z = {0,0,0,0}; const V4 v = *p; *p = vec_madd(v, vec_splat(isq(dt3(v, v)), 0), z); } void nz3(const hkV& o) { q = o.q; n3(); } void nz5(const hkV* o) { q = o->q; const V4 z = {0,0,0,0}; q = vec_madd(q, vec_splat(isq(dt3(q, q)), 0), z); } void n3()').replace('struct Pr {','static inline void nrm(hkV& v) { v.n3(); } static inline void nz4(hkV& v, const hkV& o) { v.q = o.q; v.n3(); } static inline void nrm4(float* p) { const V4 z = {0,0,0,0}; V4 v = vec_ld(0, p); vec_st(vec_madd(v, vec_splat(isq(dt3(v, v)), 0), z), 0, p); }\nstruct Pr {',1)
J=[]
for i,n in enumerate(N):
  for j,sp in enumerate(['if (m_30->m_8) m_30->spl(c.m_0, m_58 + m_5c);','{ Ph* const p = m_30; if (p->m_8) p->spl(c.m_0, m_58 + m_5c); }','if (m_30->m_8 != 0) { m_30->spl(c.m_0, m_58 + m_5c); }']):
    J.append((x.replace(nm,n).replace('if (m_30->m_8) m_30->spl(c.m_0, m_58 + m_5c);',sp),(i,j)))
ev(J,out='hp/it3',top=6)
