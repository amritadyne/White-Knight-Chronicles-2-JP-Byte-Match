from hv1 import *; from cds import *
import re
b=open(S+'/hp/v_00cdb170.cpp').read()
al=b[b.index('int al() {'):b.index('\n void add(')]
print(al); m=re.search(r' void add\(.*',b).group(0); print(m); r=re.search(r' void rem\(.*',b).group(0); print(r[:700]); 
ob=b[b.index('void Ow::st('):b.index('\n// as')]; print(ob); print(re.search(r'  T& ex\(\).*',b).group(0))
G=['Sl& s = m_0[i]; s.e = e; s.nx = f;','m_0[i].e = e; m_0[i].nx = f;','m_0[i].nx = f; m_0[i].e = e;','Sl& s = m_0[i]; s.nx = f; s.e = e;','Sl* s = &m_0[i]; s->e = e; s->nx = f;']
ALS=['int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex2(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex3(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { m_0.ex(); return m_0.n - 1; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { const int k = m_24; if (k == -1) { const int j = m_0.n; m_0.ex3(); return j; } m_24 = m_0[k].nx; return k; }','int al() { const int k = m_24; if (k == -1) { const int j = m_0.n; m_0.ex(); return j; } m_24 = m_0[k].nx; return k; }',
'int al() { int k = m_24; if (k != -1) { m_24 = m_0[k].nx; return k; } k = m_0.n; m_0.ex(); return k; }','int al() { const int k = m_24; if (k == -1) { const int j = m_0.n; m_0.ex4(); return j; } m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex4(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; Sl z; m_0.pb(z); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }']
exo='  T& ex() {'
b=b.replace(exo,'  void ex3() { if (cap() == n) rm(sizeof(T)); n++; } void ex4() { if (n == cap()) rm(sizeof(T)); n++; }\n'+exo)
cur=[g for g in G if g in b]
LP=['for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (m_20.gv(i) == e)','for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (e == m_20.gv(i))','for (int i = m_20.gf(o); i != -1; i = m_20.m_0[i].nx) if (m_20.m_0[i].e == e)','for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (m_20.gw(i) == e)','for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (e == m_20.gw(i))']
b=b.replace('int gf(','Et* gw(int i) const { return m_0[i].e; } int gf(')
AD=re.search(r'const int f = .*?const int i = al\(\);',b).group(0)
slots=[('al',al,ALS),('g',cur[0],G),('lp',[x for x in LP if x in b][0],LP),('ad',AD,['const int i = al(); const int f = m_12.get(k, -1);','int f = m_12.get(k, -1); int i = al();'])]
s=cds('00cdb170',b,slots,secs=90); show(s); raw(s,n=0,m=24)
