from hv1 import *; import itertools; from crv import forms; import time
s=open(S+'/hp/kj1.cpp').read(); init('00d738a8',s); T0=time.time()
m=re.search(r'inline void sc\(const V4_& a, const V4_& b\) \{ (.*?;) \}',s); mm=re.search(r'V4_ ab, ac, e1, e2, n, q; (.*?) if \(',s); D=['ab.ss(a, p);','ac.ss(b, p);','e1.ss(b, a);','e2.ss(c, a);','n.sc(e1, e2);','q.sc(ab, ac);']
Fs=forms(); best=(9,9)
for p in itertools.permutations(range(6)):
  if p.index(4)<max(p.index(2),p.index(3)) or p.index(5)<max(p.index(0),p.index(1)): continue
  if time.time()-T0>1500: break
  J=[(s[:m.start(1)]+t+s[m.end(1):mm.start(1)]+' '.join(D[i] for i in p)+s[mm.end(1):],(n,p)) for t,n in Fs]
  R=ev(J,out='hp/kj2_t',top=0); i=min(range(len(R)),key=lambda i:(R[i][1],R[i][0]))
  if R[i][1]<4: print(R[i][:2],J[i][1],flush=True); open(S+'/hp/kj2.cpp','w').write(J[i][0])
  if R[i][1]==0: break
print('end')
