import sys,os,re; S=os.environ['S']; sys.path[:0]=[S]
import gmk,swp
from multiprocessing import Pool
a,f,sp=sys.argv[1:4]; t0=swp.full(open(f).read()); ns={}; exec(open(sp).read(),ns); RX=re.compile(os.environ['RX'])
def go(x):
  gmk.init(a,t0)
  try: O=gmk.comp(gmk.Y,x[1],swp.FL)
  except Exception: return x[0],None
  return x[0],[m[0] for l in O or [] for m in [RX.search(l)] if m][:int(os.environ.get('M','8'))]
if __name__=='__main__':
  gmk.init(a,t0); print('target',[m[0] for l in gmk.TG for m in [RX.search(l)] if m][:int(os.environ.get('M','8'))])
  L=[(n,swp.full(t)) for n,t in ns['gen'](t0)]; D={}
  with Pool(3) as P:
    for n,r in P.map(go,L,4): D.setdefault(str(r),[]).append(n)
  for k,v in sorted(D.items(),key=lambda q:-len(q[1])): print(k,len(v),v[:4])
