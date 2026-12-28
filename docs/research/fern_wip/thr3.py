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
rx=re.compile(r'(\b~?\w+\([^(){};]*\)(?: const)?)(\s*__asm__\("[^"]*"\);|;(?<=fn_\w{8}\(\);)|;)')
HD={m.group(1):m.group(0) for m in re.finditer(r'extern "C" [^;{}]*?(fn_\w{8})\([^;{}]*\);',open('include/wkc2.h').read())}
def vs(t):
  for f in set(re.findall(r'\b(fn_\w{8})\(',t)):
    if f in HD and not re.search(r'extern "C"[^;]*'+f,t):
      d=HD[f].replace(f,'tq'+f[3:]).rstrip(';')+' __asm__("%s");'%f; k=t.index('\n',t.rindex('#include')) if '#include' in t else 0
      t=t[:k]+'\n'+d+t[k:].replace(f+'(','tq'+f[3:]+'(')
  M=[m for m in rx.finditer(t) if 'operator' not in m.group(0) and ('__asm__' in m.group(2) or re.search(r'(?:extern|\n)[^;{}()]*$',t[max(0,m.start()-80):m.start()]))]
  o=[]
  def ap(ms):
    x=t
    for m in reversed(ms): x=x[:m.end(1)]+' throw()'+x[m.end(1):]
    return x
  if M: o.append(('all',ap(M)))
  if len(M)>1: o+=[(m.group(1)[-60:],ap([m])) for m in M]
  return o
J=[]
for a,s,p,fl in L[int(os.environ.get("K","0"))::4]:
  t=open(p).read(); m=re.findall(r'// as \.?(\S+) (\w{8})',t); y=[x for x,z in m if z==a]
  if not y: continue
  for n,x in vs(t): J.append((a,s,y[0],n,x,fl or ['-O2']))
print(len(L),len(J)); C=[0]
def one(j):
  if time.time()-T0>float(os.environ.get("SECS","105")): return None
  a,s,y,n,x,fl=j; C[0]+=1
  try: r=compf(y,20000+C[0],x,fl); q=bat.sc(bat.target(a),r[1])
  except Exception as e: return None
  if q<s:
    open(S+'/th_%s.cpp'%a,'w').write(x)
    return (q,s,a,n)
with ThreadPoolExecutor(6) as ex: R=[r for r in ex.map(one,J) if r]
print(C[0]); print(sorted(R)[:30])
