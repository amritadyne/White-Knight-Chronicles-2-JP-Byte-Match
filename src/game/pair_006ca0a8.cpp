#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[408]; void* h; }; struct D5 { char z[144]; int k; }; struct S { char p0[692]; D5* d; char p1[304]; Mm m; };
extern "C" { static void __attribute__((noinline)) stub_006b0434(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { void fn_0004fb48(Mm*, void*, u32, float, float, float, int); void fn_0004dfc8(Mm*, void*, u32, int, int); }
extern "C" int fn_006ca0a8(S* s, int k) { Mm* m = &s->m; s->d->k = k; void* h = m->h; fn_0004fb48(m, h, 1401, 0.0f, 1.0f, 0.25f, 1); fn_0004dfc8(m, h, 1401, 1, 1); stub_006b0434(s, 33, 0); return 1; }
