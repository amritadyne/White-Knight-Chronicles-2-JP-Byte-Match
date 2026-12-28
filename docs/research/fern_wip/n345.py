import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/l99b8c.cpp').read(); h=open(S+'/inc/wkc2_gstring.h').read()
A=[('','my() + off'),('E* a = my() + off; ','a'),('E* a = my(); a += off; ','a'),('','off + my()'),('','&my()[off]')]
B=[('const E* b = my(); b += off; ','b + n'),('const E* b = my(); b += off; b += n; ','b'),('u32 b = (u32)my(); b += off; ','(E*)(b + n)'),('u32 b = (u32)my(); b += off; b += n; ','(E*)b'),('u32 b = off; b += n; ','my() + b'),('const E* b = my(); b = b + off; const E* c = b + n; ','c'),('const E* b = my(); b = b + off; ','n + b'),('const E* b = my() + off; const E* c = b; c += n; ','c'),('const E* b = my(); ','b + off + n'),('const E* b = my(); ','(b += off) + n'),('','my() + off + n')]
M=[]
for a,b in itertools.product(A,B):
  M.append(a[0]+b[0]+'T::mov(%s, %s, k - n);'%(a[1],b[1]))
  if a[0] and b[0]: M.append(b[0]+a[0]+'T::mov(%s, %s, k - n);'%(a[1],b[1]))
J=[]
for (i,m),(q,tl) in itertools.product(enumerate(M),enumerate(('eos(m_n - n);',))):
 for ck in (0,):
  e='static E* ad(E* p, u32 n) { return p + n; } static const E* ad2(const E* p, u32 n) { p += n; return p; } static E* ad3(E* p, u32 n) { p += n; return p; } Bs& erasg(u32 off = 0, u32 n = (u32)-1) { if (m_n < off) ((Xb*)this)->xran(); %s if (0 < n) { %s %s } return *this; }\n'%('u32 k = m_n - off; if (k < n) n = k;' if ck==0 else 'if (m_n - off < n) n = m_n - off;', (m if ck==0 else m.replace('k - n','m_n - off - n')), tl)
  hh=h.replace('  Bs& assigng(',e+'  Bs& assigng(',1); x=hh.index('Bs& assigng('); hh=hh[:x]+hh[x:].replace('erase((u32)(o + k)), erase(0, o)','erasg((u32)(o + k)), erasg(0, o)',1)
  J.append((s.replace('#include "wkc2_gstring.h"\n',hh),(i,q,ck)))
R=run('00bb9b8c','_ZN7Lc_loc2C1ERKS_PKci',J,['-O2']); print([(x[0],M[J[x[2]][1][0]]) for x in R][:12]); open(S+'/l99b8d.cpp','w').write(J[R[0][2]][0])
