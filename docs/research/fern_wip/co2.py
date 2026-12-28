from co1 import *
RO='void resize(u32 n) { if (n <= m_n) erase(n); else appendi(n - m_n, E()); }'
assert RO in PRE
AO='Bs& appendi(u32 n, E c) {'
RZ={'0':RO,'a':'void resize(u32 n) { resize(n, E()); }\n  void resize(u32 n, E c) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }','b':'void resize(u32 n) { resize(n, E()); }\n  void resize(u32 n, const E& c) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }',
'c':'void resize(u32 n, const E& c = E()) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }','d':'void resize(u32 n, E c = E()) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }','e':'void resize(u32 n) { E z = E(); resize(n, z); }\n  void resize(u32 n, const E& c) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }',
'f':'void resize(const u32& n) { if (n <= m_n) erase(n); else appendi(n - m_n, E()); }','g':'void resize(const u32& n, const E& c = E()) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }',
'h':'static bool le(const u32& a, const u32& b) { return a <= b; }\n  void resize(u32 n) { if (le(n, m_n)) erase(n); else appendi(n - m_n, E()); }',
'i':'void resize(u32 n) { u32 z[1]; z[0] = n; if (n <= m_n) erase(n); else appendi(n - m_n, E()); }',
'j':'void resize(u32 n) { volatile int z = 0; if (n <= m_n) erase(n); else appendi(n - m_n, E()); }'}
AA={'0':AO,'r':'Bs& appendi(u32 n, const E& c) {'}
if __name__=='__main__':
  J=[]
  for r in RZ:
    for q in AA:
      for lp in LP: J.append((mk('u32','u32','u32',lp).replace(RO,RZ[r]).replace(AO,AA[q]),r+q+lp))
  ev(J,out='co2',top=12); show(open(S+'/co2.cpp').read(),w=150)
