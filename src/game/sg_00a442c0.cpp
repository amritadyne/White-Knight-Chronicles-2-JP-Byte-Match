#include "wkc2.h"
struct B3_00a442c0 { u32 z[3]; };
extern "C" { static u32 __attribute__((noinline)) stub_00a442bc(B3_00a442c0*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a43fc8(B3_00a442c0*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a442c0(u32 n) { u32 k = 0; B3_00a442c0 b; u32 r; if ((r = stub_00a442bc(&b)) != 0) return r; for (; k < n;) if ((r = stub_00a43fc8(&b, &k)) != 0) return r; return 0; }
// as ._Z10f_00a442c0j 00a442c0
