# usr.py [LO-HI] CALLEE.. : open functions that call any of these (size, address, how many calls)
import sys,struct,os,glob,re; sys.path.insert(0,'tools')
from classgen import *
S=os.environ['S']; A=sys.argv[1:]; lo,hi=0,1<<32
if '-' in A[0]: lo,hi=[int(x,16) for x in A.pop(0).split('-')]
T={int(x,16) for x in A}
done={l.strip() for l in open(S+'/m_now.txt')}|{m for f in glob.glob(S+'/gm/*') for m in re.findall(r'// as \S+ (\w{8})',open(f).read())}
o=Original(); fs=load_functions(); fs=fs if isinstance(fs,dict) else dict(fs); R=[]
for a in sorted(fs):
  if not lo<=a<hi or '%08x'%a in done: continue
  n=fs[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n)
  try: c=o.read(a,n)
  except Exception: continue
  k=0
  for i in range(0,n-3,4):
    w=struct.unpack_from('>I',c,i)[0]
    if w>>26==18 and w&1:
      d=w&0x3fffffc; d-=(d&0x2000000)<<1; k+=((a+i+d)&0xffffffff) in T
  if k: R.append((n,'%08x'%a,k))
R.sort(); print(len(R),' '.join('%s:%d:%d'%(a,n,k) for n,a,k in R))
