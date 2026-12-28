import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
H=open('include/wkc2_xstring.h').read()
b=open(S+'/w52.cpp').read(); J=[]
A='{ chassign(m_n, n, c); eos(k); } return *this; }\n#endif'; assert A in H
def v(n,s,ch=None): 
  h=H.replace(A,s+' return *this; }\n#endif')
  if ch: h=h.replace(*ch)
  J.append((b.replace('#include "wkc2_xstring.h"',h),n))
v('b','{ chassign(m_n, n, c); eos(k); }')
v('m1','{ chassign(m_n, n, c); m_n = k; as(my()[k], E()); }')
v('m2','{ chassign(m_n, n, c); as(my()[k], E()); m_n = k; }')
v('m3','{ chassign(m_n, n, c); m_n = k; as(*(my() + k), E()); }')
v('m4','{ chassign(m_n, n, c); m_n = k; my()[k] = 0; }')
v('m5','{ chassign(m_n, n, c); my()[m_n = k] = 0; }')
v('m6','{ T::set(my() + m_n, n, c); eos(k); }')
v('m7','{ E* q = my() + m_n; T::set(q, n, c); eos(k); }')
v('m8','{ chassign(m_n, n, c); eos(m_n + n); }')
v('ref','{ chassign(m_n, n, c); eos(k); }',('void eos(u32 n) { as(my()[m_n = n], E()); }','void eos(u32 n) { E z = E(); as(my()[m_n = n], z); }'))
v('ref2','{ chassign(m_n, n, c); eos(k); }',('void eos(u32 n) { as(my()[m_n = n], E()); }','void eos(u32 n) { E* q = my(); m_n = n; as(q[n], E()); }'))
v('get','{ const u32& kk = k; chassign(m_n, n, c); eos(kk); }')
v('lp','{ chassign(m_n, n, c); for (int i = 0; i < 2; ++i) ; eos(k); }')
s='_ZN11Fb_010264c0IcE4endwEv'
r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r])
