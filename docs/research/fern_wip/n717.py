import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *; import n715, dsq
C='T::tidy(this, false, 0); assigng'; J=[]
h=open('include/wkc2_xstring.h').read(); assert C in h
V={'0':C,'1':'tidyt(); assigng','2':'tidyt(false, 0); assigng','3':'Tr<E>::tidy(this, 0, 0); assigng','4':'u32 z = 0; T::tidy(this, false, z); assigng','5':'T::tidy(this, false, 0); if (0) this->m_n = 0; assigng','6':'tidyn(); assigng'}
X='  void tidyt(bool built = false, u32 n = 0) { T::tidy(this, built, n); }\n  void tidyn(bool built = false, u32 n = 0) throw() __asm__("fn_010579a4");\n'
for l in ('7','0'):
 for k,c in V.items():
  for m in (0,1,2,3,4,6):
   for n in (0,1,2,3):
    def gf(t):
      q='  int an = -2;\n'; return EQE+t.replace(F1,D*n+L1s[l]).replace(q,q+D*m)
    t,sy=mk('0104e458','char',opt=Bo+'2\n#define XS_TIDY_CALL\n',gf=gf)
    J.append((t.replace('#include "wkc2_xstring.h"',h.replace(C,c).replace('  Bs& assigng(',X+'  Bs& assigng(',1)),l+k+'_%d%d'%(m,n)))
r=run('0104e458',sy,J,['-O2']); b={}
for s,n,i in r: b.setdefault(n[:2],(s,n))
print(b); i=[i for s,n,i in r if n[0]=='7'][0]; open(S+'/y7.cpp','w').write(J[i][0])
