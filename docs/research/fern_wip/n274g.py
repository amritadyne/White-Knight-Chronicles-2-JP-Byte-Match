import os; S=os.environ['S']; from kp import *
s=open(S+'/n273.py').read(); exec(s[:s.index('\nJ=[]\n')])
BB=['W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { @F } }',
'W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (!l) return; @F }',
'W_X::~W_X() { int l; { Lk_X k(2); if (--g_cnt_X == 0) l = 1; else l = 0; } if (l != 0) { @F } }',
'W_X::~W_X() { int l; { Lk_X k(2); --g_cnt_X; if (g_cnt_X == 0) l = 1; else l = 0; } if (l == 1) { @F } }',
'W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } try { if (l) { @F } } catch (...) { } }',
'W_X::~W_X() { fn_00b97664(2); bool l; if (--g_cnt_X == 0) l = true; else l = false; fn_00b975e8(2); if (l) { @F } }',
'W_X::~W_X() { fn_00b97664(2); if (--g_cnt_X != 0) { fn_00b975e8(2); return; } fn_00b975e8(2); @F }',
'W_X::~W_X() { fn_00b97664(2); if (--g_cnt_X == 0) { fn_00b975e8(2); @F } else fn_00b975e8(2); }',
'W_X::~W_X() { fn_00b97664(2); if (--g_cnt_X == 0) { fn_00b975e8(2); @F return; } fn_00b975e8(2); }',
'static inline void fa() { @F }\nW_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) fa(); }',
'W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { for (int i = 0; i < 3; ++i) g_om_X[i].flush(); } }',
'W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { Os_X* p = &@O0; p->flush(); p[1].flush(); p[2].flush(); } }',
'W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { Os_X* p = &@O0; p->flush(); ++p; p->flush(); ++p; p->flush(); } }']
FF=['@O0.flush(); @O1.flush(); @O2.flush();','@O0.flush(); { @O1.flush(); } { @O2.flush(); }','fr(&@O0); fr(&@O1); fr(&@O2);']
J=[]
for d in (0,3):
 for f in range(3):
  for b in range(len(BB)):
    if b==10 and d: continue
    t=W.replace('@SET',ST[0]).replace('@FL',FL[0]).replace('@G',G[d][0])+'static inline void fr(Os_X* o) { if (!o->Is_X::fail() && o->Is_X::rdbuf()->pubsync() == -1) o->Is_X::setstate(4); }\n'+BB[b].replace('@F',FF[f])+'\n'
    for i in range(3): t=t.replace('@O%d'%i,G[d][1]%i if d<3 else G[d][1]%'abc'[i])
    J.append((t.replace('_X','_00bb3d74'),(d,f,b)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2','-fno-guess-branch-probability']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/w3.cpp','w').write(J[R[0][2]][0])
