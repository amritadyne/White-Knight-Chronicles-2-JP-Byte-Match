extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
union W4_00b76498 { u64 v; struct { u16 a, b, c, d; } s; };
struct E_00b76498 { u8 z[256]; u32 w256, w260; u16 h264; };
struct Q_00b76498 { u8 z[512]; u8 slots[16][128]; E_00b76498* tab[16]; volatile u64 st; u32 w2632, w2636, w2640, w2644; u8 z2[40]; u8 w2688[4]; };
int f_00b76498(Q_00b76498* q, E_00b76498* e) { for (int i = 0; i < 16; i++) if (q->tab[i] == e) goto err; u32 n; u16 m; { volatile u32* p = &q->w2632; u32 v, w; u16 h; do { v = __lwarx(p); n = __cntlzw((u16)~v) - 16; m = n < 16 ? 1 << (15 - n) : 0; w = (u16)(v | m); } while (!__stwcx(p, w)); } if (n == 16) goto err; e->w256 = (u32)q->slots[n]; e->w260 = (u32)q->w2688; e->h264 = m; __lwsync(); q->tab[n] = e; { W4_00b76498 w; do { w.v = __ldarx(&q->st); w.s.b |= m; w.s.c = 0; } while (!__stdcx(&q->st, w.v)); } return 0; err: return 0x80410a0a; }
// as ._Z10f_00b76498P10Q_00b76498P10E_00b76498 00b76498
