import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/l99b8c.cpp').read(); h=open(S+'/inc/wkc2_gstring.h').read()
L=['u32 k = m_n - off; if (k < n) n = k;','u32 k = m_n - off; n = k < n ? k : n;','u32 k = m_n - off; n = n < k ? n : k;','u32 k = m_n - off; if (n > k) n = k;','u32 k = m_n - off; u32 z = n; if (k < z) z = k; n = z;','int k = m_n - off; if ((u32)k < n) n = k;','if (m_n - off < n) n = m_n - off; u32 k = m_n - off;','u32 k = m_n - off; if (n >= k) n = k;','u32 k = m_n - off; if (!(n <= k)) n = k;']
M=['T::mov(my() + off, my() + off + n, k - n);','const E* b = my() + off + n; T::mov(my() + off, b, k - n);','T::mov(my() + off, my() + off + n, m_n - off - n);','T::mov(my() + off, my() + off + n, m_n - (off + n));']
W=['if (0 < n) { %s eos(m_n - n); }','if (n != 0) { %s eos(m_n - n); }','if ((int)n > 0) { %s eos(m_n - n); }','if (n == 0) return *this; %s eos(m_n - n);','if (0 < n) { %s m_n -= n; as(my()[m_n], E()); }']
J=[]
for l,m,w in itertools.product(range(len(L)),range(len(M)),range(len(W))):
  e='Bs& erasg(u32 off = 0, u32 n = (u32)-1) { if (m_n < off) ((Xb*)this)->xran(); '+L[l]+' '+W[w]%M[m]+' return *this; }\n'
  hh=h.replace('  Bs& assigng(',e+'  Bs& assigng(',1); x=hh.index('Bs& assigng('); hh=hh[:x]+hh[x:].replace('erase((u32)(o + k)), erase(0, o)','erasg((u32)(o + k)), erasg(0, o)',1)
  J.append((s.replace('#include "wkc2_gstring.h"\n',hh),(l,m,w)))
R=run('00bb9b8c','_ZN7Lc_loc2C1ERKS_PKci',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:30]); open(S+'/l99b8e.cpp','w').write(J[R[0][2]][0])
