extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
extern "C" int fn_00b75ba0(u64, u64, u32*, int, u32*, u32*); extern "C" int fn_0105b008(void*);  extern "C" int fn_01059508(u64); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);
struct E_00b74e40;
typedef E_00b74e40* PE __attribute__((mode(DI)));
union W4_00b74e40 { u64 v; struct { u16 a, b, c, d; } s; };
struct E_00b74e40 { u8 z[256]; u32 w256, w260; u16 h264; };
struct En_00b74e40 { u32 a, b; u64 c; };
struct R_00b74e40 { u8 z[128]; u64 d[256]; };
struct Q_00b74e40 { u8 z[512]; u8 slots[16][128]; E_00b74e40* tab[16]; volatile u64 st; u32 w2632, w2636, w2640; u32 w2644; u8 z2[40]; R_00b74e40 r; };
extern "C" int fn_00b7578c(u64, u32, PE);
extern "C" int fn_00b76130(u64, u64, u32*, u64, int);
int f_00b74e40(Q_00b74e40* q, void* a, u32 b) { if (!q || !a) return 0x80410a11; if (((u32)q & 127) || ((u32)a & 15)) return 0x80410a10; if (!b) return 0x80410a02; int r; u32 i; if (b == 1) { r = fn_00b76130((u32)q, (u32)&q->r, &i, (u32)a & ~7, 0); if (r) return r; } else { r = fn_00b76130((u32)q, (u32)&q->r, &i, 127, 1); if (r) return r; ((En_00b74e40*)q->w2644)[i].a = b; ((En_00b74e40*)q->w2644)[i].b = 256; ((En_00b74e40*)q->w2644)[i].c = (u32)a; q->r.d[i] = ((u64)(u32)&((En_00b74e40*)q->w2644)[i] & ~7ULL) | 6; r = fn_01059508((u32)q); if (r) return r; } fn_00b7578c((u32)q, b, (PE)0); return 0; }
// as ._Z10f_00b74e40P10Q_00b74e40Pvj 00b74e40
