#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {
int fn_00bc8370(S*, u32, u32, int, int, int);
static int __attribute__((noinline)) stub_0082724c(short p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" void fn_00828ae4(S* s, void* a1, void* a2, short a3) { int t0; int v0; int v1; int v2; if (s != 0) { t0 = (int)(stub_0082724c(a3)); if (t0 < 0) {  v0 = (int)(0); v1 = (int)(224); v2 = (int)(32);  fn_00bc8370(s, (u32)(a1), (u32)(a2), (int)(v0), (int)(v1), (int)(v2)); } else {  v0 = (int)(0); v1 = (int)(((t0 - ((t0 / 8) << 3)) << 5) & 0xffe0); v2 = (int)(((t0 / 8) << 5) & 0xffe0);  fn_00bc8370(s, (u32)(a1), (u32)(a2), (int)(v0), (int)(v1), (int)(v2)); } } }
}
