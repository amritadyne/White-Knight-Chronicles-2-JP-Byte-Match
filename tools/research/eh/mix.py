# mix.py MIN MAX SECS [ADDR...]: random search mixing unions, const-ref stores, statement moves, type changes
import sys,re,os,glob,time,random
sys.path.insert(0,'tools/research/eh'); import thr
exec(open('tools/research/eh/uni2.py').read().split("def one(ad)")[0].replace("sys.argv[3:]","sys.argv[4:]"))
SECS=float(sys.argv[3]); W=int(os.environ.get('W','3'))
H='template <class T, class U> static inline void stc_(T& d, const U& v) { d = (T)v; }\n'
A=re.compile(r'(?<=[;{}]) ([\w.\->\[\]]+) = (-?[\d.]+f?|\w+);')
def runs(s,i0):
  # runs of simple statements
  R=[]
  for m in re.finditer(r'(?:(?<=[;{}]) [^;{}]+;)+',s[i0:]):
    t=m.group(0); st=[x+';' for x in t.split(';')[:-1]]
    st=[x for x in st if x.strip()!=';']
    if len(st)>1: R.append((i0+m.start(),i0+m.end(),st))
  return R
SW={'u8':['bool','char','s8'],'bool':['u8','char'],'u16':['s16'],'s16':['u16'],'u32':['int','void*'],'int':['u32'],'s8':['char','u8'],'char':['s8','u8'],'void*':['u32']}
def mut(s):
  i0=s.index('#include "wkc2.h"'); r=random.random()
  if 'fexceptions' in s[:300] and random.random()<.2:
    T=thr.toks(s)
    if T: return thr.flip(s,random.randrange(len(T)))
  if r<.4:
    R=[x for x in runs(s,i0) if '//' not in s[x[0]:x[1]]]
    if not R: return s
    a,b,st=random.choice(R); st=list(st)
    k=random.randrange(len(st)); x=st.pop(k); 
    if random.random()<.6: k2=max(0,min(len(st),k+random.choice((-1,1,-2,2))))
    else: k2=random.randrange(len(st)+1)
    st.insert(k2,x); return s[:a]+''.join(st)+s[b:]
  if r<.65:
    us=list(re.finditer(r'union \{ ([^{};]+;) char u\d+_\d+(?:_\d+)?; \};',s))
    if us and random.random()<.3:
      m=random.choice(us); return s[:m.start()]+m[1]+s[m.end():]
    f=fields(s)
    f=[x for x in f if not re.match(r'char',x[2])]
    if not f: return s
    a,b,t,n=random.choice(f); u=random.randrange(10**6)
    return s[:a]+' '.join('union { %s %s; char u%d_%d; };'%(t,x.strip(),u,i) for i,x in enumerate(n.split(',')))+s[b:]
  if r<.8:
    ms=list(A.finditer(s,i0))
    if not ms: return s
    m=random.choice(ms)
    if m[1].isidentifier() and m[1] in ('int',): return s
    if 'stc_(T' not in s: 
      j=s.index('\n',i0)+1; return s[:j]+H+s[j:m.start()]+' stc_(%s, %s);'%(m[1],m[2])+s[m.end():]
    return s[:m.start()]+' stc_(%s, %s);'%(m[1],m[2])+s[m.end():]
  ms=list(re.finditer(r'(?<=[{; (,])(u8|bool|u16|s16|u32|int|s8|char|void\*) (?=\w)',s[i0:]))
  if not ms: return s
  m=random.choice(ms); return s[:i0+m.start(1)]+random.choice(SW[m[1]])+s[i0+m.end(1):]
if os.environ.get('NS'):
  from nsc import ns as sc
_mut=mut
def mut(s):
  # never let a mutation touch the helper itself
  v=_mut(s)
  if 'stc_(T' in v and H.strip().split(' {')[1] not in v: return s
  return v
def one(ad):
  if ad in mt: return
  fn='build/uk/%s.cpp'%ad
  try:
    s=open(fn).read(); b0=best=sc(s)
    if not MIN<=b0<=MAX: return
    random.seed(ad+str(time.time())+str(id(s))); t0=time.time(); cur=s; bs=s; n=0
    while time.time()-t0<SECS and best:
      v=cur
      for _ in range(random.choice((1,1,1,2,2,3))): v=mut(v)
      if v==cur: n+=1; 
      if n>3000: break
      x=sc(v); n+=1
      if x<=best:
        if x<best: bs=v; t0=max(t0,time.time()-SECS*.6)
        best=x; cur=v
    if best<b0 and best<sc(open(fn).read()): open(fn,'w').write(bs); print(ad,b0,best,n,flush=True)
  except Exception as e: print(ad,'err',repr(e)[:80],flush=True)
if __name__=='__main__':
  if os.environ.get('CH'): ads=ads*int(os.environ['CH'])
  with ThreadPoolExecutor(W) as ex: list(ex.map(one,ads))
  print('done',flush=True)
