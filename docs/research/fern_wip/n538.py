import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='01031774'; sy='_Z11fn_%sPK11Co_%sPKtS3_S3_S3_'%(a,a)
b=open(S+'/cc_w.cpp').read(); h=open('include/wkc2_xstring.h').read(); inc='#include "wkc2_xstring.h"'
cur=re.search(r'#define TAIL (.*)',b).group(1); L0='return n1 < n2 ? -1 : n1 != n2;'; DD='Bs<E> s1, s2; u32 n2 = l2 - f2; u32 n1 = l1 - f1;'; C0='if (n1 <= n || n2 <= n)'
for x in (L0,DD,C0): assert x in b
mv=re.search(r'extern "C" u16\* fn_00bbfff0\([^)]*\);',h).group(0); ln=re.search(r'extern "C" u32 fn_00bbfd74\([^)]*\);',h).group(0)
HH={}
for my in (0,1):
  for m in (0,1):
    for l in (0,1):
      x=h
      if m: x=x.replace(mv,mv[:-1]+' throw();')
      if l: x=x.replace(ln,ln[:-1]+' throw();')
      if not my: x=x.replace('return m_r < BUF ? u.b : u.p;','return BUF <= m_r ? u.p : u.b;')
      HH['%d%d%d'%(my,m,l)]=x
TT={'d':cur,'1':'{ int k = n1 - n2; return k == 0 ? 0 : n1 < n2 ? -1 : 1; }','2':'{ u32 k = n1 - n2; return k == 0 ? 0 : n1 < n2 ? -1 : 1; }'}
CC={'0':C0,'1':'if (n >= n1 || n2 <= n)','2':'if (n1 <= n || n >= n2)','3':'if (n >= n1 || n >= n2)'}
DV={'2':DD,'1':'Bs<E> s1, s2; u32 n1 = l1 - f1; u32 n2 = l2 - f2;','3':'Bs<E> s1; u32 n1 = l1 - f1; Bs<E> s2; u32 n2 = l2 - f2;'}
LL={'0':L0,'1':'return n2 > n1 ? -1 : n2 != n1;'}
J=[(b.replace(cur,t).replace(DD,d).replace(L0,l).replace(C0,c).replace(inc,x),'_'.join((hn,tn,dn,l_,cn))) for (hn,x),(tn,t),(dn,d),(l_,l),(cn,c) in itertools.product(HH.items(),TT.items(),DV.items(),LL.items(),CC.items())]
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z8.cpp','w').write(J[r[0][2]][0])
