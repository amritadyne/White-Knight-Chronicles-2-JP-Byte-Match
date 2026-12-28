# random start + coordinate descent over OPS with mk(x); argv: N seed; name NM
NMF=sys.argv[0].split('/')[-1][:-3]; N0=int(sys.argv[1]) if len(sys.argv)>1 else 150; random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1); import time; T0=time.time()
def sc(r): return 10*r[0]+r[1]
X=[tuple(random.randrange(len(o)) for o in OPS) for _ in range(N0)]
R=ev([(mk(x),x) for x in X],out='hp/%s_t'%NMF,top=2); b=min(range(len(X)),key=lambda i:sc(R[i])); cur,cs=X[b],R[b]
while time.time()-T0<85:
  N=[cur[:i]+(v,)+cur[i+1:] for i in range(len(OPS)) for v in range(len(OPS[i])) if v!=cur[i]]
  if not N: break
  R=ev([(mk(x),x) for x in N],out='hp/%s_t'%NMF,top=0); b=min(range(len(N)),key=lambda i:sc(R[i]))
  if sc(R[b])>=sc(cs): break
  cur,cs=N[b],R[b]; print(cs[:2],cur,flush=True)
open(S+'/hp/%s.cpp'%NMF,'w').write(mk(cur)); print('BEST',cs[:2],cur); raw(mk(cur),n=0,m=60)
