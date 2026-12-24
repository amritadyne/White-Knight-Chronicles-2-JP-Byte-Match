import sys,os,itertools
import nf9; from nf9 import *
A4=[body(s) for l,s in F['00b84fa0'][:1]][0]; hd4=A4[:A4.index('void f(')]
F.clear()
from mam import main
P=[]
for s in SS+['g.b = &o; g.a = o.w148; g.c = o.w140;','u32 a = o.w148; g.b = &o; g.a = a; g.c = o.w140;','O* q = (O*)&o; g.b = q; g.a = q->w148; g.c = q->w140;','O* q = (O*)&o; g.b = q; u32 a = q->w148, c = q->w140; g.a = a; g.c = c;']:
 for sg in ('const O& o','O& o','O* o'):
  s2=s
  if sg=='O* o': s2=s.replace('o.','o->').replace('(O*)&o','o').replace('&o','o')
  if 'const' in sg: s2=s.replace('(O*)&o','&o').replace('&o','(O*)&o')
  for lp in ('for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i]();','for (const Fn* p = tb; p != tb + 6; ++p) if (*p != fn_00b82aa4) (*p)();'):
   P.append(SA+D3+tb_+'static inline void go(%s) { %s %s }\nvoid f(H* h) { for (u32 i = 0; i < 8; i++) go(%sh->o[i]); }'%(sg,s2,lp,'&' if '*' in sg else ''))
C('00b83ecc','P1H',*P)
P=[]
T='u8 t = p[64 + x * 4 + k]; p[64 + x * 4 + k] = p[32 + x * 4 + k]; p[32 + x * 4 + k] = t;'
IN='for (%s x = 0; x < 8; x++) for (int k = 0; k < 4; k++) { '+T+' }'
for xt in ('int','u32'):
 I_=IN%xt
 for ol in ('int y = 0; for (;;) { %s y += 2; if (y == 16) break; p += 128; }','int y = 0; for (;;) { %s int z = y; y += 2; if (z == 14) break; p += 128; }','for (int y = 0; ; p += 128) { %s y += 2; if (y == 16) break; }','int y = 0; do { %s y += 2; if (y == 16) return; p += 128; } while (1);','int y = 0; while (1) { %s if (y == 14) return; p += 128; y += 2; }','for (int y = 0; ; p += 128, y += 2) { %s if (y == 14) break; }','int y = 0; for (;;) { %s y += 2; if (y >= 16) break; p += 128; }','u32 y = 0; for (;;) { %s y += 2; if (y == 16) break; p += 128; }','u32 y = 0; for (;;) { %s y += 2; if (y >= 16) break; p += 128; }','int y = 0; l: %s if ((y += 2) != 16) { p += 128; goto l; }','int y = 0; l: %s if (y != 14) { y += 2; p += 128; goto l; }','int y = 0; l: %s if (y != 14) { p += 128; y += 2; goto l; }'):
  P.append(hd4+'void f(u8* p) { %s }'%(ol%I_))
C('00b84fa0','Ph',*P)
if __name__=='__main__': main()
