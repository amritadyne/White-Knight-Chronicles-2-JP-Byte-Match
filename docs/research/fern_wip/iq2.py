from iq1 import *; import gmk
a='cpy(m_4.d, *v, m_0->m_10 * 48); const int k = m_0->m_10; for (int i = 0; i < k; i++) m_1c[i] = 2;'; a2='cpy(m_10.d, *v, m_0->m_10 * 48); const int k = m_0->m_10; for (int i = 0; i < k; i++) m_1c[i] = 1;'; assert a in t and a2 in t
f=lambda o,n:'const int k = m_0->m_10; cpy(m_%s.d, *v, k * 48); for (int i = 0; i < k; i++) %s = %d;'%(o,'%s',n)
E='m_2c.rx((m_0->m_20 + 3) & ~3); const int w = m_0->m_20; m_2c.ssv(w, 0u);'; assert E in t
J=[]
for el in ('m_1c[i]','m_1c.d[i]','((const Ar<int>&)m_1c).d[i]'):
  x=t.replace(a,f('4',2)%el).replace(a2,f('10',1)%el); J.append((x,el)); J.append((x.replace('if (mode == 1) {','switch (mode) { case 1: {').replace('m_28 = false; }\n  else {','m_28 = false; break; }\n  default: {').replace('m_28 = true; }','m_28 = true; } }'),el+'sw'))
  y=x.replace(E,'zz(); }\nvoid Q(){'); 
init('00f77318',J[0][0]); ev(J,out='hp/iq2',top=3) if gmk.TG else None
show(open(S+'/hp/iq2.cpp').read(),w=170)
