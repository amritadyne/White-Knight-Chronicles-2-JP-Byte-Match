import sys,os,re; S=os.environ['S']; sys.path[:0]=[S]
import gmk,swp
from multiprocessing import Pool
a,f,sp=sys.argv[1:4]; t0=swp.full(open(f).read()); ns={}; exec(open(sp).read(),ns); RX=re.compile(os.environ['RX'],re.S)
def go(x):
  gmk.init(a,t0)
  try: O=gmk.comp(gmk.Y,x[1],swp.FL)
  except Exception: return x[0],-1
  return x[0],len(RX.findall('\n'.join(O or [])))
if __name__=='__main__':
  gmk.init(a,t0); print('target',len(RX.findall('\n'.join(gmk.TG)))); D={}
  with Pool(3) as P:
    for n,r in P.map(go,[(n,swp.full(t)) for n,t in ns['gen'](t0)],4): D.setdefault(r,[]).append(n)
  for k,v in D.items(): print(k,len(v),v[:12])
