import sys,os,itertools,re
import ng5; from ng5 import *
F.clear()
from mam import main
P=[]
H=SA+CT+'''#include <ppu_intrinsics.h>
struct SF { u8 type, aa, cf, ct; u8 cl[4]; u32 co[4]; u32 cp[4]; u8 df, dl, p_[2]; u32 dof, dp; u16 w, h, x, y; };
struct P3 { u32 z[5]; Ct* c; }; struct G { u32 z[23]; P3* a; }; extern G* g __asm__("lbl_g");
struct Tg { u32 z; u8 b4, b5; u32 w8, w12; u16 w16, h18; u8 b20, b21; };
struct RT { Tg* c[4]; Tg* z; }; 
'''
def cmd(n,m,vs): return 'q = c->cur; q[0] = %s; %s c->cur += %d; '%(hex((n<<18)|m),' '.join('q[%d] = %s;'%(i+1,v) for i,v in enumerate(vs)),n+1)
FM=['s->cf | (s->df << 5) | (s->aa << 8) | (s->type << 12) | (lw << 16) | (lh << 24)','(s->cf | (s->df << 5)) | (s->type << 12) | (s->aa << 8) | (lw << 16) | (lh << 24)']
def SS(fm,loc,ty):
  b=cmd(1,0x194,['s->cl[0] + 0xfeed0000'])+cmd(1,0x18c,['s->cl[1] + 0xfeed0000'])+cmd(2,0x1b4,['s->cl[2] + 0xfeed0000','s->cl[3] + 0xfeed0000'])+cmd(1,0x198,['s->dl + 0xfeed0000'])+cmd(6,0x208,['fm','s->cp[0]','s->co[0]','s->dof','s->co[1]','s->cp[1]'])+cmd(1,0x22c,['s->dp'])+cmd(4,0x280,['s->cp[2]','s->cp[3]','s->co[2]','s->co[3]'])+cmd(1,0x220,['s->ct'])+cmd(1,0x2b8,['s->x | (s->y << 16)'])+cmd(2,0x200,['s->x | (s->w << 16)','s->y | (s->h << 16)'])+cmd(1,0x1d88,['(s->h - ((s->h & 0x1000) >> 12)) | (1 << 12)'])
  l='%s lw = 31 - __cntlzw(s->w); %s lh = 31 - __cntlzw(s->h); %s fm = %s;'%(ty,ty,ty,fm)
  ck='if (c->cur + 32 > c->end) { if (c->cb(c, 32) != 0) return; }'
  return 'static inline void ST(Ct* c, const SF* s) { %s u32* q; %s }\n'%(l+' '+ck if loc else ck+' '+l,b)
seq=['if (!(t->c[0] || t->c[1] || t->c[2] || t->c[3] || t->z)) return;','if (!t->c[0] && !t->c[1] && !t->c[2] && !t->c[3] && !t->z) return;']
for fm in FM:
 for loc in (0,1):
  for ty in ('u32',):
   for sq in (0,1):
    for ini in ('Tg* c[4] = {0, 0, 0, 0}; c[0] = t->c[0]; c[1] = t->c[1]; c[2] = t->c[2]; c[3] = t->c[3];','Tg* c[4] = {0}; for (int i = 0; i < 4; i++) c[i] = t->c[i];','Tg* c[4] = {t->c[0], t->c[1], t->c[2], t->c[3]};'):
     for tl in range(2):
      dz='SF s; s.df = 2; s.dp = 64; s.dof = 0; s.dl = 0; if (z) { s.df = z->b5; s.dl = z->b20; s.dof = z->w8; s.dp = z->w12; }' if tl==0 else 'SF s; if (z) { s.df = z->b5; s.dl = z->b20; s.dof = z->w8; s.dp = z->w12; } else { s.df = 2; s.dl = 0; s.dof = 0; s.dp = 64; }'
      lp='for (int i = 0; i < 4; i++) { Tg* p = c[i]; if (p) { s.cl[i] = p->b20; s.co[i] = p->w8; s.cp[i] = p->w12; } else { s.cl[i] = 0; s.co[i] = 0; s.cp[i] = 64; } }'
      for tg in ('if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; }','if (c0 && c1 && c2 && c3) s.ct = 31; else if (c0 && c1 && c2) s.ct = 23; else if (c0 && c1) s.ct = 19; else if (c0) s.ct = 1; else if (c1) s.ct = 2; else if (!c0 && !c1 && !c2 && !c3) s.ct = 0; else return;'):
       for bs in ('Tg* p = c0; if (!p) p = c1; if (p) { s.cf = p->b5; } else { s.cf = 16; p = z; }','Tg* p = c0 ? c0 : c1; s.cf = p ? p->b5 : 16; if (!p) p = z;'):
        b='Tg* c0 = t->c[0]; Tg* c1 = t->c[1]; Tg* c2 = t->c[2]; Tg* c3 = t->c[3]; Tg* z = t->z; '+seq[sq].replace('t->c[0]','c0').replace('t->c[1]','c1').replace('t->c[2]','c2').replace('t->c[3]','c3').replace('t->z','z')
        P.append(H+SS(fm,loc,ty)+'void f(RT* t) { P3* a = g->a; %s %s %s %s %s %s s.type = p->b4; s.aa = p->b21; s.w = p->w16; s.h = p->h18; s.x = 0; s.y = 0; ST(a->c, &s); }'%(b,ini.replace('t->c[0]','c0').replace('t->c[1]','c1').replace('t->c[2]','c2').replace('t->c[3]','c3'),dz,lp,tg,bs))
C('00b8313c','P2RT',*P)
if __name__=='__main__': main()
