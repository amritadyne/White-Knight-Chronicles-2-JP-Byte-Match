from gg import *
s=open(S+'/m297.body').read()
x=g('00fd1408').replace('void f(u32 mm','@@').replace('\n@@',' static inline void rt(Tf* t, const hkV* v) { V4 c = vec_madd(vec_splat(v->q, 0), t->c0.q, z4()); c = vec_madd(vec_splat(v->q, 1), t->col(1).q, c); c = vec_madd(vec_splat(v->q, 2), t->col(2).q, c); hkV* w = &t->c3; w->q = vec_sub(w->q, c); }\nvoid f(u32 mm').replace('\\n@@',' static inline void rt(Tf* t, const hkV* v) { V4 c = vec_madd(vec_splat(v->q, 0), t->c0.q, z4()); c = vec_madd(vec_splat(v->q, 1), t->col(1).q, c); c = vec_madd(vec_splat(v->q, 2), t->col(2).q, c); hkV* w = &t->c3; w->q = vec_sub(w->q, c); }\\nvoid f(u32 mm')
print(x)
x=g('00f5dee0').replace('const int k = b + (a + 1);','const int k = (a + 1) + b;').replace('static inline u8 qq(','static inline @{rt} qq(').replace('return (u8)(int)(@{e});','return (@{rt})(@{e});')
x=opt(x,'pt',['u8 v','int v']); print(x[:-1]+",rt=['int','u32'])")
x=g('00f3aec0').replace('for (int i = m_20.n - 1; i >= 0; i--) m_20[i]->er(e);','La& l = m_20; for (int i = l.n - 1; i >= 0; i--) l[i]->er(e);')
x=x.replace('{ En* e; m_80->dq(e); fr(e);','{ @{dd} fr(e);').replace('void dq(En*& e)','En* dr() { @{dr} } void dq(En*& e)')
print(x[:-1]+",dd=['En* e; m_80->dq(e);','En* e = m_80->dr();','En* e; Qe* q = m_80; q->dq(e);','En* e; Qe& q = *m_80; q.dq(e);'],dr=['En* e = d[m_8++]; if (m_8 == m_4) m_8 = 0; m_16--; return e;'])")
