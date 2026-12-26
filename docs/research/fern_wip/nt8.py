import re,itertools,os; from ng5 import *
from np7 import sc
from par import par
F.clear()
z=open(os.environ['S']+'/hkok/00b7f018.cpp').read(); z=z[z.index('#include'):z.index('struct Gs')]
z+=sc(1)+'''struct Ct { u32* beg; u32* end; u32* cur; int (*cb)(Ct*, u32); };
struct Gt { char z0[664]; u32 w664; char z1[2240-668]; Mx m; char z2[5]; bool b2269; char z3[18]; bool b2288; }; Gt g __asm__("lbl_01551208");
extern Ct* gc __asm__("lbl_015502b0");
extern "C" { u32 fn_01058d68(); u32* fn_0105ad88(u32); void fn_00bce240(Ct*); void fn_00bce120(Ct*, u8, u32); void fn_00bce250(Ct*, u8, u32); void fn_00bce260(Ct*, u8); void fn_00ae33f8(Ct*); }
struct C { char z[28]; u32 w28; char y[3-0-0]; u8 y2; }; 
'''
z=z.replace('struct C { char z[28]; u32 w28; char y[3-0-0]; u8 y2; }; ','struct C { char z[28]; u8 z28[3]; u8 y0; }; ')
z=z[:z.index('struct C {')]+'struct C { char z[28]; u32 w28; u32 z32[3]; u32 w44, w48; bool b52; };\n'
RV=['if (c->cur + 4 > c->end) { if (c->cb(c, 4) != 0) return; } ','if (c->cur + 4 > c->end && c->cb(c, 4) != 0) return; ']
SW=['(v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16)','((v & 0xff) << 16) | (v & 0xff00ff00) | ((v >> 16) & 0xff)','(v & 0xff00ff00) | ((v & 0xff) << 16) | ((v >> 16) & 0xff)','((v >> 16) & 0xff) | (v & 0xff00ff00) | ((v & 0xff) << 16)']
WR=['u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p[2] = 0x41d70; p[3] = %s; c->cur = p + 4; ','u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p[2] = 0x41d70; p[3] = %s; c->cur += 4; ']
LP=['for (int i = 0; i < 2000000; i++) { g.m.lk(); bool b = g.b2288; g.m.ul(); if (!b) break; sc1(30, 141); } ','int i = 0; while (i < 2000000) { g.m.lk(); bool b = g.b2288; g.m.ul(); if (!b) break; sc1(30, 141); i++; } ']
IF=['fn_00bce240(gc); if (g.b2269) { fn_00bce120(gc, 73, 0); fn_00bce250(gc, 73, 1); } ','if (g.b2269) { fn_00bce240(gc); fn_00bce120(gc, 73, 0); fn_00bce250(gc, 73, 1); } else fn_00bce240(gc); ']
for rv,sw,wr,lp,if_ in itertools.product(RV[:1],SW,WR,LP[:1],IF):
  for pt in ('u32 i','u8 i'):
    C('00b7f15c','P1C',z+'static inline void be(Ct* c, %s, u32 v) { %s%s}\nvoid f(C* c) { while (*fn_0105ad88(71) < c->w44) { g.w664 = fn_01058d68(); sc1(30, 141); } %s%sfn_00bce260(gc, c->w28); be(gc, 71, ++c->w44); fn_00ae33f8(gc); if (!c->b52) { be(gc, 72, ++c->w48); fn_00ae33f8(gc); c->b52 = 1; } c->w28 = (c->w28 + 1) & 1; }'%(pt,rv,wr%sw,lp,if_))
if __name__=='__main__': par('00b7f15c',F['00b7f15c'],90)
