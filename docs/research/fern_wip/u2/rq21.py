import os
S=os.environ['S']
from rp1 import *
s=open('/home/user/land/src/game/o3_00b38cf4.cpp').read().replace('_00b38cf4',''); i=s.index('struct Mx {'); H=s[:i]
V=[]
for d1 in ('','~Mx() {}'):
 for d2 in ('~Jb() { fini(); }','~Jb() { cv.fini(); b.fini(); a.fini(); }'):
  for d3 in ('',' ~Cv() {}'):
   for lp in ('if (d) for (u32 i = 0; i < n; i++) { d[i].fini(); d[i].~Jb(); }','if (d) { for (u32 i = 0; i < n; i++) { d[i].fini(); d[i].~Jb(); } }','for (u32 i = 0; d && i < n; i++) { d[i].fini(); d[i].~Jb(); }','if (d) for (u32 i = 0; i < n; i++) { Jb* j = &d[i]; j->fini(); j->~Jb(); }'):
    for cv in ('if (b) { fn_0105af48(c); b = 0; }',):
     J='''extern "C" { int fn_0105b1c8(void*); int fn_0105af48(void*); }
static inline int sc1(u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = 91; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct Mx { u64 x[3]; bool b; void fini() { if (b) fn_0105b1c8(this); b = 0; } %s };
struct Cv { bool b; int c[2]; void fini() { %s } %s };
struct Sem { u32 h; bool b; void fini() { if (b) sc1(h); b = 0; } };
struct Jb { u8 m, n; u64 y[2]; Mx a, b; Cv cv; int w[2]; void fini() { cv.fini(); b.fini(); a.fini(); } %s };
struct Sp { u32* p; u32 i, n; Sem s; Mx m; void fini() { p = 0; i = 0; s.fini(); m.fini(); } };
struct T { Jb* d; u32 k, n; u32 pad; Sp sp; };
'''%(d1,cv,d3,d2)
     for e in ('t->k = 0; t->d = 0;','t->d = 0; t->k = 0;'):
      V.append(H+J+'void f(T* t) { t->sp.fini(); %s %s }\n// as ._Z1fP1T 00b3b84c\n'%(lp.replace('d[','t->d[').replace('(d)','(t->d)').replace('; d &&','; t->d &&').replace('< n','< t->n'),e))
go('00b3b84c',V)
