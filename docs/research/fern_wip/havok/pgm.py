# pg.py ADDR BASE SPEC : grid scored with the orientation-aware score plus instruction multiset
import os,sys,re; S=os.environ['S']; sys.path[:0]=[S]
import gmk,swp,orq,collections
from multiprocessing import Pool
a,f,sp=sys.argv[1:4]; t0=swp.full(open(f).read()); ns={}; exec(open(sp).read(),ns)
def go(x):
  gmk.init(a,t0)
  try: O=gmk.comp(gmk.Y,x[1],swp.FL)
  except Exception: return 9e9,0,x[0],x[1]
  if not O: return 9e9,0,x[0],x[1]
  A,B=[collections.Counter(orq.cn(L)) for L in (gmk.TG,O)]
  m=sum(((A-B)+(B-A)).values()); s=orq.score(gmk.TG,O)
  return (0 if O==gmk.TG else s+m*20+1),m,x[0],x[1]
if __name__=='__main__':
  L=[(n,swp.full(t)) for n,t in ns['gen'](t0)]; print(len(L),'variants'); R=[]; b=9e9
  P=Pool(int(os.environ.get('NP','3')))
  for r in P.imap_unordered(go,L,4):
    R.append(r)
    if r[0]<b:
      b=r[0]; open(S+'/pg_%s.cpp'%a,'w').write(r[3])
      if b==0: open(S+'/hp/so_%s.cpp'%a,'w').write(r[3]); print('EXACT',r[2],flush=True); break
  P.terminate(); sn=set(); k=0
  for r in sorted(R,key=lambda r:r[0]):
    if (r[0],r[1]) in sn: continue
    sn.add((r[0],r[1])); print(r[:3]); k+=1
    if k>=int(os.environ.get('TOP','6')): break
  print("bym",[r[:3] for r in sorted(R,key=lambda r:(r[1] if r[0]<9e9 else 999,r[0]))[:6]]); q=sorted(R,key=lambda r:(r[1] if r[0]<9e9 else 999,r[0]))[0]; open(S+"/pm_%s.cpp"%a,"w").write(q[3])
  os._exit(0)
