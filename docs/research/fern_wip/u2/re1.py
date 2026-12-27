from rd8 import *
A='00b39548'; V=[]
s=open(S+'/keep/qz_00b39548.cpp').read()
import re
w='while (cnt == 0) c.wt();'; assert w in s
C2='struct Cv_%s {'%A
for x in ('if (cnt == 0) do { c.wt(); } while (cnt == 0);','for (;;) { if (cnt != 0) break; c.wt(); }','while (cnt == 0) wtt();','while (cnt == 0) { Cv_%s* p = &c; p->wt(); }'%A,'while (cnt == 0) cw(&c);','if (!cnt) { Cv_%s* p = &c; do p->wt(); while (!cnt); }'%A,'while (cnt <= 0) c.wt();','while (!(cnt != 0)) { if (!c.b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c.c, 0); }','if (cnt == 0) { do { if (!c.b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c.c, 0); } while (cnt == 0); }','while (cnt == 0) { if (!c.b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c.c, 0); }'):
 y=s.replace(w,x).replace('void* tg(','void wtt() { c.wt(); } static void cw(Cv_%s* p) { p->wt(); } void* tg('%A,1)
 for z in ('volatile int cnt;','int cnt;'):
  for vc in ('bool b; int c[2];','volatile bool b; int c[2];'):
   q=y.replace('volatile int cnt;','int cnt;').replace('int cnt;',z); i=q.index(C2); q=q[:i]+q[i:].replace('bool b; int c[2];',vc,1); V.append(q)
g3(A,V)
for A in ('00b3b30c','00b3bea0'):
  r,D=bat.score(A,[open(S+'/keep/qz_%s.cpp'%A).read()],fl=['-O3']); print(chr(10).join(x for x in D[0]['mine'] ) if isinstance(D[0],dict) else str(D[0])[:200])
