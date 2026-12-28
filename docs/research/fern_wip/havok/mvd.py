"""mvd(addr, items, build, secs, out): statement ORDER descent. items = list of strings ('||' = section break);
build(items) -> source. Moves one item (or a run of 2-3) anywhere, keeps the best (norm, raw); random kicks when stuck."""
import random,time
from gmk import *; import gmk
def mvd(a,items,build,secs=100,out='hp/mvd',key=None,seed=0,init_=True):
  if init_: init(a,build(items))
  E=time.time()+secs; T=T_(); NT=nz(T); C={}; rnd=random.Random(seed); key=key or (lambda r:(r[0]+r[1],r[0]))
  def sc(c):
    s=build(c)
    if s not in C:
      try: O=O_(s); C[s]=(cnt(NT,nz(O)),cnt(T,O))
      except Exception: C[s]=(9999,9999)
    return C[s]
  cur=list(items); best=sc(cur); top=(best,cur); print('start',best,flush=True)
  def nb(c):
    J=[]; seen={tuple(c)}
    for w in (1,2,3):
      for i in range(len(c)-w+1):
        r=c[:i]+c[i+w:]; m=c[i:i+w]
        for j in range(len(r)+1):
          n=r[:j]+m+r[j:]
          if tuple(n) not in seen: seen.add(tuple(n)); J.append(n)
    return J
  with ThreadPoolExecutor(4) as P:
    while time.time()<E and top[0]!=(0,0):
      J=nb(cur); rnd.shuffle(J); hit=False
      for i in range(0,len(J),48):
        if time.time()>E: break
        B=J[i:i+48]; R=list(P.map(sc,B)); k=min(range(len(R)),key=lambda q:key(R[q]))
        if key(R[k])<key(best) or (key(R[k])==key(best) and rnd.random()<.15): 
          hit=hit or key(R[k])<key(best); best=R[k]; cur=B[k]
          if key(best)<key(top[0]): top=(best,cur); print(best,end=' ',flush=True); break
      else:
        if not hit:
          cur=list(top[1])
          for _ in range(2): x=cur.pop(rnd.randrange(len(cur))); cur.insert(rnd.randrange(len(cur)+1),x)
          best=sc(cur)
  s=build(top[1]); open(S+'/%s.cpp'%out,'w').write(s); print('\nend',top[0],len(C)); return s,top[1]
