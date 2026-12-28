import os; S=os.environ['S']; from kp import *
s=open(S+'/n270.py').read(); a=s.index("W='''"); z=s.index("J=[]"); exec(s[a:z])
W=W.replace('extern Os_X g_os_X[3];','@G')
G=[('Os_X g_om_X[3];','g_om_X[%d]'),('struct Q_X { Os_X o0, o1, o2; Q_X(); }; Q_X g_om_X;','g_om_X.o%d'),('struct Q_X { Os_X o0, o1, o2; }; extern struct Q_X g_om_X;','g_om_X.o%d'),('static Os_X g_a_X, g_b_X, g_c_X;','g_%c_X'),('Os_X g_a_X, g_b_X, g_c_X;','g_%c_X')]
F3='@O0.flush(); @O1.flush(); @O2.flush(); '
B=['W_X::~W_X() { { Lk_X k(2); if (--g_cnt_X != 0) return; } '+F3+'}','W_X::~W_X() { bool l = false; { Lk_X k(2); if (--g_cnt_X == 0) l = true; } if (l) { '+F3+'} }',
'W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { '+F3+'} }','W_X::~W_X() { bool l; { Lk_X k(2); if (0 < --g_cnt_X) l = false; else l = true; } if (l) { '+F3+'} }',
'static inline bool d_X() { Lk_X k(2); if (--g_cnt_X != 0) return false; return true; }\nW_X::~W_X() { if (!d_X()) return; '+F3+'}','W_X::~W_X() { { Lk_X k(2); if (0 < --g_cnt_X) return; } '+F3+'}']
J=[]
for a in range(2):
 for b in range(2):
  for c in range(len(B)):
   for d in range(5):
    t=W.replace('@SET',ST[b]).replace('@FL',FL[a]).replace('@G',G[d][0])+B[c]+'\n'
    for i in range(3): t=t.replace('@O%d'%i,G[d][1]%i if d<3 else G[d][1]%'abc'[i])
    J.append((t.replace('_X','_00bb3d74'),(a,b,c,d)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:12]); open(S+'/w1.cpp','w').write(J[R[0][2]][0])
