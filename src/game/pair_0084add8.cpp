#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; extern "C" void fn_00bc8110(Mm*, void*, u32, int, u8);
struct S { char p0[204]; void* h; Mm* m; };
extern "C" { static void __attribute__((noinline)) stub_0084996c(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_0084a8dc(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" u32 fn_00bc8c70(Mm*, int, int);
extern "C" void fn_0084add8(S* s, bool b) { stub_0084996c(s, !b); fn_00bc8110(s->m, s->h, 592, 1, b); if (b) { stub_0084a8dc(s); Mm* m = s->m; void* h = s->h; fn_00bc8110(m, h, fn_00bc8c70(m, 680, 190) + 1, 1, 0); m = s->m; h = s->h; fn_00bc8110(m, h, fn_00bc8c70(m, 680, 190), 1, 1); } }
