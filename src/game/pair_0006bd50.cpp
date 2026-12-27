#include "wkc2.h"
#include "wkc2.h"
struct TX { int k2, k3, k4; char t[12][128]; char a[10], b[6], c[6], d[8]; char m0[128], m1[128]; char r3[32]; u8 on, p1; }; struct GA { char z0[108]; int r0, r1, r2; int z1[2]; TX x; int q0; int z4[2]; TX y; char z5[2072]; int p0, z6, z7; TX w; }; GA g_01499338; extern "C" { int fn_0105a7e8(void*, void*, void*, void*); int fn_0105a6e8(void*, void*); int fn_0105a768(void*, int); int fn_0105a748(int, void*); int fn_0105a6a8(int, void*, u32); int fn_0105a7a8(int, u32, void*); }
static inline void fa(int k, void* p, u32 n) { fn_0105a6a8(k, p, n); }
extern "C" { static void __attribute__((noinline)) stub_0006b488() { __asm__ volatile ("" : : ); } }
extern "C" { static void __attribute__((noinline)) stub_0006b444() { __asm__ volatile ("" : : ); } }
extern "C" { static u32 __attribute__((noinline)) stub_0006a2c0() { u32 r; __asm__ volatile ("" : "=r"(r) : ); return r; } }
#define g g_01499338
extern "C" int fn_0006bd50() { stub_0006b488(); int r = fn_0105a7a8(2, stub_0006a2c0(), &g.q0); if (r >= 0) { if (r != 2) { fn_0105a748(102, &g.y.k2); fn_0105a748(103, &g.y.k3); fn_0105a748(104, &g.y.k4); fa(100, g.y.a, 10); fa(101, g.y.b, 6); fa(106, g.y.c, 6); fa(105, g.y.d, 8); fa(0, g.y.t[0], 128); fa(1, g.y.t[1], 128); fa(2, g.y.t[2], 128); fa(3, g.y.t[3], 128); fa(4, g.y.t[4], 128); fa(5, g.y.t[6], 128); fa(6, g.y.t[5], 128); fa(7, g.y.t[7], 128); fa(8, g.y.t[8], 128); fa(9, g.y.t[9], 128); fa(10, g.y.t[10], 128); fa(11, g.y.t[11], 128); } fn_0105a6e8(g.y.m0, g.y.m1); } stub_0006b444(); return r; }
