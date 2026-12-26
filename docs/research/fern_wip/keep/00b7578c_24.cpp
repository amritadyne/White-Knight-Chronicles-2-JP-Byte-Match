#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
extern "C" int fn_00b75f94(u64, u64, u64, u64, u16, u16); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);
union W4 { u64 v; struct { u16 a, b, c, d; } s; };
struct E { u8 z[256]; u32 w256, w260; u16 h264; };
struct Q { u8 z[512]; u8 slots[16][128]; E* tab[16]; volatile u64 st; u32 w2632, w2636, w2640, w2644; u8 z2[40]; u8 w2688[4]; };
typedef E* PE __attribute__((mode(DI)));
void f(Q* q, u32 n, PE e) { u16 a = 0, b = 0; if (__builtin_expect(!e, 1)) { W4 w; do { w.v = __ldarx(&q->st); if (n + w.s.c < q->w2636) { if (b | a) { w.s.c += n; a = 0; b = 0; } } else { a = w.s.b; b = w.s.a; w.s.b = 0; w.s.a = 0; w.s.c = 0; } } while (!__stdcx(&q->st, w.v)); } else { W4 w; do { w.v = __ldarx(&q->st); if (__builtin_expect((e->h264 & w.s.b) != 0, 1)) { a = w.s.b; b = w.s.a; w.s.b = 0; w.s.a = 0; w.s.c = 0; } else if (b | a) { w.s.c += n; a = 0; b = 0; } } while (!__stdcx(&q->st, w.v)); } u16 t = b | a; if (t) fn_00b75f94((u32)q, (u32)q->w2688, (u32)q->tab[__cntlzw(t) - 16], (u32)(q->z + 384), a, b); }