import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0104f17c'; sy='_Z11fn_%sPK11Co_%sPKcS3_S3_S3_'%(a,a)
b=open(S+'/z_%s.cpp'%a).read(); h=open('include/wkc2_xstring.h').read()
i0=b.index('#include "wkc2_xstring.h"')
TA={'0':None,'a':'{ u32 k = n1 - n2; return k == 0 ? 0 : n2 > n1 ? -1 : 1; }','b':'{ if (n2 == n1) return 0; return n2 > n1 ? -1 : 1; }','c':'{ return n2 == n1 ? 0 : n2 > n1 ? -1 : 1; }','d':'{ u32 k = n2 - n1; return k == 0 ? 0 : n2 > n1 ? -1 : 1; }','e':'{ return n1 < n2 ? -1 : n1 != n2; }','f':'{ return n2 > n1 ? -1 : n2 != n1; }'}
LL={'0':None,'a':'return n2 > n1 ? -1 : n2 != n1;'}
MV={'0':h,'t':h.replace('extern "C" char* fn_00b9148c(char* d, const char* s, u32 n);','extern "C" char* fn_00b9148c(char* d, const char* s, u32 n) throw();'),
 'v':h.replace('T::mov(my() + off, my() + off + n, k - n);','E* d_ = my() + off; T::mov(d_, d_ + n, k - n);')}
MV['tv']=MV['t'].replace('T::mov(my() + off, my() + off + n, k - n);','E* d_ = my() + off; T::mov(d_, d_ + n, k - n);')
cur=re.search(r'#define TAIL (.*)',b).group(1)
J=[]
for (tn,t),(ln,l),(mn,m),sl in itertools.product(TA.items(),LL.items(),MV.items(),(0,1)):
  x=b
  if t: x=x.replace(cur,t)
  if l: x=x.replace('return n1 < n2 ? -1 : n1 != n2;',l)
  if not sl: x=x.replace('sl_(const char*) throw()','sl_(const char*)')
  x=x.replace('#include "wkc2_xstring.h"',m); J.append((x,tn+ln+mn+str(sl)))
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z3.cpp','w').write(J[r[0][2]][0])
