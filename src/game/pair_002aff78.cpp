#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_002aff78_gm2bd4; struct S { char z0[52]; u32 a52; };
struct unk_002aff78_gm2bd4 { u32 f_0; }; extern unk_002aff78_gm2bd4 g_002aff78_0;
extern "C" {
void fn_002c1cc4(void*, void*); int fn_002c1c64(u32, void*); void fn_002b8180(u32);
static void __attribute__((noinline)) stub_002afb1c() { __asm__ volatile ("" : : ); }
extern "C" void fn_002aff78(S* s) { int v0; int v1; if (s->a52 != 0) { fn_002b8180((u32)(s->a52)); } if (int(g_002aff78_0.f_0) != 0) { fn_002c1cc4((void*)(g_002aff78_0.f_0), (void*)((char*)s + 153804)); stub_002afb1c(); v0 = (int)(fn_002c1c64((u32)(u32(g_002aff78_0.f_0)), (void*)((char*)s + 153804))); } else { v0 = (int)(int(g_002aff78_0.f_0)); } return; }
}
