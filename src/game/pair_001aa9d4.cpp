#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" struct G2 { int a; void* p; } g_014cbb90;
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct Mx { char c[4]; Mx() __asm__("fn_00bc5a20"); }; struct S2 { s16 a, b; S2() : a(0), b(0) {} }; struct D_001aa9d4 { char p[2432]; Mx m; s16 a, b, c, d; S2 s[8]; D_001aa9d4(); };
D_001aa9d4::D_001aa9d4() : a(0), b(0), c(0) { fn_00bc2f30(this, 0, 2432); g_014cbb90.p = this; }
