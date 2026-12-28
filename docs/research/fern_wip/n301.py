import os; S=os.environ['S']; from kp import *
H='''#include "wkc2.h"
extern "C" { void fn_00b97664(int) @T; void fn_00b975e8(int) @T; }
struct Lk_X { Lk_X(int k) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(0); } };
struct Fc_X { virtual ~Fc_X(); u32 r; Fc_X* dec() { Lk_X k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_X : Fc_X { char m[64]; };
@L
struct Ib_X { virtual ~Ib_X() @W; int sd; u32 st, ex, fl, pr, wi, a, b; Lc_X* loc; void tidy() @U __asm__("fn_00badbb0"); };
@O
Ib_X::~Ib_X() @W { if (@I) { tidy(); delete loc; } }
'''
LL=['struct Lc_X { Lm_X* p; ~Lc_X() @V { if (p != 0) delete p->dec(); } };','struct Lc_X { Fc_X* p; ~Lc_X() @V { if (p != 0) delete p->dec(); } };']
OO=['extern "C" struct Op_X { char a[40]; signed char o[8]; } g_op_X;\n#define OP g_op_X.o','struct Op_X { char a[40]; }; static Op_X g_oq_X; static signed char g_op_X[8]; char* f_X() { return g_oq_X.a; }\n#define OP g_op_X']
II=['sd == 0 || --OP[sd] <= 0','!(0 < sd && 0 < --OP[sd])','!(sd != 0 && 0 < --OP[sd])']
J=[]
for t in ('throw()',''):
 for u in ('','throw()'):
  for v in ('','throw()'):
   for w in ('','throw()'):
    for l in range(2):
     for o in range(2):
      for i in range(3):
       J.append((H.replace('@L',LL[l]).replace('@O',OO[o]).replace('@I',II[i]).replace('@T',t).replace('@U',u).replace('@V',v).replace('@W',w).replace('_X','_00bae268'),(t[:1],u[:1],v[:1],w[:1],l,o,i)))
R=run('00bae268','_ZN11Ib_00bae268D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:10]); open(S+'/w9.cpp','w').write(J[R[0][2]][0])
