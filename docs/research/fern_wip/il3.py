from il2 import *
k0=('b','p','1','a','0')
b1=b.replace('  Ar() :','  Ar(int*) {} Ar() :',1)
A3o=re.search(r'  A3\(const A3& o\) \{.*?\n',b1).group(0)
CC=['  A3(const A3& o) : Ar<E>((int*)0) { d = (E*)TM->al(o.n * sizeof(E), 24); n = o.n; c = o.n; const E* s = o.d; for (int i = 0; i < o.n; i++) d[i] = s[i]; } };\n',
'  A3(const A3& o) : Ar<E>((int*)0) { E* const p = (E*)TM->al(o.n * sizeof(E), 24); n = o.n; d = p; c = o.n; cp(p, o.d, o.n); } static void cp(E* a, const E* s, int k) { for (int i = 0; i < k; i++) a[i] = s[i]; } };\n',
'  A3(const A3& o) : Ar<E>((int*)0) { E* const p = (E*)TM->al(o.n * sizeof(E), 24); n = o.n; const int k = o.n; d = p; c = k; const E* s = o.d; for (int i = 0; i < k; i++) p[i] = s[i]; } };\n',
'  A3(const A3& o) : Ar<E>((int*)0) { E* const p = (E*)TM->al(o.n * sizeof(E), 24); n = o.n; d = p; c = o.n; cp(d, o.d, n); } static void cp(E* a, const E* s, int k) { for (int i = 0; i < k; i++) a[i] = s[i]; } };\n']
def mk2(k):
  s=mk(*k0); 
  if k==1: s=s.replace('A3* const od = d; d = 0; n = 0; c = 0x80000000; if (((const Pq*)this)->cap() < w) rs(w, sizeof(A3));','A3* const od = d; init(); if (((const Pq*)this)->cap() < w) rs(w, sizeof(A3));').replace('void rx(','void init() { d = 0; n = 0; c = 0x80000000; } void rx(')
  if k==2: s=s.replace('{ A3* const nd = d; for (int i = 0; i < o; i++) new (nd + i) A3(od[i]); }','cn(d, od, o);').replace('for (int i = 0; i < o; i++) od[i].~A3();','ds(od, o);').replace('void rx(','static void cn(A3* a, const A3* s, int k) { for (int i = 0; i < k; i++) new (a + i) A3(s[i]); } static void ds(A3* a, int k) { for (int i = 0; i < k; i++) a[i].~A3(); } void rx(')
  if k==3: s=mk2(2).replace('ds(od, o);','ds(od, n);')
  return s
CT='X::X(int c, int w, int h) { g_f = 1.5f; m_12.rv(c); m_32 = "Physics"; m_0.sz(w + h); m_12.n = 0; m_28 = h; m_24 = w; for (int i = 0; i < m_0.n; i++) m_0[i].n = 0; }'; assert CT in b1
CTs=[CT,CT.replace('m_0.sz(w + h);','AA& q = m_0; q.sz(w + h);').replace('for (int i = 0; i < m_0.n; i++) m_0[i].n = 0;','for (int i = 0; i < q.n; i++) q[i].n = 0;'),CT.replace('m_28 = h; m_24 = w;','set(w, h);').replace('}',' clr(); }').replace('for (int i = 0; i < m_0.n; i++) m_0[i].n = 0;','')]
b1=b1.replace('X(int c, int w, int h);','X(int c, int w, int h); void set(int w, int h) { m_24 = w; m_28 = h; } void clr() { for (int i = 0; i < m_0.n; i++) m_0[i].n = 0; }')
J2=[(b1.replace(A3o,c).replace(SZ,mk2(k)).replace(CT,x),(i,k,j)) for i,c in enumerate(CC) for k in range(4) for j,x in enumerate(CTs)]
if __name__=='__main__': init('00cc5700',t); ev(J2,out='hp/il3',top=8); s=open(S+'/hp/il3.cpp').read(); show(s,w=170)
