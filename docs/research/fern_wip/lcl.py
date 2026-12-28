# lcl.py ADDR... : callees called without a nop after the bl (same original file)
import sys
from common import *
o=Original(); F=load_functions()
import struct
for s in sys.argv[1:]:
  a=int(s,16); n=F[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n); b=o.read(a,n); w=struct.unpack('>%dI'%(n//4),b); R=[]
  for i,x in enumerate(w):
    if x>>26==18 and x&3==1:
      d=x&0x3fffffc; d-= (d&0x2000000)<<1
      if i+1>=len(w) or w[i+1] not in (0x60000000,0xe8410028): R.append('%08x'%(a+4*i+d))
  print(s,sorted(set(R)))
