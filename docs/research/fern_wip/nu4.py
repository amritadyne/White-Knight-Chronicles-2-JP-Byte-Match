import nu3; from nu3 import *
F.clear()
z=z.replace('fn_00bce100(Ct*, u8)','fn_00bce100(Ct*, u8)')+'''static inline u32 rd(u32 i) { return *fn_0105ad88(i); }
static inline u32* lp(u32 i) { return fn_0105ad88(i); }
static inline u32 rdv(u32 i) { return *(volatile u32*)fn_0105ad88(i); }
static inline u32 rd8(u8 i) { u32* p = fn_0105ad88(i); return *p; }
static inline u32 rd9(u8 i) { volatile u32* p = fn_0105ad88(i); return *p; }
'''
WAS=[WA,
'if (c->b54) while (c->w40 > rd(68)) sc1(30, 141); ',
'if (c->b54) while (rd(68) < c->w40) sc1(30, 141); ',
'if (c->b54) while (c->w40 > *lp(68)) sc1(30, 141); ',
'if (c->b54) while (c->w40 > rdv(68)) sc1(30, 141); ',
'if (c->b54) while (rd8(68) < c->w40) sc1(30, 141); ',
'if (c->b54) while (c->w40 > rd9(68)) sc1(30, 141); ',
'if (c->b54) while (*fn_0105ad88(68) < c->w40) sc1(30, 141); ',
'if (c->b54) while (c->w40 > *fn_0105ad88(68)) sc1(30, 141); ',
'if (c->b54) for (;;) { u32* r = fn_0105ad88(68); u32 w = c->w40; if (!(w > *r)) break; sc1(30, 141); } ',
'if (c->b54) for (;;) { volatile u32* r = fn_0105ad88(68); if (!(c->w40 > *r)) break; sc1(30, 141); } ',
'if (c->b54) { u32* r = fn_0105ad88(68); while (c->w40 > *r) { sc1(30, 141); r = fn_0105ad88(68); } } ']
base=[x for x in p4s]
orq=lambda s:s.replace('(c->w28 << 8) | q','q | (c->w28 << 8)')
p2x=[P2,P2.replace('c->w40++; c->b54 = 1;','u32 n = c->w40; c->b54 = 1; c->w40 = n + 1; '),P2.replace('c->w40++;','c->w40 = c->w40 + 1;')]
import sys
for wa in WAS:
 for p2 in p2x:
  for p4 in base[1:3]:
     C('00b7db6c','P1Cb',z+'void f(C* c, bool a) { fn_0105af08(c->m, 0); %sif (a) { %s%s%s%s%s} c->b53 = 0; fn_0105af28(c->m); }'%(AS,p1s[0],wa,p2,P3[0],orq(p4)))
if __name__=='__main__': r=par('00b7db6c',F['00b7db6c'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
