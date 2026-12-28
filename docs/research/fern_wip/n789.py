import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); src=open(S+'/n787.py').read().split('J=[]')[0]; exec(src)
def T1(o,w,n,x):
  h=W2(w,0)
  if x=='c': h=h.replace('  Bs(u32 n, E c) { tidy(); assigng','  Bs(u32 n, E c) { T::tidy(this, false, 0); if (n == (u32)-2) tidy(); assigng')
  t=AI(ch('a','1','0',o,n)).replace('#include "wkc2_xstring.h"',h)
  if o in 'mM': t=t.replace('defined(XS_TIDY_CALL) && !defined(XS_DTK)','defined(XS_TIDY_CALL) && !defined(XS_DTIN) && !defined(XS_DTK)')
  return t
J=[(T1(o,w,n,x),'%s%d/%d%s'%(o,w,n,x)) for o in 'jm' for x in ('','c') for w,ns in ((90,range(20,150,20)),(40,range(210,270,10)),(20,range(260,350,10)),(12,range(310,360,8))) for n in ns]
r=run(A,SY,J,['-O2']); print([x[:2] for x in r][:20]); open(S+'/ng2.cpp','w').write(J[r[0][2]][0])
