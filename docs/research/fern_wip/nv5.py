import re,itertools,os; from ng5 import *
from par import par
F.clear()
z='''#include "wkc2.h"
struct St { int n; int b; }; extern St st __asm__("lbl_S");
extern "C" { u32* fn_00b79444(void*, u8); void fn_00bcdc40(void*); }
extern void* gc __asm__("lbl_G");
struct Nd { u32 z0[2]; u32 sz; u32 z1[2]; u32 t; u32 z2; u32 x28; Nd* p32; Nd* n36; u32 z3[2]; Nd* nx; };
inline void nd_del(Nd* n) { fn_00bcdc40(n); st.n--; st.b -= 52; }
struct Bk { int n[32]; };
struct Pl { u32 z0[2]; Nd* h; Nd* w12; u32 z1; u8 z2[3]; u8 u23; int c; int s; int i; int a36[32]; int a164[32]; inline void ul(Nd* n) { UL } inline void rm(Nd* pv, Nd* n, Nd* nx) { RM } };
'''
UL=['c--; s -= n->sz; a36[i]--; a164[i] -= n->sz; ','int k = i; c--; s -= n->sz; a36[k]--; a164[k] -= n->sz; ','c--; a36[i]--; s -= n->sz; a164[i] -= n->sz; ']
LK=['n->n36->x28 = n->x28; n->n36->p32 = n->p32; if (n->p32) n->p32->n36 = n->n36; w12 = n->n36; ','Nd* q = n->n36; Nd* p = n->p32; q->x28 = n->x28; q->p32 = p; if (p) p->n36 = q; w12 = q; ']
RM='if (pv) pv->nx = nx; if (h == n) h = nx; ul(n); nd_del(n); '
CO=['a ? n->t <= tag : n->t < tag','(a && n->t <= tag) || (!a && n->t < tag)']
if 1:
 for ul,lk,rf in itertools.product(UL,LK,('int','u32')):
  zz=z.replace('UL',ul+lk).replace('RM',RM).replace('int c; int s; int i; int a36[32]; int a164[32];','%s c; %s s; int i; %s a36[32]; %s a164[32];'%(rf,rf,rf,rf))
  for k in range(4):
    lp=lambda c:'for (Nd *n = p->h, *pv = 0; n; ) { Nd* nx = n->nx; if (%s) p->rm(pv, n, nx); else pv = n; n = nx; } '%c
    lw=lambda c:'Nd* pv = 0; Nd* n = p->h; while (n) { Nd* nx = n->nx; if (%s) p->rm(pv, n, nx); else pv = n; n = nx; } '%c
    b=[lw(CO[0]),'if (a) { %s} else { %s}'%(lp('n->t <= tag'),lp('n->t < tag')),lp(CO[0]),lw(CO[1])][k]
    for at in ('b','j'):
      C('00b8a050','P2Pl'+at,zz+'void f(Pl* p, %s a) { u32 tag = *fn_00b79444(gc, p->u23); %s}'%({'b':'bool','j':'u32'}[at],b))
if __name__=='__main__': r=par('00b8a050',F['00b8a050'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
