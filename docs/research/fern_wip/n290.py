import os,itertools; S=os.environ['S']; from kp import *
s=open(S+'/n286.py').read(); exec(s[:s.index('\nM=[')])
N='--g_cnt_X'
Z=['static inline bool z_X() { %s }\n'%z for z in ('Lk_X k(2); if (%s == 0) return true; return false;'%N,'Lk_X k(2); if (%s != 0) return false; return true;'%N,'bool l = false; { Lk_X k(2); if (%s == 0) l = true; } return l;'%N,'bool l; { Lk_X k(2); if (%s == 0) l = true; else l = false; } return l;'%N,'Lk_X k(2); return %s == 0;'%N,'Lk_X k(2); return %s == 0 ? true : false;'%N,'bool l; { Lk_X k(2); if (%s == 0) l = true; else l = false; } if (l) return true; return false;'%N,'bool l; { Lk_X k(2); if (%s == 0) l = true; else l = false; } if (!l) return false; return true;'%N)]
Y=['','static inline bool y_X() { if (z_X()) return true; return false; }\n','static inline bool y_X() { if (!z_X()) return false; return true; }\n','static inline int y_X() { if (z_X()) return 1; return 0; }\n','static inline bool y_X() { return z_X() ? true : false; }\n']
BB=['bool l = @(); if (l) { @A }','if (@()) { @A }','if (!@()) return; @A','bool l; if (@()) l = true; else l = false; if (l) { @A }','bool l = false; if (@()) l = true; if (l) { @A }','bool l = @() && @c; if (l) { @A }','bool l; if (!@()) l = false; else l = true; if (l) { @A }','int l = 0; if (@()) l |= 1; if (l & 1) { @A }','int l = 0; if (@()) l |= 1; if (l) { @A }','int l = 0; if (@()) l |= 1; if (l != 0) { @A }']
J=[]
for z in range(len(Z)):
 for y in range(len(Y)):
  for b in range(len(BB)):
    J.append(((hd+Z[z]+Y[y]+'W_X::~W_X() { '+BB[b].replace('@()','z_X()' if y==0 else 'y_X()').replace('@A',A).replace('@c','this != 0')+' }\n').replace('_X','_00bb3d74'),(z,y,b)))
if __name__=='__main__':
  R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:50]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
