extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
extern "C" int fn_00b75ba0(u64, u64, u32*, int, u32*, u32*); extern "C" int fn_0105b008(void*);  extern "C" int fn_01059508(u64); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);
struct E_00b752a0;
typedef E_00b752a0* PE __attribute__((mode(DI)));
union W4_00b752a0 { u64 v; struct { u16 a, b, c, d; } s; };
struct E_00b752a0 { u8 z[256]; u32 w256, w260; u16 h264; };
struct En_00b752a0 { u32 a, b; u64 c; };
struct R_00b752a0 { u8 z[128]; u64 d[256]; };
struct Q_00b752a0 { u8 z[512]; u8 slots[16][128]; E_00b752a0* tab[16]; volatile u64 st; u32 w2632, w2636, w2640; En_00b752a0* w2644; u8 z2[40]; R_00b752a0 r; };
extern "C" int fn_00b7578c(u64, u32, PE);
extern "C" int fn_00b76130(u64, u64, u32*, u64, int);
 extern "C" int fn_00b755b4(u64, E_00b752a0*, int); extern "C" int fn_010591e8(u64); extern "C" int fn_01059308(u64); extern "C" int fn_01059408(u64); extern "C" int fn_00b75920(u64); extern "C" void fn_00bcdc40(void*);
extern E_00b752a0 g __asm__("lbl_e");
extern "C" void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0");
struct At_00b752a0 { u8 z[512]; };
struct Sp_00b752a0;
extern "C" int fn_00b76218(u64, u64, u64); extern "C" void* fn_00bcdf30(u32, u32);  extern "C" int fn_01059228(u32, u32, At_00b752a0*, const u64*, u16, u16, const u8*, u64, u8, u32, u32, u8, u16, u32); extern "C" int fn_01059208(Sp_00b752a0*, Q_00b752a0*, const At_00b752a0*); extern "C" int fn_010592a8(Sp_00b752a0*, u32, void*, u32, u32); extern "C" int fn_01059348(void*);
int f_00b752a0(Q_00b752a0* q, u32 n, u32 cnt, Sp_00b752a0* s, u16 g, const u8* pr, u32 mc, bool ar, u32 t1, u32 t2, u32 rq) { if (!q) return 0x80410a11; if ((u32)q & 127) return 0x80410a10;  memset(q, 0, 2688); int r = fn_00b76218((u32)&q->r, n, (u32)s); if (r) return r; q->w2644 = (En_00b752a0*)fn_00bcdf30(16, n * 16); if (!q->w2644) return 0x80410a04; At_00b752a0 a; r = fn_01059228(3, 0x310000, &a, q->r.d, 256, g, pr, mc, ar, t1, t2, 0, 256, rq); if (r) return r; r = fn_01059208(s, q, &a); if (r) return r; for (u32 i = 0; i < 16; i++) { r = fn_010592a8(s, 0, q->slots[i], 0, 1); if (r) return r; r = fn_01059348(q->slots[i]); if (r) return r; } r = fn_010592a8(s, 0, (q->z + 384), 0, 0); if (r) return r; q->w2640 = (u32)s; q->w2636 = cnt; __lwsync(); return 0; }
// as ._Z10f_00b752a0P10Q_00b752a0jjP11Sp_00b752a0tPKhjbjjj 00b752a0
