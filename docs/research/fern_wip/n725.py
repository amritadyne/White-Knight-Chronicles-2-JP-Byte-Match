import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *; import dsq
RF=['{ const u32& n_ = nf; int k_ = n_ + 1; k_++; } ','{ const E* const& n_ = p; const E* k_ = n_ + 1; k_++; } ','{ const E& n_ = p[0]; int k_ = n_ + 1; k_++; } ']
best=(99,)
for l in '706':
 for ri,rf in enumerate(RF):
  for w in (0,1):
   def gf(t):
    q='  int an = -2;\n'; x=L1s[l]; x='{ '+rf+x+' }' if w==0 else ('{ '+x+' }'); t=t.replace(F1,x)
    return EQE+(t if w==0 else t.replace(q,q+rf))
   t,sy=mk('0102fb0c','u16',px=1,opt=Bo+'1\n',gf=gf)
   r,J=dsq.go('0102fb0c',t,['-O2'],'nf + 1',r'int gl_0102fb0c\(',(1,2,3,5),2)
   if r[0][0]<best[0]: best=(r[0][0],r[0][1],l,ri,w); open(S+'/lt_0102fb0c.cpp','w').write(J[r[0][2]][0])
print(best)
