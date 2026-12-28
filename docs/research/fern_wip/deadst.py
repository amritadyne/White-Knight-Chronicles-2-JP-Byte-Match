"""dead statements shift GCC's value numbering (operand and comparison order).
deadst.py SECS K/N [ADDR=FILE:SYMBOL:FLAGS ...]  default: the near-misses of best.txt up to MAX (12); hits: $S/ds_ADDR.cpp"""
import os,re,sys,time; S=os.environ['S']; sys.path.insert(0,S)
from swd import *; import bat
from concurrent.futures import ThreadPoolExecutor
def spots(t,sym):
  "statement boundaries of the last function body before // as (the target is normally last); falls back to every body"
  o=[];d=0;b=0;i=0;st=[];cm=re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',re.S)
  n=len(t)
  while i<n:
    m=cm.match(t,i)
    if m: i=m.end(); continue
    c=t[i]
    if c=='#' and (i==0 or t[i-1]=='\n'):
      while i<n and t[i]!='\n': i+= 2 if t[i]=='\\' else 1
      continue
    if c=='(': d+=1
    elif c==')': d-=1
    elif c=='{':
      p=t[:i].rstrip(); fn=(p.endswith(')') or p.endswith('const') or p.endswith('do') or p.endswith('else') or p.endswith('throw()')) and not re.search(r'=\s*$',p)
      inb=bool(st and st[-1]); st.append((fn and d==0) or (inb and p[-1:] in ';{}' and d==0))
      if st[-1]: o.append(i+1)
    elif c=='}':
      if st: st.pop()
      if st and st[-1] and d==0: o.append(i+1)
    elif c==';' and d==0 and st and st[-1]: o.append(i+1)
    i+=1
  return o
KIND=['{ int k_ = zz_dead; k_++; }','{ int k_ = zz_dead + zz_dead2; k_++; }','if (0) zz_dead = 1;']
CN=(1,2,3,5,8)
def variants(t,sym,cap=400):
  h='extern int zz_dead, zz_dead2;\n'; j=t.index('\n',t.rindex('#include'))+1 if '#include' in t else 0
  sp=[x for x in spots(t,sym) if x>=j]
  e=re.search(r'// as',t); sp=[x for x in sp if not e or x<e.start()][-int(os.environ.get('SP','40')):]
  for k in KIND:
    for c in CN:
      for x in sp: yield t[:j]+h+t[j:x]+' '+' '.join([k]*c)+t[x:],'%d@%d/%d'%(c,x,KIND.index(k))
def one(j):
  a,y,x,n,fl,q=j
  try: r=compf(y,70000+q,x,fl); return (bat.sc(bat.target(a),r[1]),n,x)
  except Exception: return None
if __name__=='__main__':
  T0=time.time(); SECS=float(sys.argv[1]); K,N=map(int,sys.argv[2].split('/')); L=[]
  D={l.strip() for l in open(S+'/m_now.txt')}|{l.split()[0] for l in open(S+'/qsyms.txt')}
  if len(sys.argv)>3:
    for z in sys.argv[3:]:
      a,r=z.split('=',1); f,fl=(r.split(':',1)+['-O2'])[:2]; L.append((0,a,f,fl.split()))
  else:
    for l in open(S+'/best.txt'):
      r=l.split()
      if r[0] in D or not 0<int(r[1])<=int(os.environ.get('MAX','12')): continue
      p=S+'/best/%s.cpp'%r[0]
      if os.path.exists(p): L.append((int(r[1]),r[0],p,r[3:] or ['-O2']))
    L.sort()
  L=L[K::N]; print(len(L),flush=True); q=K*100000
  for s,a,p,fl in L:
    if time.time()-T0>SECS: break
    t=open(p).read(); y=[x for x,z in re.findall(r'// as \.?(\S+) (\w{8})',t) if z==a]
    y=y or ([os.environ['SYM']] if 'SYM' in os.environ else [])
    if not y: print(a,'no sym'); continue
    J=[]
    for x,n in variants(t,y[0]): q+=1; J.append((a,y[0],x,n,fl,q))
    q+=1; b=one((a,y[0],t,'base',fl,q)); b=b[0] if b else 9999
    with ThreadPoolExecutor(2) as ex: R=sorted((r for r in ex.map(one,J) if r),key=lambda r:r[0])
    if R and R[0][0]<b: print(a,b,'->',R[0][0],R[0][1],len(J),flush=True); open(S+'/ds_%s.cpp'%a,'w').write(R[0][2])
    elif len(L)<9: print(a,b,len(J),len(R))
  print('done',int(time.time()-T0),flush=True)
