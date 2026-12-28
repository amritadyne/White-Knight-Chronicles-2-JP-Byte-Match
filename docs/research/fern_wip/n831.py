import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n829 import *
g=G['g1']; K='for (; fi < nf; ++fi) {'
FL=[K,'for (; nf > fi; ++fi) {','while (fi < nf) {','for (; fi < nf; fi++) {','for (; nf != fi; ++fi) {','for (; fi != nf; ++fi) {']
D1='{ int k_ = nf + 1; k_++; }'; D2='{ int k_ = p[0] + p[1]; k_++; }'
nm=['','{ const u32& n_ = nf; int k_ = n_ + 1; k_++; }','{ int k_ = nf + 1; k_++; }','{ int k_ = fi + 1; k_++; }','{ int k_ = nf - fi; k_++; }','{ bool k_ = nf > fi; k_ = !k_; }']
J=[]
for a,x in enumerate(FL):
  for b,y in enumerate(nm):
    for c,z in enumerate(('','const u32 nn_ = nf;')):
      for e in range(3):
        t=g.replace(D1,y).replace(K,x)
        if c: t=t.replace(x,x.replace('nf','nn_')).replace('for (u32 col = 1;',z+' for (u32 col = 1;')
        t=t.replace(D2+' '+D2,' '.join([D2]*(2*e)))
        J.append((wb(OT,uf='a',gl=t,f=lib),'%d%d%d%d'%(a,b,c,e)))
r=run(AB,YB,J,['-O2']); print([x[:2] for x in r][:20]); open(S+'/ng_%s.cpp'%AB,'w').write(J[r[0][2]][0])
