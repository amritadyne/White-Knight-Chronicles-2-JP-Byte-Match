import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n781 import *
hd=open('include/wkc2_xstring.h').read(); a='  void tidy(bool built = false, u32 n = 0) {\n'; assert a in hd
def W2(w,ai): 
  h=hd.replace(a,a+'    u32 q_ = n; '+''.join('q_ = q_ * %d + 1; '%(i+3) for i in range(w))+'\n')
  return h
OQ['M']=O2+'#define XS_DTIN\n#define XS_TIDY_CALL\n'; OQ['m']=OO+'#define XS_DTIN\n#define XS_TIDY_CALL\n'; OQ['j']=OO+'#define XS_DTJ\n#define XS_TIDY_CALL\n'
h0=hd
J=[]
for o in 'mMjJkK':
 for w in (0,3,7,12,20):
  for n in range(290,430,7): 
    t=AI(ch('a','1','0',o,n)).replace('#include "wkc2_xstring.h"',W2(w,0))
    if o in 'mM': t=t.replace('defined(XS_TIDY_CALL) && !defined(XS_DTK)','defined(XS_TIDY_CALL) && !defined(XS_DTIN) && !defined(XS_DTK)')
    J.append((t,'%s%d/%d'%(o,w,n)))
r=run(A,SY,J,['-O2']); print([x[:2] for x in r][:20]); open(S+'/ng2.cpp','w').write(J[r[0][2]][0])
b={}
for x in r: w=x[1].split('/')[0]; b.setdefault(w,x[:2])
print(b)
