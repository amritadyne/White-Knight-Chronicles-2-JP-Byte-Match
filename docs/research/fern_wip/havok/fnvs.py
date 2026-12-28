"""fnvs.py: for each open function (opn.txt) the strings it loads that also occur in momusdigital/fnv_decomp, with the reference function they occur in"""
import os,re,struct,sys,bisect; sys.path.insert(0,'tools')
from classgen import *
S=os.environ['S']; R='/home/user/momusdigital/fnv_decomp/src'
o=Original(); fs=load_functions(); T=toc_bases(o); fs=fs if isinstance(fs,dict) else dict(fs); K=sorted(T)
from collections import Counter
C={}
def near(a):
  i=bisect.bisect(K,a-0x8000); j=bisect.bisect(K,a+0x8000); return Counter(T[k] for k in K[i:j]).most_common(1)[0][0]
idx={}
for d,_,ff in os.walk(R):
  for f in ff:
    if not f.endswith('.cpp'): continue
    cur='?'
    for n,l in enumerate(open(d+'/'+f,errors='replace')):
      m=re.match(r'// @fnv (0x[0-9a-f]+)',l)
      if m: cur=m[1]
      m=re.match(r'// pdb: (\S+)',l)
      if m: cur=m[1]
      for s in re.findall(r'"((?:[^"\\]|\\.)*)"',l):
        if len(s)>3: idx.setdefault(s,set()).add((cur,f+':%d'%(n+1)))
for l in open(S+'/opn.txt'):
  p=l.split(); a=int(p[1],16); n=int(p[0],16)
  try: t=near(a)
  except Exception: continue
  code=o.read(a,n); seen=[]
  for i in range(0,n,4):
    w=struct.unpack_from('>I',code,i)[0]
    if (w>>16)&0xfc1f==0x8002:
      off=(w&0xffff)-((w&0x8000)<<1)
      try: v=struct.unpack('>I',o.read(t+off,4))[0]; d=o.read(v,200)
      except Exception: continue
      x=d.split(b'\0')[0]
      if len(x)>1 and all(31<c<127 for c in x):
        x=x.decode()
        if x not in seen: seen.append(x)
  hits=Counter()
  for x in seen:
    for h in idx.get(x,()): hits[h[0]+' '+h[1].split(':')[0]]+=1.0/len(idx[x])
  if seen: print(p[0],p[1],p[-1],'|',' ; '.join(s[:24] for s in seen[:4]),'|',' ; '.join('%s %.2f'%h for h in hits.most_common(2)))
