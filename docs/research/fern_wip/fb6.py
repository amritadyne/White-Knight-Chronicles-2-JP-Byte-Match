from fb4 import *
def df(O): return ' '.join('%d-%d'%(g[1],g[2]) for g in difflib.SequenceMatcher(None,T_(),O,False).get_opcodes() if g[0]!='equal')
DD='static inline __attribute__((always_inline)) void dn_(u32 x) { x = x * 3 + (x >> 1); }\n'
HB='struct Sb_0102fb0c {'
bs=[('0n%d%s'%(n,x),c1(X[x],X['0']).replace('@@',PD*n)) for n in (0,2,3) for x in ('0','r')]
JJ=[]
for nm,s in bs:
  i=s.index('int gl_0102fb0c('); i=s.index('{\n',i)
  for m in re.finditer(r'(?:[;{}] |[;{}]\n\s*|else |\) )(?=[a-zA-Z*+({])',s[i:]):
    q=i+m.end()
    if s[q:].startswith(('else','+','= ','{')): continue
    for f in ('{ int k_ = nf + 1; k_++; } ','dn_(fi); ','dn_(o); ','{ const u32& a_ = fi; u32 k_ = a_ + 1; k_++; } '):
     for c in (1,2,3):
      t2=s[:q]+f*c+s[q:]
      JJ.append((t2.replace(HB,DD+HB),(nm,f[:7],c,s[q-12:q+20].replace('\n',' '))))
def one(j):
  try: O=O_(j[0]); return (df(O) if O else 'x',j)
  except Exception: return ('x',j)
if __name__=='__main__':
  import time; t0=time.time(); print(len(JJ))
  with ThreadPoolExecutor(4) as p: R=list(p.map(one,JJ))
  d=defaultdict(list)
  for a,k in R: d[a].append(k)
  for a in sorted(d,key=len)[:14]: print(a,'|',len(d[a]),d[a][0][1])
  z=[a for a in d if '223-224' not in a and a!='x']; print('no223',[(a[:80],d[a][0][1]) for a in sorted(z,key=len)[:6]]); print(time.time()-t0)
  if '' in d: open(S+'/fb6.cpp','w').write(d[''][0][0])
