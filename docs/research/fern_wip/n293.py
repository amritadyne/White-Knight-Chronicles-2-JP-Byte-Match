import os,itertools; S=os.environ['S']; from kp import *
s=open(S+'/n286.py').read(); exec(s[:s.index('\nM=[')])
CX=['0 < --g_cnt_X','--g_cnt_X >= 1','--g_cnt_X > 0','(u32)--g_cnt_X > 0','(u32)--g_cnt_X >= 1','(u32)--g_cnt_X > 0u && true','0 != --g_cnt_X']
CTY=['int','u32','unsigned short','signed char']
BB=['bool l; { Lk_X k(2); if (%s) l = false; else l = true; } if (l) { @A }','bool l = false; { Lk_X k(2); if (!(%s)) l = true; } if (l) { @A }','bool l = true; { Lk_X k(2); if (%s) l = false; } if (l) { @A }','{ Lk_X k(2); if (%s) return; } @A','bool l; { Lk_X k(2); l = !(%s); } if (l) { @A }']
J=[]
for c in range(len(CX)):
 for t in range(2):
  for b in range(len(BB)):
    J.append(((hd+'W_X::~W_X() { '+BB[b]%CX[c]+' }\n').replace('@A',A).replace('extern int g_cnt_X','extern %s g_cnt_X'%CTY[t]).replace('_X','_00bb3d74'),(c,t,b)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:50]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
import trc; trc.go(J)
