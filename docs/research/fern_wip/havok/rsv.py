"""rsv.py: array helpers (reserve/reserveMore/allocate members bound to asm names) as free functions taking void*, over best.txt"""
import os,re,sys,time; S=os.environ['S']; sys.path.insert(0,S); import bat; from dual_c import comp; from ppfix import fix
from concurrent.futures import ThreadPoolExecutor; import difflib
def raw(T,O): return sum(1 for l in difflib.unified_diff(T,O,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---'))
def conv(t,which):
  # member "RET name(args) __asm__("X");" in struct -> forwards to free function through void*
  n=[0]; decl=[]
  def r(m):
    ret,nm,ar,c,sy=m.groups()
    if sy.replace('fn_','') not in which: return m.group(0)
    n[0]+=1; k='fz_%s_%d'%(nm,n[0]); ps=[p.strip() for p in ar.split(',') if p.strip() and p.strip()!='void']
    ty=[re.sub(r'\b\w+$','',p) if re.search(r'[\w*&]\s+\w+$|[*&]\s*\w+$',p) and not re.match(r'^(unsigned |const )?\w+$',p) else p for p in ps]
    decl.append('extern "C" %s %s(%s) __asm__("%s");\n'%(ret,k,', '.join(['void*']+ty),sy))
    return '%s %s(%s)%s { %sreturn %s(%s); }'%(ret,nm,', '.join('%s a%d_'%(y,i) for i,y in enumerate(ty)),c or '','',k,', '.join(['(void*)this']+['a%d_'%i for i in range(len(ty))]))
  o=re.sub(r'(?<![\w"])(void|int|void\*) (\w+)\(([^()]*)\)( const)? __asm__\("(\w+)"\);',r,t)
  if not n[0]: return None
  h=[m.end() for m in re.finditer(r'(?m)^#include.*\n|^typedef [^{}]*;\n',o[:o.find('struct')])]; i=h[-1] if h else 0
  return o[:i]+''.join(decl)+o[i:]
W1={'00c86700','010571c4'}; W2={'00c86620','010572f4'}; W3={'00c8f588','00c8f930','01057264','01057194'}
def job(l):
  a,rw,f,fl=l
  if time.time()>E: return
  p=S+'/best/%s.cpp'%a
  if not os.path.exists(p): return
  t=fix(open(p).read()); y=re.findall(r'// as \.(\S+)',t)
  if not y: return
  T=bat.target(a)
  try: b=raw(T,comp(y[-1],t,fl))
  except Exception: return
  best=(b,None,None)
  for w in (W1,W2,W1|W2,W3,W1|W2|W3):
    s=conv(t,w)
    if not s: continue
    try: r=raw(T,comp(y[-1],s,fl))
    except Exception as e: continue
    if r<best[0]: best=(r,w,s)
  if best[1]: open(S+'/rsv_%s.cpp'%a,'w').write(best[2]); print(a,b,'->',best[0],sorted(best[1]),flush=True)
  return 1
if __name__=='__main__':
  E=time.time()+int(sys.argv[1]); done=set(open(S+'/m_new.txt').read().split())|{l.split()[0] for l in open(S+'/qsyms.txt')}
  D={}
  for l in open(S+'/best.txt'):
    p=l.split()
    if p and p[0] not in done and int(p[1])<=400 and int(p[0],16)>=0xc80000: D[p[0]]=(p[0],int(p[1]),p[2],p[3:])
  with ThreadPoolExecutor(4) as x: r=list(x.map(job,sorted(D.values(),key=lambda q:q[1])))
  print(len(D),sum(1 for q in r if q))
