extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
extern "C" int fn_00b75ba0(u64, u64, u32*, int, u32*, u32*); extern "C" int fn_0105b008(void*);  extern "C" int fn_01059508(u64); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);
struct E_00b755b4;
typedef E_00b755b4* PE __attribute__((mode(DI)));
union W4_00b755b4 { u64 v; struct { u16 a, b, c, d; } s; };
struct E_00b755b4 { u8 z[256]; u32 w256, w260; u16 h264; };
struct Q_00b755b4 { u8 z[512]; u8 slots[16][128]; E_00b755b4* tab[16]; volatile u64 st; u32 w2632, w2636, w2640, w2644; u8 z2[40]; u8 w2688[4]; };
extern "C" int fn_00b7578c(u64, u32, PE);
static inline bool an(volatile u32* p, u16 m) { u16 v = __lwarx(p); return __stwcx(p, v & ~m) != 0; }
int f_00b755b4(Q_00b755b4* q, E_00b755b4* e, int fl) { if (!q || !e) return 0x80410a11; if (((u32)q & 127) || ((u32)e & 127)) return 0x80410a10; if (!e->w256 || !e->w260 || !e->h264 || (e->w256 & 127) || (e->w260 & 127) || e->h264 != (1 << (31 - __cntlzw(e->h264)))) return 0x80410a0f; if (q->tab[__cntlzw(e->h264) - 16] != e || !(q->w2632 & e->h264)) return 0x80410a05; fn_00b7578c((u32)q, 0, (PE)e); int r; if (fl) r = fn_01059248(e->w256, (u32)&e->h264, 1); else r = fn_0105ae88(e->w256, (u32)&e->h264, 1); if (r) return r; q->tab[__cntlzw(e->h264) - 16] = 0; while (!an(&q->w2632, e->h264)) ; return 0; }
// as ._Z10f_00b755b4P10Q_00b755b4P10E_00b755b4i 00b755b4
