# tv.py VALUE: functions whose TOC load gives VALUE (reg, offset, matched?)
import os
import sys,struct
from classgen import *
o=Original(); fs=dict(load_functions()) if not isinstance(load_functions(),dict) else load_functions(); T=toc_bases(o); import bisect
K=sorted(T); W=int(sys.argv[1],16); M={}
for f in ('/home/user/land/config/symbols.txt',os.environ['S']+'/qsyms.txt'):
  for l in open(f):
    p=l.split()
    if len(p)>1: M[p[0]]=p[1].split(':')[0]
for a,n in sorted(fs.items()):
  if not 0xc80000<=a<0x1016000: continue
  n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n); c=Counter(t for k,t in T.items() if abs(k-a)<0x8000) if 0 else None
  i=bisect.bisect(K,a); L=[T[k] for k in K[max(0,i-3):i+3]]; t=max(set(L),key=L.count); code=o.read(a,n)
  for i in range(0,n,4):
    w=struct.unpack_from('>I',code,i)[0]
    if (w>>16)&0xfc1f==0x8002:
      off=(w&0xffff)-((w&0x8000)<<1)
      try: v=struct.unpack('>I',o.read(t+off,4))[0]
      except Exception: continue
      if v==W: print('%08x %x/%x r%d %s'%(a,i,n,(w>>21)&31,M.get('%08x'%a,'-')))
