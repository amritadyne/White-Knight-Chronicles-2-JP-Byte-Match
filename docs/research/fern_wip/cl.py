import sys,struct,collections
from common import *
o=Original(); F=load_functions()
for s in sys.argv[1:]:
  a=int(s,16); n=F[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n); w=struct.unpack('>%dI'%(n//4),o.read(a,n)); R=[]
  ind=sum(1 for x in w if x==0x4e800421)
  for i,x in enumerate(w):
    if x>>26==18 and x&1:
      d=x&0x3fffffc; d-= (d&0x2000000)<<1; R.append('%08x'%(a+4*i+d))
  c=collections.OrderedDict()
  for r in R: c[r]=c.get(r,0)+1
  print(s,n,'ind',ind,' '.join(k+(':%d'%v if v>1 else '') for k,v in c.items()))
