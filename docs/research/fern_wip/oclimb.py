"""oclimb.py: climb(addr, make, st, secs): hill climbing over statement orders (single moves, swaps, block moves) by raw difference"""
import os,sys,re,random,time,io,contextlib; import gmk
DUP=int(os.environ.get('DUP','0'))
S=os.environ['S']
def climb(mk,st,secs=100,seed=1,out='hp/ocl',verbose=True,pool=(),alts=()):
  random.seed(seed); E=time.time()+secs; seen={}; n=0
  def ev(qs):
    J=[(mk(q),i) for i,q in enumerate(qs)]
    with contextlib.redirect_stdout(io.StringIO()): R=gmk.ev(J,out='hp/_ocl%d'%os.getpid())
    for q,r in zip(qs,R): seen[tuple(q)]=(r[1]+r[0],r[1],r[0])
  def nb(q):
    q=list(q); k=random.random()
    if alts and random.random()<.35:
      C=[(i,g) for i,x in enumerate(q) for g in alts if x in g]
      if C: i,g=random.choice(C); q[i]=random.choice(g); return tuple(q) if random.random()<.7 else nb(q)
    if pool and random.random()<.35:
      D=[i for i,x in enumerate(q) if x in pool]
      if D and (random.random()<.45 or len(D)>4): q.pop(random.choice(D))
      else: q.insert(random.randrange(len(q)+1),random.choice(pool))
      return tuple(q)
    if DUP and random.random()<.35:
      D=[i for i,x in enumerate(q) if q.count(x)>1]
      if D and (random.random()<.5 or len(q)>=len(st)+3): q.pop(random.choice(D))
      else:
        C=[x for x in q if re.match(r'[\w.>()&*\[\]-]+ = [^;{}]*;$',x)]
        if C: q.insert(random.randrange(len(q)+1),random.choice(C))
      return tuple(q)
    if k<.6: x=q.pop(random.randrange(len(q))); q.insert(random.randrange(len(q)+1),x)
    elif k<.8: a,b=random.sample(range(len(q)),2); q[a],q[b]=q[b],q[a]
    else:
      a=random.randrange(len(q)); l=random.randint(2,4); bl=q[a:a+l]; del q[a:a+l]; p=random.randrange(len(q)+1); q[p:p]=bl
    if random.random()<.25: return nb(q)
    return tuple(q)
  ev([tuple(st)]); best=min(seen.values()); 
  if verbose: print('start',best)
  while time.time()<E and best[0]>0:
    P=sorted(seen,key=lambda q:seen[q])[:8]; c=[]
    for _ in range(400):
      q=nb(random.choice(P))
      if q not in seen and q not in c: c.append(q)
      if len(c)==48: break
    if not c: break
    ev(c); n+=len(c); b=min(seen.values())
    if b<best:
      best=b
      if verbose: print(b,n,flush=True)
  q=min(seen,key=lambda q:seen[q]); open(S+'/%s.cpp'%out,'w').write(mk(q)); print('end',best,n,list(q)); return mk(q)
