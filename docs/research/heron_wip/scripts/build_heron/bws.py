# bws.py MIN MAX SECS [ADDR...]: wrap conditions in an inline bool identity function (predicate methods of the original decide the branch prediction)
import sys,os,glob,re,random,time,subprocess
sys.path.insert(0,'build/heron'); from nsc import ns
from concurrent.futures import ThreadPoolExecutor
lo,hi,SEC=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); W=sys.argv[4:]
LOG='/tmp/claude-0/bws2.log'
mt=set(open('/tmp/claude-0/s/mt').read().split())
done=lambda a: os.path.exists('build/try/ti/done/%s.cpp'%a)
seen=set(x.split()[0] for x in open(LOG)) if os.path.exists(LOG) and not W else set()
H='static inline bool bw_(bool x) { return x; }\n'
def match(b,i):
  d=0
  while i<len(b):
    if b[i]=='(': d+=1
    elif b[i]==')':
      d-=1
      if d==0: return i
    elif b[i]=='"':
      i+=1
      while b[i]!='"': i+=2 if b[i]=='\\' else 1
    i+=1
  return -1
def conds(b):
  R=[]
  for m in re.finditer(r'\b(?:if|while) \(',b):
    a=m.end(); e=match(b,m.end()-1)
    if e<0: continue
    R.append((a,e))
    d=0; k=a; last=a; parts=[]
    while k<e:
      if b[k] in '([': d+=1
      elif b[k] in ')]': d-=1
      elif d==0 and b[k:k+2] in ('&&','||'): parts.append((last,k)); last=k+2; k+=1
      k+=1
    if parts: parts.append((last,e)); R+=parts
  for m in re.finditer(r'\bfor \(([^;(){}]*); ([^;]+); ',b): R.append((m.start(2),m.end(2)))
  return [r for r in R if 'bw_(' not in b[r[0]:r[1]] and not re.fullmatch(r'\s*\w+\s*|\s*',b[r[0]:r[1]]) and re.search(r'==|!=|<|>|&|!|\(',b[r[0]:r[1]])]
def other(b,eh):
  # void callees that return a value; throw() specifications
  R=[]
  for m in re.finditer(r'\bvoid (?=(?:fn_|stub_)[0-9a-f]{8}\()',b):
    n=b[m.end():m.end()+20].split('(')[0]
    if b.count(n+'(')>1 and not n.endswith(AD[0]): R.append([(m.start(),4,'int',0,0)])
  if eh:
    for m in re.finditer(r'\b(fn_[0-9a-f]{8})(\((?:[^(){};]|\([^()]*\))*\))( throw\(\))?(?=;| __asm__)',b):
      if re.search(r'\w[\w\s*&<>]*$',b[max(0,m.start()-30):m.start()]) and not re.search(r'(return|=|\(|,|;|\})\s*$',b[max(0,m.start()-30):m.start()]):
        R.append([(m.end(2),len(m[3] or ''),'' if m[3] else ' throw()',0,0)])
  return R
AD=['']
def app(b,C,S):
  ops=[]
  for k in S:
    if isinstance(C[k],tuple): a,e=C[k]; ops+=[(a,0,'bw_(',1,-e),(e,0,')',0,-a)]
    else: ops+=C[k]
  o=b
  for p,l,t,_,_ in sorted(ops,key=lambda x:(x[0],x[3],x[4]),reverse=True): o=o[:p]+t+o[p+l:]
  return o
def one(ad):
  f='build/heron/uk/%s.cpp'%ad
  s=open(f).read(); base=ns(s)
  if not lo<=base<=hi: return ad,base,base,0
  i=s.index('#include "wkc2.h"')+len('#include "wkc2.h"'); hd,b=s[:i]+'\n',s[i:]
  if 'bw_' not in b: hd+=H
  AD[0]=ad; C=conds(b)+other(b,'-fexceptions' in hd and '-fno-exceptions' not in hd); n=len(C)
  if not n: return ad,base,base,0
  cur=frozenset(); best=base; t0=time.time(); tried={cur}; c=0
  tx=lambda S:hd+app(b,C,S)
  with ThreadPoolExecutor(3) as ex:
    while time.time()-t0<SEC and best:
      Q=[cur^{k} for k in range(n) if cur^{k} not in tried]
      if not Q:
        Q=[]
        for _ in range(60):
          S=cur
          for _ in range(random.choice((2,2,3))): S=S^{random.randrange(n)}
          if S not in tried and S not in Q: Q.append(S)
        if not Q: break
        Q=Q[:24]
      tried|=set(Q); c+=len(Q)
      R=list(ex.map(lambda S:ns(tx(S)),Q)); m=min(R)
      if m<best or (m==best and random.random()<.0): best=m; cur=Q[R.index(m)]
      elif len(tried)>n*3+60: break
  if best<base:
    open(f,'w').write(tx(cur))
    if best==0: subprocess.run(['bash','/tmp/claude-0/fx.sh',ad],stdout=subprocess.DEVNULL)
  return ad,base,best,c
L=W or sorted(os.path.basename(p)[:8] for p in glob.glob('build/heron/uk/*.cpp'))
out=open(LOG,'a')
for ad in L:
  if ad in mt or done(ad) or ad in seen: continue
  try: r=one(ad)
  except Exception as e: r=(ad,'err',str(e)[:60],0)
  out.write(' '.join(map(str,r))+'\n'); out.flush()
  if W: print(*r)
