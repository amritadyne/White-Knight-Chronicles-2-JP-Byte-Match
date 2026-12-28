import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00c47fe8'; J=[]
for m in ('n * 48','n * sizeof(E)','(n * 3) << 4','(u32)n * 48','n * 64 - n * 16','(n * 4 - n) * 16','((n << 6) - (n << 4)) & ~15'):
  for f in ('A* a','P'):
    J.append(('#include "wkc2.h"\nextern "C" { void* fn_00bccc50(void*, u32, int); }\nstruct E { u32 z[12]; }; struct A { void* m; E* p; int n; };\nextern "C" int fn_00c47fe8(A* a, int n) { if (a->m) { if (a->p) return 0; E* t = (E*)fn_00bccc50(a->m, %s, 1); a->p = t; if (!t) return 0; a->n = n; return 1; } return 0; }\n'%m,m))
    J.append((J[-1][0].replace('if (a->p) return 0; E* t = (E*)','u32 sz = %s; if (a->p) return 0; E* t = (E*)'%m).replace('(a->m, %s,'%m,'(a->m, sz,'),'sz '+m))
R=run(a,'fn_'+a,J,['-O2']); keep(a,'fn_'+a,'u2',R,J)
