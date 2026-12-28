import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n828 import *
from kp import run
lib=lambda t:L['lib'](t)
J=[(wb(o,gl=G[g],f=lib),k+g) for g in G for k,o in (('T',OT),('A',OT+'#define XS_AI __attribute__((always_inline))\n'))]
if __name__=='__main__':
  r=run(AB,YB,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AB,'w').write(J[r[0][2]][0])
