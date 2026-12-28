from gmk import *; import gmk; from hpre import H
gmk.FL[:]='-O3 -fno-strict-aliasing -fno-exceptions'.split()
t=H('01057264','01057354','010572f4','010571c4',11)+'''struct TE { hkV a, b; void z() { a.zero(); b.zero(); } };
struct TR : RO { int m_8, m_12; Ar<TE> m_16; TR(int n) : m_8(0), m_12(n) { for (int k = 0; k < m_12; k++) { TE& e = m_16.ex2(); e.z(); } } };
struct CI { char p[32]; s8 m_32; };
struct SC : RO { int m_8, m_12; Ar<TR*> m_16; SC(const CI& i, int n); };
SC::SC(const CI& i, int n) : m_8(0), m_12(0) { m_16.ss(i.m_32); for (int k = 0; k < m_16.size(); k++) { m_16[k] = new TR(n); } }
// as ._ZN2SCC1ERK2CIi 00f57a50
'''
if __name__=='__main__':
  init('00f57a50',t); ev([(t,'0'),(rp(('m_16.ex2()','m_16.ex()'))(t),'ex')],out='hp/f57'); show(t,w=170); raw(t,n=0,m=70)
