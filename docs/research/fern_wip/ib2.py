from ib1 import *
t=rp(('virtual void q7();','virtual void q7(); virtual void q8();'),('mul_(vec_add(a.a.q, a.b.q), g_h)','mul_(g_h, vec_add(a.a.q, a.b.q))'),('mul_(vec_sub(a.b.q, a.a.q), g_h)','mul_(g_h, vec_sub(a.b.q, a.a.q))'),('m_36 = 0; m_38 = 0;','m_38 = 0; m_36 = 0;'))(t1)
init('00d87da8',t)
lp=t[t.index('for (int i = 1; i < m_24.n; i++)'):t.index('\n  m_64.q')]
J=[(t,'0')]
def add(x,n): J.append((x,n)); J.append((x.replace('m_36 = 0; m_38 = 0;','m_38 = 0; m_36 = 0;').replace('m_38 = 0; m_36 = 0;','m_36 = 0; m_38 = 0;') ,n+'x'))
r=t.replace('Aa a; m_24[0].m_0','Aa a; Ar<Ci>& L = m_24; L[0].m_0').replace(lp,lp.replace('m_24','L')); add(r,'ref')
r2=t.replace('void up() {','static void bx(const Ar<Ci>& L, Aa& a) { L[0].m_0->ab(g_id, 0.0f, a); %s } void up() {'%lp.replace('m_24','L')).replace('Aa a; m_24[0].m_0->ab(g_id, 0.0f, a); '+lp,'Aa a; bx(m_24, a);'); add(r2.replace('T& operator[]','T& operator[]'),'bx')
add(r2.replace('const Ar<Ci>& L, Aa& a','Ar<Ci>& L, Aa& a'),'bxn'); add(r2.replace('const Ar<Ci>& L, Aa& a','Ar<Ci>* const L_, Aa& a').replace('{ L[0]','{ Ar<Ci>& L = *L_; L[0]').replace('bx(m_24, a)','bx(&m_24, a)'),'bxp')
r3=t.replace('Aa a; m_24[0].m_0','Aa a; ci()[0].m_0').replace(lp,lp.replace('m_24','ci()')).replace('void up() {','Ar<Ci>& ci() { return m_24; } void up() {'); add(r3,'get')
ac=t.replace('void up() {','const Sh* gs(int i) { return m_24[i].m_0; } int gn() { return m_24.n; } void up() {').replace('m_24[0].m_0->','gs(0)->').replace('m_24[i].m_0->ab','gs(i)->ab').replace('i < m_24.n; i++) { Aa b','i < gn(); i++) { Aa b'); add(ac,'acc')
ev(J,out='hp/ib2',top=9); s=open(S+'/hp/ib2.cpp').read(); show(s); raw(s,n=0,m=20)
