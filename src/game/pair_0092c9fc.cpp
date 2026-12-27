#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[272]; int m; char p1[4004]; int a, b; };
extern "C" { static void __attribute__((noinline)) stub_0092c8c0(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void fn_00bc8a60(S*); void fn_00bc8a70(int*, void*); }
extern "C" int fn_0092c9fc(S* s, void* a) { fn_00bc8a60(s); if (s->a == 2) { if (s->b != 0) fn_00bc8a70(&s->m, a); } if (s->b == 3) stub_0092c8c0(s); return 0; }
