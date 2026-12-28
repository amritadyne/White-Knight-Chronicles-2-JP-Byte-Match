import os; S=os.environ['S']
exec(open(S+'/ip5.py').read().split('import random; random.seed')[0]); import gmk
D=dict((n,x) for x,n in J); 
rw0='static inline int rw(int n) { return n <= 24 ? 2 : 11; }'
def RW(k):
  sz=[8,16,24,32,48,64,80,96,112,128,160,192,256,320,512][:]
  # dead branches before the live ones: n compared with impossible constants
  s=''.join('if (n == %d) return %d; '%(1000+i,20+i) for i in range(k)); return 'static inline int rw(int n) { %sif (n <= 24) return 2; return 11; }'%s
K=[]
for k in range(0,22):
  for n in ((0,0,1,0,0),(0,1,1,0,0),(1,0,1,2,1),(3,0,1,0,0)): K.append((D[n].replace(rw0,RW(k)),n+(k,)))
def f(j):
  try: O=comp('_ZN1TD1Ev',j[0],gmk.FL); return (cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),len(O),j[1])
  except Exception as e: return (9999,0,0,j[1])
with ThreadPoolExecutor(4) as p: R=sorted(p.map(f,K))
for r in R[:12]: print(r)
D=dict((n,x) for x,n in K); s=D[R[0][3]]; open(S+'/hp/ip6.cpp','w').write(s); show(s,w=150)
