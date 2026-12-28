import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n829 import *; from n790 import UFS
J=[(wb(OT,uf=u,gl=G[g],f=lib),u+g) for u in UFS for g in ('g1','g3')]
if __name__=='__main__':
  r=run(AB,YB,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AB,'w').write(J[r[0][2]][0])
  for u in UFS: print(u,UFS[u])
