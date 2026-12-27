#include "wkc2.h"
#include "wkc2.h"
struct F9; struct G9 { char z[284]; F9* m; }; struct G8 { char z[8]; G9* y; u32 z1; u8 on; }; struct SC; struct H5 { char z[64]; void* a64; u8 z1[40]; G8* g; char z2[12]; void* a124; struct S* s; char z3[12]; void* a144; char z4[16]; void* a164; void* a168; }; extern H5* g_014a54b8;
struct S { char p0[856760]; u64 z0 : 56; u64 b56 : 1; u64 z57 : 7; };
extern bool g_0152df1a, g_0152df6c, g_0152df6d; struct SA { char z[276]; u16 k; }; struct X5 { SA* a; char z[80]; void* h; }; extern X5* g_014fae3c; extern "C" { void fn_00818f18(void*, float); void fn_000dbcac(void*, float, float, float, float, float, float); }
extern "C" void fn_0010acac() { if (g_0152df1a || !g_0152df6c || !g_0152df6d) return; SA* a = g_014fae3c->a; if (a == 0) return; int k = a->k; if (k != 321 && k != 203) fn_00818f18(g_014fae3c->h, 0.1f); void* f = g_014a54b8->a124; if (f && k != 341 && ((int*)f)[2] == 3) fn_000dbcac(f, 0.1f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f); g_014a54b8->s->b56 = 0; }
