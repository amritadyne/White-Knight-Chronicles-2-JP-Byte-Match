"""cds(addr, text, slots, out): coordinate descent. slots = [(name, old, [alternatives])]; old must occur in text; '@k' lists allowed.
perm(list) gives all orders joined. Scores (norm, raw)."""
import random,itertools,time
from gmk import *; import gmk
def perm(L,mx=720,sep=' '):
  p=[sep.join(x) for x in itertools.permutations(L)]
  if len(p)>mx: random.seed(1); p=[p[0]]+random.sample(p,mx-1)
  return p
def cds(a,t,slots,out='hp/cds',secs=100,rounds=6,pairs=True,verbose=True):
  init(a,t); E=time.time()+secs; T=T_(); NT=nz(T); C={}
  cur=[s[1] for s in slots]
  def build(c):
    s=t
    for k,(n,o,al) in enumerate(slots): s=s.replace('/*@%d*/'%k,c[k])
    return s
  t0=t
  for k,(n,o,al) in enumerate(slots):
    assert o in t,(n,o[:60]); t=t.replace(o,'/*@%d*/'%k)
  def sc(c):
    s=build(c)
    if s not in C:
      try: O=O_(s); C[s]=(cnt(NT,nz(O)),cnt(T,O))
      except Exception: C[s]=(9999,9999)
    return C[s]
  best=sc(cur); print('start',best,flush=True)
  with ThreadPoolExecutor(4) as P:
    def tryall(J):
      nonlocal best,cur
      R=[]
      for i in range(0,len(J),64):
        if time.time()>E: break
        R+=list(P.map(sc,J[i:i+64]))
      if not R: return False
      k=min(range(len(R)),key=lambda i:R[i])
      if R[k]<best: best=R[k]; cur=J[k]; return True
      return False
    imp=True
    while imp and time.time()<E and best!=(0,0):
      imp=False
      for k,(n,o,al) in enumerate(slots):
        J=[cur[:k]+[x]+cur[k+1:] for x in al if x!=cur[k]]
        if tryall(J): imp=True; print(n,best,cur[k][:150].replace('\n',' '),flush=True)
        if best==(0,0): break
      if not imp and pairs and time.time()<E:
        J=[]
        for i,j in itertools.combinations(range(len(slots)),2):
          for x in slots[i][2]:
            for y in slots[j][2]: c=cur[:]; c[i]=x; c[j]=y; J.append(c)
        random.shuffle(J)
        for i in range(0,len(J),128):
          if time.time()>E: break
          if tryall(J[i:i+128]): imp=True; print('pair',best,flush=True); break
  s=build(cur); open(S+'/%s.cpp'%out,'w').write(s); print('end',best,len(C)); return s
