from hy1 import *
A='void Ow::st(u32 k, Et* e) {'; i=u.index(A); j=u.index('\n// as',i); BODY=u[i:j]
fr='int fi(u32 k, const Et* e) const { int i = m_12.get(k, -1); while (i != -1) { if (m_0[i].e == e) break; i = m_0[i].nx; } return i; } int fi2(u32 k, const Et* e) const { for (int i = m_12.get(k, -1); i != -1; i = m_0[i].nx) if (m_0[i].e == e) return i; return -1; } int fi3(u32 k, const Et* e) const { int i = m_12.get(k, -1); while (i != -1 && m_0[i].e != e) i = m_0[i].nx; return i; }\n int al() {'
w=u.replace('int al() {',fr)
B=[BODY]+[A+' const u32 o = e->m_0; if (o) { const int i = m_20.%s(o, e); if (i != -1) { if (o == k) return; m_20.rem(i, o); } }\n  if (k) m_20.add(k, e); e->m_0 = k; }'%f for f in ('fi','fi2','fi3')]
B+=[A+' const u32 o = e->m_0; if (o) { int i = m_20.m_12.get(o, -1); while (i != -1) { if (m_20.m_0[i].e == e) { if (o == k) return; m_20.rem(i, o); break; } i = m_20.m_0[i].nx; } }\n  if (k) m_20.add(k, e); e->m_0 = k; }',
 A+' MM& t = m_20; const u32 o = e->m_0; if (o) { const int i = t.fi(o, e); if (i != -1) { if (o == k) return; t.rem(i, o); } }\n  if (k) t.add(k, e); e->m_0 = k; }',
 A+' const u32 o = e->m_0; if (o) { for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (m_20.gv(i) == e) { if (o == k) return; m_20.rem(i, o); break; } }\n  if (k) m_20.add(k, e); e->m_0 = k; }']
w=w.replace('int fi(u32','int gf(u32 k) const { return m_12.get(k, -1); } int nx(int i) const { return m_0[i].nx; } Et* const& gv(int i) const { return m_0[i].e; } int fi(u32')
V=[(str(k)+x,(BODY,y),(R0,R1)) for k,y in enumerate(B) for x,(R0,R1) in {'':('int f;','int f;'),'x':('m_0.ex();','m_0.ex2();')}.items()]
if __name__=='__main__': s=go('00cdb170',w,V,m=0); 
