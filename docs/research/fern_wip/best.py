# collect the best source per unmatched address -> $S/best/ADDR.cpp, best.txt (score flags file)
import bat,os,glob,re
from concurrent.futures import ThreadPoolExecutor as E
S=os.environ['S']; os.makedirs(S+'/best',exist_ok=True)
L=set(open(S+'/m_now.txt').read().split())
for p in glob.glob(S+'/gm/*.cpp'):
  for a in re.findall(r'// as \S+ ([0-9a-f]{8})',open(p).read()): L.add(a)
A={}
for p in glob.glob(S+'/keep/*.cpp')+glob.glob(S+'/rtok/*.cpp')+glob.glob(S+'/ltok/*.cpp')+glob.glob(S+'/tym/*.cpp'):
  if 'bad_' in p: continue
  try: s=open(p).read()
  except Exception: continue
  m=re.search(r'// as \S+ ([0-9a-f]{8})',s)
  if not m or m[1] in L or not s.lstrip().startswith(('#include','//')): continue
  A.setdefault(m[1],{})[s]=p
def f(a):
  b=(999,'','')
  FF=(['-O3','-fno-strict-aliasing','-fno-exceptions'],) if a>='00c70000' else (['-O2'],['-O3']) 
  V=list(A[a])
  for fl in FF:
    try: r,_=bat.score(a,V,fl=fl)
    except Exception: continue
    m=min(r)
    if m<b[0]: b=(m,' '.join(fl),V[r.index(m)])
  if b[0]<999: open(S+'/best/%s.cpp'%a,'w').write(b[2])
  return a,b[0],b[1],A[a].get(b[2],'')
with E(4) as x: R=sorted(x.map(f,sorted(A)),key=lambda r:r[1])
open(S+'/best.txt','w').write('\n'.join('%s %d %s %s'%(a,n,os.path.basename(p),fl) for a,n,fl,p in R)+'\n')
print(len(R),[sum(1 for r in R if r[1]<=k) for k in (0,1,2,4,8,16)])
