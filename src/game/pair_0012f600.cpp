#include "wkc2.h"
struct R { char z[144]; u32 f; char z1[4]; }; struct G2 { char z[284]; void* m; }; struct G1 { char z[8]; G2* c; }; struct G { char z[108]; G1* m; char z1[16]; void* q; }; struct F { u32 v; void on(u32 b) { v |= b; } };
struct S { char z[272]; F fl; char z1[40]; int x; };
extern "C" { extern G* g_014a54b8; u8 fn_000f97ac(void*); R* fn_003f4884(void*); u16 fn_003f48a0(void*);
static u8 __attribute__((noinline)) stub_0012d13c(S* a0, int a1, int a2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; }
extern "C" void fn_0012f600(S* s) { void* m = g_014a54b8->m->c->m; if (s->fl.v & 4) return; if (fn_000f97ac(g_014a54b8->q)) return; if (!stub_0012d13c(s, 1, 10)) return; s->fl.on(132); s->x = 1; R* r = fn_003f4884(m); u32 n = fn_003f48a0(m); while (n--) { r->f |= 1; r++; } } }
