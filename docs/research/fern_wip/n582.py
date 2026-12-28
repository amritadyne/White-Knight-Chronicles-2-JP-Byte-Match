import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n581 import *
b={x[1]:x[0] for x in J}['01000u']; from dual_c import comp
def pad(k): return b.replace('  char f[5]','  { int q_ = sp; %s }\n  char f[5]'%' '.join('q_ += q_ * %d;'%(i+3) for i in range(k))).replace('  char f[] =','  { int q_ = sp; %s }\n  char f[] ='%' '.join('q_ += q_ * %d;'%(i+3) for i in range(k)))
import bat; print('T',len(bat.target(a)))
for k in (0,20,50,100,150,200,300,400,600,900):
  o=comp(sy,pad(k),['-O2']); r=run(a,sy,[(pad(k),'x')],['-O2'])[0][0]
  print(k,len(o),r,sum(x.startswith('bl') for x in o))
