import sys,os,re; S=os.environ['S']; sys.path[:0]=[S]
import gmk,swp
from multiprocessing import Pool
a,f,sp=sys.argv[1:4]; t0=swp.full(open(f).read()); ns={}; exec(open(sp).read(),ns)
R=re.compile(os.environ['RX'])
def go(x):
  gmk.init(a,t0)
  try: O=gmk.comp(gmk.Y,x[1],swp.FL)
  except Exception: return -1,x[0]
  return (sum(1 for l in O if R.search(l)) if O else -1),x[0]
if __name__=='__main__':
  L=[(n,swp.full(t)) for n,t in ns['gen'](t0)]
  with Pool(3) as P: Q=sorted(P.map(go,L,4),key=lambda r:-r[0])
  print(Q[:12]); print(sorted({q[0] for q in Q}))
