import os,itertools
S=os.environ['S']
from rp1 import *
V=[]
H='#include "wkc2.h"\ntypedef unsigned long long u64;\n'
for mv in ('Mx() : b(0) {}','Mx() { b = 0; }','Mx() { clr(); } void clr() volatile { b = 0; }'):
 for st in (0,1,2):
  C=mv.replace('Mx','Cv') if 0 else {0:'Cv() : b(0) {}',1:'Cv() { b = 0; }',2:'Cv() : b(0) {}'}[st]
  for sp in ('Sp() : p(0), i(0), n(0) {}','Sp() { p = 0; i = 0; n = 0; }','Sp() { ini(); } void ini() volatile { p = 0; i = 0; n = 0; }'):
   for pr in ('Pr() : a(1), b(0x14000), c(52), d(32), e(5), f(5), g(0x140000), h(0x400000), i(384), j(0x180000), k(0x100000) {}','Pr() { a = 1; b = 0x14000; c = 52; d = 32; e = 5; f = 5; g = 0x140000; h = 0x400000; i = 384; j = 0x180000; k = 0x100000; }'):
    for tl in ('v348(0), t0(0), t1(0), t2(0), t3(0), t4(0), t5(0), t6(0), t7(0), t8(0)',):
     J='''struct Mx { u64 x[3]; bool b; %s };
struct Cv { bool b; int c[2]; %s };
struct Sem { u32 h; bool b; Sem() : b(0) {} };
struct Sp { u32* p; u32 i, n; Sem s; Mx m; %s };
struct Qu { u32 a, b; u32 z[2]; Mx m1, m2; Cv c; Qu() : a(0), b(0) {} };
struct H2 { u32 a, b; u32 z[2]; H2() : a(0), b(0) {} };
struct Pr { u32 a, b, c, d, e, f, g, h, i, j, k; %s };
struct Lk { Mx m1; Cv c1; Mx m2; Cv c2; };
struct T { u32 y[6]; H2 h; Sp sp; Qu q; Sp l1, l2; Pr pr; u32 v348; char w[4216]; Lk lk; u32 t0, t1, t2, t3, t4, t5, t6, t7, t8; T(); };
'''%(mv,C,sp,pr)
     V.append(H+J+'T::T() : %s {}\n// as ._ZN1TC1Ev 00b3bad4\n// as ._ZN1TC2Ev 00b3bbf0\n'%tl)
     V.append(H+J+'T::T() { %s; }\n// as ._ZN1TC1Ev 00b3bad4\n// as ._ZN1TC2Ev 00b3bbf0\n'%tl.replace('(0),',' = 0;').replace('(0)',' = 0'))
go('00b3bad4',V)
