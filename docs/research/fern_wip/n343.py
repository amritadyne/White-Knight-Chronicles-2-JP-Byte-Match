import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/l99b8c.cpp').read(); h=open(S+'/inc/wkc2_gstring.h').read()
M=['const E* b = my() + off + n; T::mov(my() + off, b, k - n);','const E* b = my() + off; b += n; T::mov(my() + off, b, k - n);','const E* b = my(); b += off; b += n; T::mov(my() + off, b, k - n);','const E* b = my() + off; b = b + n; E* a = my() + off; T::mov(a, b, k - n);','E* a; const E* b = (a = my() + off) + n; T::mov(a, b, k - n);','E* a = my() + off; const E* b = a; b += n; T::mov(a, b, k - n);','const E* b = my() + off; const E* c = n + b; T::mov(my() + off, c, k - n);','const E* b = my() + off; const E* c = &b[n]; T::mov(my() + off, c, k - n);','const E* b = off + my(); b += n; T::mov(off + my(), b, k - n);','sz z = n; const E* b = my() + off; b += z; T::mov(my() + off, b, k - n);','const E* b = my() + off; b += (int)n; T::mov(my() + off, b, k - n);','u32 b = (u32)(my() + off); b += n; T::mov(my() + off, (E*)b, k - n);','u32 b = n + (u32)(my() + off); T::mov(my() + off, (E*)b, k - n);','u32 b = n; b += (u32)(my() + off); T::mov(my() + off, (E*)b, k - n);','T::mov(my() + off, (E*)(n + (u32)(my() + off)), k - n);']
J=[]
for (i,m),(q,tl) in itertools.product(enumerate(M),enumerate(('u32 s = m_n - n; eos(s);','eos(m_n - n);'))):
 for ck in (0,):
  e='Bs& erasg(u32 off = 0, u32 n = (u32)-1) { if (m_n < off) ((Xb*)this)->xran(); %s if (0 < n) { %s %s } return *this; }\n'%('u32 k = m_n - off; if (k < n) n = k;' if ck==0 else 'if (m_n - off < n) n = m_n - off;', (m if ck==0 else m.replace('k - n','m_n - off - n')), tl)
  hh=h.replace('  Bs& assigng(',e+'  Bs& assigng(',1); x=hh.index('Bs& assigng('); hh=hh[:x]+hh[x:].replace('erase((u32)(o + k)), erase(0, o)','erasg((u32)(o + k)), erasg(0, o)',1)
  J.append((s.replace('#include "wkc2_gstring.h"\n',hh),(i,q,ck)))
R=run('00bb9b8c','_ZN7Lc_loc2C1ERKS_PKci',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/l99b8d.cpp','w').write(J[R[0][2]][0])
