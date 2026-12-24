import sys,os,itertools
import nb7; from nb7 import *
F.clear()
from mam import main
CT='struct Ct { u32* beg; u32* end; u32* cur; int (*cb)(Ct*, u32); };\n'
P=[]
ASB=AS.replace('" ]\\n"), "File','" ]\\n"), "File')
for rs in ('if (c->cur + 1 > c->end) { if (c->cb(c, 1) != 0) goto e; }','if (c->cur + 1 > c->end && c->cb(c, 1) != 0) ; else'):
 for wr in ('{ c->cur[0] = 0x20000; c->cur++; }','{ u32* p = c->cur; p[0] = 0x20000; c->cur = p + 1; }','{ *c->cur++ = 0x20000; }'):
  for ck in ('if (!(fn_00b76758(o) > 256)) { AAA; for (;;) {} }','if (fn_00b76758(o) <= 256) { AAA; for (;;) {} }'):
   for sg in ('Ob* o',):
    b='static inline void ret(Ct* c) { %s %s }\n'%(rs.replace('goto e;','return;'),wr)
    P.append(SA+LX+AS+CT+'struct Ob { u32 z[5]; Ct* c; };\nextern "C" u32 fn_00b76758(Ob*);\n'+b+'void f(void* a, Ob* o) { ret(o->c); %s }'%ck.replace('AAA','ASS("pCmd->GetRemainSize() > 256", "d:/project", 2010)'))
C('00b7b244','PvP2Ob',*P)
P=[]
TX='struct Tx { u8 fmt, mip, dim, cube; u32 remap; u16 w, h, d; u8 loc, pad; u32 pitch, off; };\nstruct Q3 { u32 z[5]; Ct* c; }; struct Q2 { char z[76]; Tx* t; }; struct Gx { u32 z[2]; u32 i; Q2* a; Q3* b; }; extern Gx g __asm__("lbl_G");\n'
f1=['(t->loc + 1)','(t->cube << 2)','(t->dim << 4)','8','(t->fmt << 8)','(t->mip << 16)']
for fo in ((0,1,2,3,4,5),(3,0,1,2,4,5),(0,3,4,1,2,5),(1,2,5,4,0,3),(0,3,1,2,5,4),(5,4,3,2,1,0)):
 fw=' | '.join(f1[k] for k in fo)
 for it_ in ('u8','u32'):
  for wh in ('(t->w << 16) | t->h','t->h | (t->w << 16)'):
   for dp in ('(t->d << 20) | t->pitch','t->pitch | (t->d << 20)'):
    for gg in ('Tx* t = g.a->t; if (t) stx(g.b->c, g.i, t);',):
     P.append(SA+CT+TX+'static inline void stx(Ct* c, %s i, const Tx* t) { if (c->cur + 9 > c->end) { if (c->cb(c, 9) != 0) return; } u32* p = c->cur; p[0] = (2 << 18) | (0x1a00 + i * 32); p[1] = t->off; p[2] = %s; p += 3; p[0] = (1 << 18) | (0x1a18 + i * 32); p[1] = %s; p += 2; p[0] = (1 << 18) | (0x1840 + i * 4); p[1] = %s; p += 2; p[0] = (1 << 18) | (0x1a10 + i * 32); p[1] = t->remap; p += 2; c->cur = p; }\nvoid f() { %s }'%(it_,fw,wh,dp,gg))
C('00b82aa4','v',*P)
if __name__=='__main__': main()
