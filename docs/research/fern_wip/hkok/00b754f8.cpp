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
extern "C" int fn_00b76498(u64, u64); extern "C" int fn_00b755b4(u64, E*, int); extern "C" int fn_010591e8(u64); extern "C" int fn_01059308(u64); extern "C" int fn_01059408(u64); extern "C" int fn_00b75920(u64); extern "C" void fn_00bcdc40(void*);
extern E g __asm__("lbl_e");
int f(Q* q, E* e) { if (!q || !e) return 0x80410a11; if (((u32)q & 127) || ((u32)e & 127)) return 0x80410a10; u32 i; int r = fn_00b76130((u32)q, (u32)&q->r, &i, 23, 1); if (r) return r; __lwsync(); return fn_00b76498((u32)q, (u32)e); }
// as ._Z1fP1QP1E 00b754f8
