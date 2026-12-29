import sys,re,itertools,random; sys.path.insert(0,'build/heron'); from nsc import *
from concurrent.futures import ThreadPoolExecutor
s=open('build/heron/uk/000e9090.cpp').read()
a=s.index('static inline void fin('); 
s0=s[:s.index('static inline void fi2')]+s[s.index('static inline bool bad'):]
i=s0.index('static inline s64 run'); 
body=s0[i:]
body=body.replace('static inline s64 run','static inline %RT run').replace('int r = s->e;','%R r = s->e;').replace('int x = ','%X x = ').replace('{ return s->e = x0; }','{ %A }').replace('{ return s->e = x; }','{ %B }').replace('return s->e = 0;','{ %C }').replace('if (UL(r == 0)) return s->e;','if (UL(r == 0)) %D').replace('return r;','%E',1).replace('& 1))) return s->e;','& 1))) %F')
j=body.index('static inline void fin('); body=body[:j]+'static inline void fin(S* s, %P r) { %G }\nextern "C" void fn_000e9090(S* s) { %H }'
s0=s0[:i]
O={'RT':['int','s64','u32','long long'],'R':['int','s64','const int'],'X':['int','s64'],'A':['return s->e = x0;','s->e = x0; return x0;','s->e = x0; return s->e;','int y = x0; s->e = y; return y;','int y = s->e = x0; return y;'],
'B':['return s->e = x;','s->e = x; return x;','s->e = x; return s->e;'],'C':['return s->e = 0;','s->e = 0; return 0;','s->e = 0; return s->e;','s->e = 0; break;'],'D':['return s->e;','return r;','return 0;'],'E':['return r;','return s->e;'],'F':['return s->e;','{ int y = s->e; return y; }'],
'P':['int','s64'],'G':['if (r < 0 && r != -5) fn_000e6cdc(s->f, r); else s->e = 0;','int q = r; if (r < 0 && q != -5) fn_000e6cdc(s->f, q); else s->e = 0;','if (r < 0) { int q = r; if (q != -5) { fn_000e6cdc(s->f, q); return; } } s->e = 0;','if (bad(r)) fn_000e6cdc(s->f, r); else s->e = 0;','if (r >= 0 || r == -5) s->e = 0; else fn_000e6cdc(s->f, r);','s64 q = r; if (r < 0 && q != -5) fn_000e6cdc(s->f, q); else s->e = 0;'],
'H':['fin(s, run(s));','int r = run(s); fin(s, r);','s64 r = run(s); fin(s, r);','int r = run(s); int q = r; if (r < 0 && q != -5) fn_000e6cdc(s->f, q); else s->e = 0;','int q = run(s); if (q < 0 && q != -5) fn_000e6cdc(s->f, q); else s->e = 0;']}
def mk(c):
  t=body
  for k in sorted(O,key=lambda x:-len(x)): t=re.sub('%'+k+r'(?![A-Z])',lambda m:O[k][c[k]],t)
  return s0+t
c={k:0 for k in O}; c['RT']=1
cur=ns(mk(c)); print(cur); best=cur; seen={}
import time; T=time.time()
def sc(d):
  k=tuple(sorted(d.items()))
  if k not in seen: seen[k]=ns(mk(d))
  return seen[k]
with ThreadPoolExecutor(3) as ex:
  while time.time()-T<900:
    C=[{**c,k:v} for k in O for v in range(len(O[k])) if v!=c[k]]
    random.shuffle(C)
    R=[]
    for q in range(0,len(C),6):
      R+=zip(ex.map(sc,C[q:q+6]),C[q:q+6])
      if time.time()-T>900: break
    m=min(R,key=lambda x:x[0])
    if m[0]<cur: c=m[1]; cur=m[0]
    else:
      c={k:random.randrange(len(O[k])) for k in O}; cur=sc(c)
    if cur<best: best=cur; print(best,{k:O[k][c[k]] for k in c},flush=True); open('/tmp/claude-0/s/9090c.cpp','w').write(mk(c))
