import os,random; S=os.environ['S']; from kp import *
s=open(S+'/n273.py').read(); exec(s[:s.index('\nJ=[]\n')])
SY=['int pubsync() { return sync(); }']
FAIL=['return (rdstate() & 6) != 0;','return ((int)rdstate() & ((int)2 | (int)4)) != 0;','if (rdstate() & 6) return true; return false;','return (rdstate() & 6) ? true : false;']
BB=['{ bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { @F } }','{ bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (!l) return; @F }',
'{ bool l; { Lk_X k(2); if (0 < --g_cnt_X) l = false; else l = true; } if (l) { @F } }','{ bool l; { Lk_X k(2); if (--g_cnt_X != 0) l = false; else l = true; } if (l) { @F } }',
'{ bool l; { Lk_X k(2); l = --g_cnt_X == 0 ? true : false; } if (l) { @F } }','{ int l; { Lk_X k(2); l = --g_cnt_X == 0 ? 1 : 0; } if (l > 0) { @F } }','{ int l; { Lk_X k(2); l = --g_cnt_X == 0 ? 2 : 0; } if (l == 2) { @F } }','{ bool l = d_X(); if (l) { @F } }','{ if (d_X()) { @F } }','{ if (d2_X()) return; @F }','{ int l; { Lk_X k(2); l = --g_cnt_X == 0 ? -1 : 0; } if (l < 0) { @F } }','{ int l; { Lk_X k(2); if (--g_cnt_X != 0) l = 1; else l = 0; } if (l > 0) return; @F }','{ int l; { Lk_X k(2); if (--g_cnt_X != 0) l = -1; else l = 0; } if (l < 0) return; @F }']
PRE='static inline bool d_X() { Lk_X k(2); if (--g_cnt_X != 0) return false; return true; }\nstatic inline bool d2_X() { Lk_X k(2); if (--g_cnt_X != 0) return true; return false; }\n'
J=[]
for a in range(len(FL)):
 for f in range(4):
  for b in range(len(BB)):
    t=W.replace('@SET',ST[0]).replace('@FL',FL[a]).replace('@G',G[0][0]).replace('return (rdstate() & 6) != 0;',FAIL[f])+PRE+'W_X::~W_X() '+BB[b].replace('@F',F3)+'\n'
    for i in range(3): t=t.replace('@O%d'%i,G[0][1]%i)
    J.append((t.replace('_X','_00bb3d74'),(a,f,b)))
random.seed(int(os.environ.get('SD','1'))); random.shuffle(J); J=J[:150]
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2','-fno-guess-branch-probability']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:10],sorted({(x[0],J[x[2]][1][0]) for x in R})[:20]); open(S+'/w3.cpp','w').write(J[R[0][2]][0])
