import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='01031774'; sy='_Z11fn_%sPK11Co_%sPKtS3_S3_S3_'%(a,a)
z=open(S+'/z8.cpp').read()
G=[
 [('',''),('a = coll_01031774(f1, f2, h); if (a != 0) return a;','if ((a = coll_01031774(f1, f2, h)) != 0) return a;'),('a = coll_01031774(f1, f2, h); if (a != 0) return a;','a = coll_01031774(f1, f2, h); if (a) return a; else ;'),('int a; u32 n; for','u32 n; for'),('int a; u32 n; for','for')],
 [('',''),('n = Tr<E>::len(f1) + 1;','u32 q_ = Tr<E>::len(f1); n = q_ + 1;'),('n = Tr<E>::len(f1) + 1;','n = fn_00bbfd74(f1) + 1;')],
 [('',''),('f1 += n; f2 += n; n1 -= n; n2 -= n;','f1 = f1 + n; f2 = f2 + n; n1 = n1 - n; n2 = n2 - n;'),('f1 += n; f2 += n; n1 -= n; n2 -= n;','n2 -= n; n1 -= n; f2 += n; f1 += n;'),('f1 += n; f2 += n; n1 -= n; n2 -= n;','n1 -= n; f1 += n; n2 -= n; f2 += n;')],
 [('',''),('if (0 < n1 && l1[-1] != 0)','if (n1 != 0 && l1[-1] != 0)'),('if (0 < n2 && l2[-1] != 0)','if (n2 != 0 && l2[-1] != 0)'),('if (0 < n1 && l1[-1] != 0)','if (0 < n1 && *(l1 - 1) != 0)')],
 [('',''),('const u32& h) {','u32 h) {'),('static inline int lcoll(const E* f1, const E* l1, const E* f2, const E* l2, const u32& h) {','static inline int lcoll(const E* f1, const E* l1, const E* f2, const E* l2, const Co_01031774* q) { const u32& h = q->h;')],
 [('',''),('u32 n1 = l1 - f1;','__SIZE_TYPE__ n1 = l1 - f1;'),('u32 n2 = l2 - f2;','u32 n2 = (u32)(l2 - f2);')]]
J=[]
for c in itertools.product(*[range(len(g)) for g in G]):
  x=z
  for g,i in zip(G,c):
    p,q=g[i]
    if p: x=x.replace(p,q,1)
  if c[0]==3: x=x.replace('a = coll_','int a = coll_')
  if c[0]==4: x=x.replace('a = coll_','int a = coll_').replace(' n = ',' u32 n = ',1).replace('n = fn_00bbfd74(f1) + 1;','n = fn_00bbfd74(f1) + 1;')
  if c[4]==2: x=x.replace('lcoll(f1, l1, f2, l2, t->h)','lcoll(f1, l1, f2, l2, t)')
  J.append((x,''.join(map(str,c))))
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z9.cpp','w').write(J[r[0][2]][0])
