import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *; import n715, dsq
best=None
for l in '70':
 for m in (1,2,3,4,5):
  def gf(t):
    q='  int an = -2;\n'; return EQE+t.replace(F1,L1s[l]).replace(q,q+D*m)
  t,sy=mk('0102fb0c','u16',px=1,opt=Bo+'1\n',gf=gf)
  r,J=dsq.go('0102fb0c',t,['-O2'],'nf + 1',r'int gl_0102fb0c\(',(1,2,3,4,5,7),3)
  if best is None or r[0][0]<best[0]: best=(r[0][0],J[r[0][2]][0],l,m,r[0][1]); open(S+'/lt_0102fb0c.cpp','w').write(best[1])
print(best[0],best[2:])
