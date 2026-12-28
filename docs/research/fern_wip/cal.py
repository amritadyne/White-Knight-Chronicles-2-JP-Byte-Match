# cal.py ADDR...: bl targets in order
import sys,struct; sys.path.insert(0,'tools')
from classgen import *
o=Original(); fs=load_functions(); fs=fs if isinstance(fs,dict) else dict(fs)
for s in sys.argv[1:]:
  a=int(s,16); n=fs[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n); c=o.read(a,n); R=[]
  for i in range(0,n,4):
    w=struct.unpack_from('>I',c,i)[0]
    if w>>26==18 and w&1: d=w&0x3fffffc; d-=(d&0x2000000)<<1; R.append('%08x'%((a+i+d)&0xffffffff))
  print(s,' '.join(R))
