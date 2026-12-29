# ty.py min max secs [ADDR...] : random hill-climb over member types of the structs in a draft
import sys
sys.path.insert(0,'build/heron')
import os,glob,subprocess,re,random,time
exec(open('/tmp/claude-0/h1516.py').read().split("def srch")[0])
lo,hi,SEC=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); W=sys.argv[4:]
LOG='/tmp/claude-0/'+('tyn.log' if os.environ.get('NS') else 'ty.log')+''
mt=set(open('/tmp/claude-0/s/mt').read().split()); done={os.path.basename(p)[:8] for p in glob.glob('build/try/ti/done/*.cpp')}
seen=set(x.split()[0] for x in open(LOG)) if os.path.exists(LOG) and not W else set()
L=W or sorted(os.path.basename(p)[:8] for p in glob.glob('build/heron/uk/*.cpp'))
P4=['u32','int','EN0','EN1','void*','struct PA0*','struct PB0*','u16*']; DOM={}
for x in P4+['s32','char*','u8*','u32*','int*']: DOM[x]=P4
for x in ('u8','bool','s8','char'): DOM[x]=['u8','bool','s8']
for x in ('u16','s16'): DOM[x]=['u16','s16']
D=re.compile(r'(?<=[{;] )(u32|int|s32|u8|s8|bool|char|u16|s16|void\*|char\*|u8\*|u32\*|int\*|u16\*|s16\*)( \w+(?:\[\w+\])?(?:, \w+(?:\[\w+\])?)*;)')
import nsc
if os.environ.get('NS'): sc=lambda t:nsc.ns(t)
def split(s):
  i=s.index('#include "wkc2.h"')+len('#include "wkc2.h"'); H,b=s[:i],s[i:]
  parts=[];last=0;T=[]
  for m in re.finditer(r'\b(?:struct|union) \w+(?: : [\w ,]+)? \{',b):
    # find the end of the struct
    d=0;k=m.end()-1
    while k<len(b):
      if b[k]=='{': d+=1
      elif b[k]=='}':
        d-=1
        if d==0: break
      k+=1
    st=b[m.start():k]
    dep=0; pos=[]
    for q in D.finditer(b,m.start(),k):
      pre=b[m.end():q.start()]
      if pre.count('{')!=pre.count('}'): continue     # inside a method
      if q[1] in DOM and not any(a<=q.start()<e for a,e,_,_ in T): T.append((q.start(1),q.end(),q[1],q[2]))
  T.sort(); return H,b,T
def app(H,b,T,g):
  o=b
  for (a,e,_,nm),t in sorted(zip(T,g),reverse=True): o=o[:a]+(t+nm if t[-1]!='*' else ' '.join(t+' '+x.strip()+';' for x in nm.rstrip(';').split(',')))+o[e:]
  return H+'\nstruct PA0; struct PB0; enum EN0 { en0a = 0, en0b = 0xffffffffu }; enum EN1 { en1a = 0, en1b = 0xffffffffu };'+o if 'struct PA0;' not in H+b else H+o
out=open(LOG,'a')
for ad in L:
  if ad in mt or ad in done or ad in seen: continue
  f=f'build/heron/uk/{ad}.cpp'
  try:
    s=open(f).read(); base=sc(s)
    if not lo<=base<=hi: continue
    H,b,T=split(s)
    if not T: out.write(f'{ad} {base} {base} 0\n'); continue
    first=base; best=(base,[t[2] for t in T]); random.seed(ad); t0=time.time(); tried=set(); n=0; stale=0
    # singles first
    Q0=[]
    for k,(_,_,t,_) in enumerate(T):
      for d in DOM[t]:
        if d!=t: g=list(best[1]); g[k]=d; Q0.append(g)
    random.shuffle(Q0)
    while time.time()-t0<SEC and best[0]:
      C=[]
      while Q0 and len(C)<12: C.append(Q0.pop())
      m=0
      while len(C)<12 and m<100:
        m+=1; g=list(best[1])
        for _ in range(random.choice((1,2,2,3,4))): k=random.randrange(len(T)); g[k]=random.choice(DOM[T[k][2]])
        if tuple(g) not in tried: tried.add(tuple(g)); C.append(g)
      if not C: break
      with ThreadPoolExecutor(3) as ex:
        for r in zip(ex.map(lambda g:sc(app(H,b,T,g)),C),C):
          n+=1
          if r[0]<=best[0]: best=r
    if best[0]<first: open(f,'w').write(app(H,b,T,best[1]))
    if best[0]==0: subprocess.run(['bash','/tmp/claude-0/fx.sh',ad],stdout=subprocess.DEVNULL)
    out.write(f'{ad} {first} {best[0]} {n}\n'); out.flush()
  except Exception as e: out.write(f'{ad} err {str(e)[:60]!r}\n'); out.flush()
