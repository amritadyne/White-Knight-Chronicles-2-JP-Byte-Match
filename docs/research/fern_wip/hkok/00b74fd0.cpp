extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
extern "C" int fn_00b75ba0(u64, u64, u32*, int, u32*, u32*); extern "C" int fn_0105b008(void*);  extern "C" int fn_01059508(u64); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);
struct E;
typedef E* PE __attribute__((mode(DI)));
union W4 { u64 v; struct { u16 a, b, c, d; } s; };
struct E { u8 z[256]; u32 w256, w260; u16 h264; };
struct En { u32 a, b; u64 c; };
struct R { u8 z[128]; u64 d[256]; };
struct Q { u8 z[512]; u8 slots[16][128]; E* tab[16]; volatile u64 st; u32 w2632, w2636, w2640; En* w2644; u8 z2[40]; R r; };
extern "C" int fn_00b7578c(u64, u32, PE);
extern "C" int fn_00b76130(u64, u64, u32*, u64, int);
extern "C" int fn_00b754f8(u64, E*); extern "C" int fn_00b755b4(u64, E*, int); extern "C" int fn_010591e8(u64); extern "C" int fn_01059308(u64); extern "C" int fn_01059408(u64); extern "C" int fn_00b75920(u64); extern "C" void fn_00bcdc40(void*);
extern E g __asm__("lbl_e");
static E gg; static E* const gp = &gg;
int f(Q* q) { if (!q) return 0x80410a11; if ((u32)q & 127) return 0x80410a10;  int r; r = fn_00b754f8((u32)q, (E*)gp); if (r) return r; r = fn_00b755b4((u32)q, (E*)gp, 1); if (r) return r; for (int i = 0; i < 16; i++) { r = fn_010591e8((u32)q->slots[i]); if (r) return r; } r = fn_01059308((u32)q); if (r) return r; r = fn_01059408((u32)q); if (r) return r; r = fn_00b75920((u32)&q->r); if (r) return r; fn_00bcdc40(q->w2644); return r; }
// as ._Z1fP1Q 00b74fd0
