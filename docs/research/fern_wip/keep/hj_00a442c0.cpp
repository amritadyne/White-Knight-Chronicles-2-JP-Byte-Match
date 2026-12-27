#include "wkc2.h"
struct B3 { u32 z[3]; };
static u32 __attribute__((noinline)) stub_00a442bc(B3*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static long long __attribute__((noinline)) stub_00a43fc8(B3*, u32*) { long long r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(u32 n) { u32 k = 0; B3 b; u32 r; if ((r = stub_00a442bc(&b)) != 0) return r; for (; k < n;) if ((r = stub_00a43fc8(&b, &k)) != 0) return r; return 0; }
// as ._Z1fj 00a442c0
