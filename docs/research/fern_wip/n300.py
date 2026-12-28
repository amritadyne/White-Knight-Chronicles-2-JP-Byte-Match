import os; S=os.environ['S']; from kp import *
H='''#include "wkc2.h"
extern "C" { void fn_00b97664(int) @T; void fn_00b975e8(int) @T; void fn_00badbb0(void*) @U; extern char g_op_X[]; }
struct Lk_X { Lk_X(int k) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(0); } };
struct Fc_X { virtual ~Fc_X(); u32 r; Fc_X* dec() { Lk_X k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_X : Fc_X { char m[64]; };
struct Lc_X { Lm_X* p; ~Lc_X() @V { if (p != 0) delete p->dec(); } };
struct Ib_X { virtual ~Ib_X() @W; int sd; u32 st, ex, fl, pr, wi, a, b; Lc_X* loc; };
Ib_X::~Ib_X() @W { if (sd == 0 || --((@C*)@O)[sd] <= 0) { fn_00badbb0(this); delete loc; } }
'''
J=[]
for t in ('','throw()'):
 for u in ('','throw()'):
  for v in ('','throw()'):
   for w in ('','throw()'):
    for o in ('(g_op_X + 40)','g_op_X'):
     J.append((H.replace('@T',t).replace('@U',u).replace('@V',v).replace('@W',w).replace('@C','signed char').replace('@O',o).replace('_X','_00bae268'),(t,u,v,w,o[0])))
R=run('00bae268','_ZN11Ib_00bae268D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:10]); open(S+'/w9.cpp','w').write(J[R[0][2]][0])
