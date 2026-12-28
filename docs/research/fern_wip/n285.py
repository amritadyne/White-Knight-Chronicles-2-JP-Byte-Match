import os; S=os.environ['S']; from kp import *
s=open(S+'/n284.py').read(); exec(s[:s.index('\nJ=[]\n')])
CC=[C,C.replace('bool','int'),'{ Lk_X k(2); l = --g_cnt_X == 0; }','{ Lk_X k(2); if (--g_cnt_X != 0) l = false; else l = true; }','{ Lk_X k(2); if (0 < --g_cnt_X) l = false; else l = true; }']
TT=[('if (l) { %s } ','if (l) { %s }'),('if (l) { %s } ','if (!l) return; %s'),('if (l) { %s } ','if (l == true) { %s }'),('if (!l) return; %s ','if (l) { %s }'),('if (l) { %s } ','while (l) { %s break; }'),('if (l) { %s } ','do { if (!l) break; %s } while (0);'),
('if (l) { %s } ','switch (l) { case true: %s }'),('if (l) { %s } ','if (l) { %s l = false; }'),('if (l) { %s l = true; } ','if (l) { %s }'),('if (l) { %s } ','if (l) { %s return; }'),('if (l) { %s } ','if (!l) ; else { %s }')]
J=[]
for c in range(len(CC)):
 for t in range(len(TT)):
  for f in (1,3,8,9):
    h=hd.replace(F,FL[f])
    b='W_X::~W_X() { bool l; '+CC[c]+' '+TT[t][0]%A01+TT[t][1]%X[2]+' }\n'
    J.append(((h+b).replace('_X','_00bb3d74'),(c,t,f)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:20]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
