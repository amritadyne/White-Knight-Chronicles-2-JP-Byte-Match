"sweep: declare callees throw() (all, each alone) over kept near-misses"
import os,re,sys,time; from swd import *; import bat
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; D={l.strip() for l in open(S+'/m_now.txt')}; T0=time.time()
L=[]
for l in open(S+'/best.txt'):
  r=l.split()
  if r[0] in D or not 0<int(r[1])<int(os.environ.get('MAX','40')): continue
  p=S+'/best/%s.cpp'%r[0]
  if not os.path.exists(p): continue
  L.append((r[0],int(r[1]),p,r[3:]))
rx=re.compile(r'((?:extern "C"[^;{}()]*?|\n\w[\w \*]*?)\b\w+\([^(){};]*\))(\s*(?:__asm__\("[^"]*"\))?;)')
def vs(t):
  M=[m for m in rx.finditer(t) if 'operator' not in m.group(0)]
  o=[]
  def ap(ms):
    x=t
    for m in reversed(ms): x=x[:m.end(1)]+' throw()'+x[m.end(1):]
    return x
  if M: o.append(('all',ap(M)))
  if len(M)>1: o+=[(m.group(1)[-60:],ap([m])) for m in M]
  return o
J=[]
for a,s,p,fl in L:
  t=open(p).read(); m=re.findall(r'// as \.?(\S+) (\w{8})',t); y=[x for x,z in m if z==a]
  if not y: continue
  for n,x in vs(t): J.append((a,s,y[0],n,x,fl or ['-O2']))
print(len(L),len(J)); C=[0]
def one(j):
  if time.time()-T0>105: return None
  a,s,y,n,x,fl=j; C[0]+=1
  try: r=compf(y,20000+C[0],x,fl); q=bat.sc(bat.target(a),r[1])
  except Exception as e: return None
  if q<s:
    open(S+'/th_%s.cpp'%a,'w').write(x)
    return (q,s,a,n)
with ThreadPoolExecutor(6) as ex: R=[r for r in ex.map(one,J) if r]
print(C[0]); print(sorted(R)[:30])
