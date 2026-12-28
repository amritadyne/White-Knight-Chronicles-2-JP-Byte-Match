import os,re,sys,glob; from swd import *; import bat
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; D={l.strip() for l in open(S+'/m_now.txt')}|{l.split()[0] for l in open(S+'/qsyms.txt')}
L={}
for l in open(S+'/best.txt'):
  r=l.split()
  if r[0] in D or not 0<int(r[1])<=6: continue
  p=S+'/best/%s.cpp'%r[0]
  if os.path.exists(p): L[r[0]]=(int(r[1]),p,r[3:] or ['-O2'])
print(len(L),flush=True); C=[0]
def cnt(t,n,top):
  d='\n'+' '.join('extern int zq%d;'%q for q in range(n))
  if top: k=t.index('\n',t.rindex('#include')) if '#include' in t else 0
  else:
    c=t.rstrip(); 
    if c.split('\n')[-1].startswith('// as'): c=c[:c.rindex('\n')]
    k=c.rindex('\n')
  return t[:k]+d+t[k:]
def one(j):
  a,s,y,n,x,fl=j; C[0]+=1
  try: r=compf(y,40000+C[0],x,fl); q=bat.sc(bat.target(a),r[1])
  except Exception: return None
  return (q,s,a,n,x)
for a,(s,p,fl) in sorted(L.items(),key=lambda z:z[1][0]):
  t=open(p).read(); y=[x for x,z in re.findall(r'// as \.?(\S+) (\w{8})',t) if z==a]
  if not y: continue
  J=[(a,s,y[0],'%d%s'%(n,'t' if tp else 'e'),cnt(t,n,tp),fl) for n in range(1,49) for tp in (0,1)]
  with ThreadPoolExecutor(2) as ex: R=sorted((r for r in ex.map(one,J) if r),key=lambda r:r[0])
  if R and R[0][0]<s:
    print(a,s,'->',R[0][0],R[0][3],flush=True); open(S+'/sw_%s.cpp'%a,'w').write(R[0][4])
print('done',flush=True)
