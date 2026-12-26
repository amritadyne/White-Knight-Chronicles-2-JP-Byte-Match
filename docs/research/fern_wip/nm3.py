from ng5 import *
F.clear()
from mam import main
H='#include <ppu_intrinsics.h>\n'+SA+'''typedef long long s64;
union W4 { u64 v; struct { u16 a, b, c, d; } s; };
struct E { u8 z[256]; u32 w256, w260; u16 h264; };
struct Q { u8 z[512]; u8 slots[16][128]; E* tab[16]; volatile u64 st; u32 w2632, w2636, w2640, w2644; u8 z2[40]; u8 w2688[4]; };
'''
P=[]
CH=['for (int i = 0; i < 16; i++) if (q->tab[i] == e) return X;','for (u32 i = 0; i < 16; i++) if (q->tab[i] == e) return X;']
AL=['u32 n, m; { volatile u32* p = &q->w2632; u32 v; do { v = __lwarx(p); n = CN; m = n < 16 ? 1 << (15 - n) : 0; } while (!__stwcx(p, (u16)(v | m))); }',
'u32 n, m; { volatile u32* p = &q->w2632; u32 v; do { v = __lwarx(p); n = CN; m = 0; if (n <= 15) m = 1 << (15 - n); v = (v | m) & 0xffff; } while (__stwcx(p, v) == 0); }']
CN=['__cntlzw((u16)~v) - 16','__cntlzw(~v & 0xffff) - 16']
SE=['e->w256 = (u32)q->slots[n]; e->w260 = (u32)q->w2688; e->h264 = m;','e->w260 = (u32)q->w2688; e->w256 = (u32)q->slots[n]; e->h264 = m;','e->h264 = m; e->w260 = (u32)q->w2688; e->w256 = (u32)q->slots[n];','e->w260 = (u32)q->w2688; e->h264 = m; e->w256 = (u32)q->slots[n];']
UP=['{ W4 w; do { w.v = __ldarx(&q->st); w.s.b |= m; w.s.c = 0; } while (!__stdcx(&q->st, w.v)); }','{ volatile u64* p = &q->st; W4 w; do { w.v = __ldarx(p); w.s.b = w.s.b | m; w.s.c = 0; } while (__stdcx(p, w.v) == 0); }','{ volatile u64* p = &q->st; W4 w; do { w.v = __ldarx(p); u16 b = w.s.b; b |= m; w.s.b = b; w.s.c = 0; } while (__stdcx(p, w.v) == 0); }']
for c in CH[:1]:
 for a in AL:
  for cn in CN:
   for se in SE:
    for up in UP:
     for t in ('u32 n, m;','int n; u32 m;','u32 n; u16 m;'):
      P.append(H+'int f(Q* q, E* e) { %s %s if (n == 16) return X; %s __lwsync(); q->tab[n] = e; %s return 0; }'.replace('X','0x80410a0a')%(c.replace('X','0x80410a0a'),a.replace('CN',cn).replace('u32 n, m;',t,1),se,up))
C('00b76498','P1QP1E',*P)
if __name__=='__main__': main()
