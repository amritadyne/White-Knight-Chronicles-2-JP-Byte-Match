#include "wkc2.h"
#include "wkc2.h"
struct S; struct F9; struct G9 { char z[284]; F9* m; }; struct G8 { char z[8]; G9* y; u32 z1; u8 on; }; struct SC; struct H5 { char z[64]; void* a64; char z1[40]; G8* g; char z2[12]; void* a124; S* s; char z3[12]; void* a144; char z4[16]; void* a164; void* a168; }; extern H5* g_014a54b8;
struct S { char p0[578768]; int v; };
extern "C" { static void __attribute__((noinline)) stub_000f96dc(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void* fn_001393ac(void*, void*); int fn_0013b6ac(void*, int, int); void fn_00133390(void*, void*); }
extern "C" void fn_000ff578(S* s, void* a, int f) { s->v = 1; if (!f) { void* m = g_014a54b8->a144; void* p = fn_001393ac(m, a); if (p) { if (!fn_0013b6ac(p, 0, 0)) s->v = 0; fn_00133390(m, a); } } stub_000f96dc(s); }
