import re,itertools,os; from ng5 import *
from par import par
F.clear()
z='#include "wkc2.h"\nextern "C" { void* fn_00bc8580(void*, const void*, unsigned long); void* fn_00bc80a0(void*, int, unsigned long); }\nstruct D8 { u32 x[20]; }; extern const D8 df __asm__("lbl_011be4a4");\n'
OR=['gc = c; i = k; en = 1; ','gc = c; en = 1; i = k; ','en = 1; gc = c; i = k; ','i = k; en = 1; gc = c; ','i = k; gc = c; en = 1; ']
CY=['fn_00bc8580(&d, &df, 80); ','d = df; ','fn_00bc8580(this, &df, 80); ']
for o in OR:
 for cy in CY:
  for tl in ('fn_00bc80a0(t->h, 255, 32); t->w1288 = 1; ','t->w1288 = 1; fn_00bc80a0(t->h, 255, 32); '):
   for lp in ('for (int i = 0; i < 8; i++) t->a[i].in(t->c, i); ','for (u32 i = 0; i < 8; i++) t->a[i].in(t->c, i); '):
    C('00b840cc','P1T',z+'struct Tx { D8 d; u8 u[28]; u8 y[32]; void* gc; u32 en; u32 i; inline void rs() { fn_00bc80a0(u, 255, 28); %s} inline void in(void* c, u32 k) { %srs(); } };\nstruct T { void* c; Tx a[8]; u8 h[68]; u32 w1288; };\nvoid f(T* t) { %s%s}'%(cy,o,lp,tl))
if __name__=='__main__': r=par('00b840cc',F['00b840cc'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
