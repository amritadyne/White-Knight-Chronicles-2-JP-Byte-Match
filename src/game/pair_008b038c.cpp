#include "wkc2.h"
struct S { char p[280]; char o[4008]; int st, k; char q[64]; int a4360; char r[20]; u32 a4384, a4388; }; struct R { u32 z; void* a; }; struct Gb { char p[120]; void* m; }; extern "C" { extern Gb* g_008b038c_0; extern u32 g_008b038c_1; R* fn_00bc8a10(void*, int); void fn_00bc80c0(void*, u32); void fn_00bc8a90(void*, void*); void fn_00bc80e0(void*, void*, int); } extern "C" static void __attribute__((noinline)) stub_008adbfc(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_008af444(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" int fn_008b038c(S* s) { if (s->k) return -1; s->k = 1; if (s->st != 2) return -1; R* r = fn_00bc8a10(s->o, s->a4360); if (r && r->a) { s->a4384 = 0; s->a4388 = 0; stub_008adbfc(s); stub_008af444(s, 0); void* m = g_008b038c_0->m; if (m) fn_00bc80c0(m, g_008b038c_1); fn_00bc8a90(s->o, r->a); fn_00bc80e0(s->o, r->a, 0); } s->k = 2; return 0; }
}
