# tg.py ADDR.. : target listing with bl targets filled in
import os,sys,struct,re; sys.path.insert(0,os.environ['S']); sys.path.insert(0,'tools')
import bat
from classgen import *
o=Original(); fs=load_functions(); fs=fs if isinstance(fs,dict) else dict(fs)
for s in sys.argv[1:]:
  a=int(s,16); n=fs[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n); c=o.read(a,n); R=[]
  for i in range(0,n,4):
    w=struct.unpack_from('>I',c,i)[0]
    if w>>26==18 and w&1: d=w&0x3fffffc; d-=(d&0x2000000)<<1; R.append('%08x'%((a+i+d)&0xffffffff))
  T=bat.target(s); k=0; out=[]
  for l in T:
    if l.split()[0] in('bl','bl;') or l.strip()=='bl':
      l='bl '+(R[k] if k<len(R) else '?'); k+=1
    if re.match(r'(std|ld) r\d+,\d+\(r1\)$',l) or l.startswith(('mflr','mtlr')): continue
    out.append(l)
  print(s,n,' ; '.join(out))
