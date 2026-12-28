from hv1 import *; from cds import *
import re
b=open(S+'/hp/v_00cdb170.cpp').read()
al=b[b.index('int al() {'):b.index('\n void add(')]
m=re.search(r' void add\(.*',b).group(0); r=re.search(r' void rem\(.*',b).group(0); 
ob=b[b.index('void Ow::st('):b.index('\n// as')]; 
G=['Sl& s = m_0[i]; s.e = e; s.nx = f;','m_0[i].e = e; m_0[i].nx = f;','m_0[i].nx = f; m_0[i].e = e;','Sl& s = m_0[i]; s.nx = f; s.e = e;','Sl* s = &m_0[i]; s->e = e; s->nx = f;']
ALS=['int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex2(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex3(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { m_0.ex(); return m_0.n - 1; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { const int k = m_24; if (k == -1) { const int j = m_0.n; m_0.ex3(); return j; } m_24 = m_0[k].nx; return k; }','int al() { const int k = m_24; if (k == -1) { const int j = m_0.n; m_0.ex(); return j; } m_24 = m_0[k].nx; return k; }',
'int al() { int k = m_24; if (k != -1) { m_24 = m_0[k].nx; return k; } k = m_0.n; m_0.ex(); return k; }','int al() { const int k = m_24; if (k == -1) { const int j = m_0.n; m_0.ex4(); return j; } m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; m_0.ex4(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }','int al() { if (m_24 == -1) { const int k = m_0.n; Sl z; m_0.pb(z); return k; } const int k = m_24; m_24 = m_0[k].nx; return k; }']
exo='  T& ex() {'
b=b.replace(exo,'  void ex3() { if (cap() == n) rm(sizeof(T)); n++; } void ex4() { if (n == cap()) rm(sizeof(T)); n++; }\n'+exo)
cur=[g for g in G if g in b]
LP=['for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (m_20.gv(i) == e)','for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (e == m_20.gv(i))','for (int i = m_20.gf(o); i != -1; i = m_20.m_0[i].nx) if (m_20.m_0[i].e == e)','for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (m_20.gw(i) == e)','for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (e == m_20.gw(i))']
b=b.replace('int gf(','Et* gw(int i) const { return m_0[i].e; } int gf(')
AD=re.search(r'const int f = .*?const int i = al\(\);',b).group(0)

X=['int k; if (m_24 == -1) { k = m_0.n; m_0.%s(); } else { k = m_24; m_24 = m_0[k].nx; } return k;','if (m_24 == -1) { const int k = m_0.n; m_0.%s(); return k; } const int k = m_24; m_24 = m_0[k].nx; return k;','int k = m_24; if (k == -1) { k = m_0.n; m_0.%s(); } else m_24 = m_0[k].nx; return k;']
ALS=['int al() { %s }'%(x%e) for x in X for e in ('ex3','ex4','ex','ex2')]
G+=['m_0[i] = mks(e, f);','{ Sl z; z.e = e; z.nx = f; m_0[i] = z; }','m_0[i].st(e, f);','m_0[i].st2(e, f);']
b=b.replace('struct Sl { Et* e; int nx; };','struct Sl { Et* e; int nx; void st(Et* a, int b) { e = a; nx = b; } void st2(Et* a, int b) { nx = b; e = a; } }; static inline Sl mks(Et* e, int f) { Sl z; z.e = e; z.nx = f; return z; }')
init('00cdb170',b)
J=[(rp((al,a),(cur[0],g),(AD,ad))(b),(i,j,k)) for i,a in enumerate(ALS) for j,g in enumerate(G) for k,ad in enumerate([AD,'const int i = al(); const int f = m_12.get(k, -1);'])]
ev(J,out='hp/hy13',top=10); q=open(S+'/hp/hy13.cpp').read(); show(q)
q=rp((al,ALS[0]),(cur[0],G[7]))(b); show(q)
print('-----')
I='void ins(K k, u32 v) { i_((u32)k, v); }'; assert I in b
IV=[I,'void ins(K k, int v) { i_((u32)k, v); }','void ins(const K& k, const int& v) { i_((u32)k, v); }','void ins(K k, u64 v) { i_((u32)k, v); }','void ins(K k, int v) { i_((u32)k, (u32)v); }']
SG=['void i_(u32 k, u32 v) __asm__','void i_(u64 k, u64 v) __asm__','void i_(u32 k, u64 v) __asm__','void i_(unsigned long k, unsigned long v) __asm__']
J=[(rp((al,a),(cur[0],g),(I,x),(SG[0],y))(b),(i,j,k,l)) for i,a in enumerate(ALS) for j,g in enumerate([cur[0],G[7],G[8]]) for k,x in enumerate(IV) for l,y in enumerate(SG)]
J+=[(rp((al,a.replace('int k','u32 k').replace('int al','u32 al')),(cur[0],g),('const int i = al()','const u32 i = al()'),(I,x))(b),(i,j,k,'u')) for i,a in enumerate(ALS) for j,g in enumerate([cur[0],G[7],G[8]]) for k,x in enumerate(IV)]
ev(J,out='hp/hy13',top=8); q=open(S+'/hp/hy13.cpp').read(); show(q)
