# tocs.py ADDR...: the TOC slots a function loads, with value, first word and any text there
import sys,struct; sys.path.insert(0,'tools')
from classgen import *
o=Original(); fs=load_functions(); T=toc_bases(o)
fs=fs if isinstance(fs,dict) else dict(fs)
def near(a):
  c=Counter(t for k,t in T.items() if abs(k-a)<0x8000); return c.most_common(1)[0][0]
for s in sys.argv[1:]:
  a=int(s,16); n=fs[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n); t=near(a); code=o.read(a,n); print('##',s,hex(t)); seen=set()
  for i in range(0,n,4):
    w=struct.unpack_from('>I',code,i)[0]
    if (w>>16)&0xfc1f==0x8002:
      off=(w&0xffff)-((w&0x8000)<<1); 
      if off in seen: continue
      seen.add(off); v=struct.unpack('>I',o.read(t+off,4))[0]
      try: d=o.read(v,48)
      except Exception: d=b''
      x=d.split(b'\0')[0]; print('%x r%d'%(i,(w>>21)&31),'%08x'%v, repr(x.decode())[:60] if len(x)>1 and all(31<c<127 or c==10 for c in x) else (d[:8].hex() if d else 'unmapped'))
