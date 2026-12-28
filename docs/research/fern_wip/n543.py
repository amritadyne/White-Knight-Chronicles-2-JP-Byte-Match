import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; from hv import *
S='/tmp/claude-0/s/551377546439/scratchpad'; print(cpyname())
t=open('docs/research/hk_leads/s_rep.cpp').read()
for a,E,W,sy in (('0102cd04','u16','Ws','_ZN2BsItE8replacedEjjPKtj'),('0104b044','char','Ns','_ZN2BsIcE8replacedEjjPKcj')):
  x=t.replace('@A',a)
  if E=='char': x=x.replace('Ws& Ws::','Bs<char>& Bs<char>::').replace('const u16* q','const char* q')
  J=[]
  for td in ('','#define XS_TIDY_CALL\n'):
    for y,n in hv(x): J.append((y.replace('#include "wkc2.h"\n','#include "wkc2.h"\n'+td),n+('T' if td else '')))
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:10]); open(S+'/rep_%s.cpp'%a,'w').write(J[r[0][2]][0])
